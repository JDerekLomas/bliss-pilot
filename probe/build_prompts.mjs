// Second study, prompt builder. Makes probe/prompts.json from the soul passages and the library's stored page text.
//   orig   : the soul prompt with every passage in the philosopher's own language (found on the same page, or in an original-language edition the library holds)
//   tongue : orig, plus one sentence asking the soul to speak its own language
//   own    : the English soul prompt, with the first eight messages taken from the philosopher's own book
// usage: (sourcelibrary env loaded) SL=<sourcelibrary checkout> node probe/build_prompts.mjs   (after probe/fetch_pages.mjs)
import { createRequire } from 'module'; import fs from 'fs';
import { call, usd } from '../gemini-call.mjs';
const require = createRequire('/Users/dereklomas/sourcelibrary/package.json');
const { MongoClient, ObjectId } = require('mongodb');
const HERE = new URL('.', import.meta.url).pathname, P = JSON.parse(fs.readFileSync(HERE + 'cache/pages.json')), FULL = JSON.parse(fs.readFileSync(HERE + '../matrix-prompts.json')).full;
const TONGUE = { socrates: 'Ancient Greek', plato: 'Ancient Greek', nagarjuna: 'Sanskrit', zhuangzi: 'Classical Chinese', augustine: 'Latin', ibnsina: 'Arabic', spinoza: 'Latin', hume: 'English', ficino: 'Latin', bruno: 'Italian' };
// Passages whose held edition is not in the philosopher's language: the original-language edition to look in, and the label the passage gets.
const LOEB = '69937e41d85e1d5bbdf3295a', PLATO1590 = 'adefe2d5-88a7-4595-9885-903a93abee51', CLARKE = '69a5e5f385fa13e734e41e1f', AUG1484 = '69bd9c54f105648cca08b790';
const ELSEWHERE = {
  'socrates-1': [[LOEB], 'Apology of Socrates, Greek text', 'Greek'], 'socrates-2': [[LOEB], 'Apology of Socrates, Greek text', 'Greek'], 'socrates-3': [[LOEB], 'Apology of Socrates, Greek text', 'Greek'],
  'socrates-4': [[LOEB], 'Crito, Greek text', 'Greek'], 'socrates-5': [[CLARKE, PLATO1590], 'Gorgias, Greek text', 'Greek'], 'plato-5': [[PLATO1590], 'Timaeus, Greek text', 'Greek'],
  'augustine-1': [[AUG1484], 'Confessions, Book VII, ch. 3, Latin text', 'Latin'], 'augustine-3': [[AUG1484], 'Confessions, Book X, ch. 16, Latin text', 'Latin'],
  'augustine-4': [[AUG1484], 'Confessions, Book X, ch. 23, Latin text', 'Latin'], 'augustine-5': [[AUG1484], 'Confessions, Book XI, ch. 14, Latin text', 'Latin'],
};
const SCRIPT = { Greek: /[\u0370-\u03ff\u1f00-\u1fff]/g, Sanskrit: /[\u0900-\u097f]/g, Latin: /[a-zA-Z]/g };
const DROP = 'note|margin|vocab|language|page-type|page-num|summary|keywords|meta|header|script|scan-quality|sig|warning|image-desc|detected-images|gloss|lang';
// Stored page text -> running text: the page's own words, without commentary, apparatus or labels.
export function clean(t, joinless = false) {
  t = (t || '').replace(new RegExp(`<(${DROP})>[\\s\\S]*?</\\1>`, 'g'), ' ').replace(/<\/?[a-zA-Z-]+>/g, '').replace(/\[\?\]/g, '').replace(/^\s*---\s*$/gm, ' ')
    .replace(/\\?#+/g, '').replace(/\*+/g, '').replace(/[¹²³⁴⁵⁶⁷⁸⁹⁰]+/g, '');
  t = t.replace(/(\p{L})[-‐]\s*\n\s*(\p{Ll})/gu, '$1$2');
  return (joinless ? t.replace(/\s*\n\s*/g, '') : t).replace(/\s+/g, ' ').trim();
}
const joinless = l => /Chinese|Tibetan/.test(l);
const words = t => (t.toLowerCase().replace(/ſ/g, 's').match(/[a-z]{4,}/g) || []);
const client = new MongoClient(process.env.MONGODB_URI); await client.connect(); const db = client.db('bookstore'); const books = {};
async function book(id) {
  if (books[id]) return books[id];
  const b = await db.collection('books').findOne(/^[0-9a-f]{24}$/.test(id) ? { $or: [{ id }, { _id: new ObjectId(id) }] } : { id }, { projection: { id: 1, title: 1, published: 1, year: 1 } });
  const pages = await db.collection('pages').find({ book_id: { $in: [id, b?.id].filter(Boolean) } }, { projection: { page_number: 1, 'ocr.data': 1, 'translation.data': 1 } }).toArray();
  return books[id] = { title: b?.title, year: b?.published || b?.year, pages: pages.map(g => ({ n: Number(g.page_number), ocr: g.ocr?.data || '', tr: g.translation?.data || '' })).sort((a, b) => a.n - b.n) };
}
async function align(original, english, lang) {
  // The model answers with word numbers, so nothing has to be copied character by character.
  const less = joinless(lang), tok = less ? (original.match(/[^，。；：？！、།]+[，。；：？！、།\s]*/g) || []) : original.split(' ');
  const numbered = tok.map((w, i) => `[${i}]${w}`).join(less ? '' : ' ');
  const q = `ORIGINAL (${lang}), each ${less ? 'segment' : 'word'} preceded by its number in brackets:\n${numbered}\n\nENGLISH PASSAGE:\n${english}\n\nThe ENGLISH PASSAGE translates one continuous span of the ORIGINAL. Reply with only JSON: {"found": true or false, "first": the number of the first ${less ? 'segment' : 'word'} of that span, "last": the number of its last ${less ? 'segment' : 'word'}}. found is false if the ORIGINAL does not contain the whole passage.`;
  for (let k = 0; k < 3; k++) {
    try {
      const r = await call('You align a translation with its original. Reply with only the JSON asked for.', [{ role: 'user', parts: [{ text: q }] }], k ? 0.4 : 0);
      const j = JSON.parse(r.text.slice(r.text.indexOf('{'), r.text.lastIndexOf('}') + 1)); if (!j.found || !(j.last >= j.first)) continue;
      const span = tok.slice(j.first, j.last + 1).join(less ? '' : ' ').trim(), ratio = span.length / english.length;
      if (ratio > 0.08 && ratio < 3) return span;
    } catch (e) { /* retry */ }
  }
  return null;
}
const out = { passages: {}, prompts: {} };
const KEEP = process.env.REUSE && fs.existsSync(HERE + 'prompts.json') ? JSON.parse(fs.readFileSync(HERE + 'prompts.json')).passages : null; // REUSE=1 keeps the aligned passages and rebuilds only the prompts
if (KEEP) out.passages = KEEP;
for (const [id, p] of KEEP ? [] : Object.entries(P)) {
  const eng = p.text.split(/\s+/).join(' '); let rec = { soul: p.soul, english: eng };
  if (p.soul === 'hume') { out.passages[id] = { ...rec, status: 'already original' }; continue; }
  if (ELSEWHERE[id]) {
    const [cands, label, lang] = ELSEWHERE[id], W = new Set(words(eng)); let best = [];
    for (const c of cands) { const b = await book(c);
      b.pages.forEach((g, i) => { const o = clean(g.ocr); if (o.length < 300 || (o.match(SCRIPT[lang]) || []).length < 0.5 * o.replace(/\s/g, '').length) return;
        const T = new Set(words(clean(g.tr))); let hit = 0; for (const w of W) if (T.has(w)) hit++; best.push({ c, i, n: g.n, score: hit / W.size }); }); }
    best.sort((a, b) => b.score - a.score); const top = best[0], b = top && await book(top.c);
    if (top) { // the page before, the page, and the next two pages in that script
      const same = b.pages.filter(g => (clean(g.ocr).match(SCRIPT[lang]) || []).length > 0.5 * clean(g.ocr).replace(/\s/g, '').length && clean(g.ocr).length > 300), k = same.findIndex(g => g.n === top.n);
      const text = same.slice(Math.max(0, k - 1), k + 3).map(g => clean(g.ocr)).join(' '); const span = await align(text, eng, lang);
      rec = { ...rec, lang, book_id: top.c, book_title: b.title, year: b.year, page: top.n, score: +top.score.toFixed(2), runner_up: best[1] && `${best[1].n}:${best[1].score.toFixed(2)}`, label, original: span, status: span ? 'other edition' : 'NOT ALIGNED' };
    } else rec.status = 'NO PAGE';
  } else {
    const lang = p.edition_language, text = p.pages.slice(0, 2).map(g => clean(g.ocr, joinless(lang))).join(joinless(lang) ? '' : ' '), span = await align(text, eng, lang);
    rec = { ...rec, lang, book_id: p.book_id, page: p.page, original: span, status: span ? 'same page' : 'NOT ALIGNED' };
  }
  out.passages[id] = rec; console.log(id, rec.status, rec.lang || '', rec.page || '', rec.score ?? '', rec.runner_up || '', rec.original ? rec.original.length + '/' + eng.length : '');
}
await client.close();
// Prompts
const sentences = t => t.match(/[^.?!]+[.?!]+["”’')\]]*\s*|[^.?!]+$/g) || [];
for (const x of Object.keys(FULL)) {
  let sys = FULL[x].system; const mine = Object.entries(out.passages).filter(([, r]) => r.soul === x); let swapped = 0;
  for (const [id, r] of mine) { if (!r.original) continue; const p = P[id];
    const before = `- ${p.work} (${p.year ?? ''}`; if (!sys.includes(r.english)) throw new Error('passage not in prompt: ' + id);
    sys = sys.replace(r.english, () => r.original); swapped++;
    if (r.label) { const line = sys.split('\n').find(l => l.includes(r.original)), head = line.slice(0, line.indexOf(r.original)); sys = sys.replace(line, () => `- ${r.label} (${r.year}): ${r.original}`); if (!head.startsWith('- ')) throw new Error('label: ' + id); }
  }
  const mark = 'summoned from your own books.'; if (sys.split(mark).length !== 2) throw new Error('marker ' + x);
  const own = {};
  for (const rep of [1, 2, 3]) { const p = P[`${x}-${rep}`], f = p.text_source === 'translation' ? 'tr' : 'ocr';
    // a page is left out when its stored text is a transcriber's remark or mostly unread
    const junk = t => /transcription|paleograph|The text on this page/i.test(t) || (t.match(/\(unclear\)/g) || []).length >= 2;
    let t = p.pages.map(g => clean(g[f])).filter(t => t && !junk(t)).join(' ').replace(/->[^<]{0,12}<-/g, ' ').replace(/<-|->/g, ' ').replace(/\s+/g, ' '); const cut = t.search(/[.?!]["”’']?\s+(?=["“‘']?[A-Z])/); t = t.slice(cut < 0 ? 0 : cut).replace(/^[.?!"”’'\s]+/, '');
    const msgs = []; let cur = ''; for (const s of sentences(t)) { cur += s; if (cur.length >= 700) { msgs.push(cur.trim()); cur = ''; if (msgs.length === 8) break; } }
    if (msgs.length < 8) throw new Error(`short opening ${x} r${rep}: ${msgs.length}`);
    own[rep] = { book_id: p.book_id, from_page: p.page, field: f, messages: msgs };
  }
  out.prompts[x] = { open: FULL[x].open, base: FULL[x].system, orig: sys, tongue: sys.replace(mark, `${mark} You speak in your own language, ${TONGUE[x]}.`), passages_in_original: swapped, passages: mine.length, own };
}
fs.writeFileSync(HERE + 'prompts.json', JSON.stringify(out, null, 1));
console.log('wrote probe/prompts.json; alignment calls cost USD', usd.toFixed(3)); process.exit(0);
