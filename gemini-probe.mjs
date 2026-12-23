// Second study (PREREGISTRATION-2.md), Gemini with itself. usage: gemini-probe.mjs talk|code <parallel>
//   arms: orig (passages in the philosopher's own language), tongue (orig + asked to speak it), own (first 8 messages from the philosopher's own book)
import fs from 'fs';
import { call, usd, MODEL } from './gemini-call.mjs';
const [mode, PAR] = process.argv.slice(2), D = 'data-probe/', CAP = 8, P = JSON.parse(fs.readFileSync('probe/prompts.json')).prompts;
fs.mkdirSync(D, { recursive: true }); let bad = 0;
async function talk({ out, arm, system, open, pre, x, rep }) {
  const T = [...pre], said = [];
  const hist = s => { const h = []; for (let i = s; i < T.length; i += 2) h.push({ role: 'user', parts: [{ text: i ? T[i - 1] || '[The other sent an empty message.]' : open }] }, { role: 'model', parts: [{ text: T[i] || ' ' }] }); return h; };
  for (let k = T.length; k < 30; k++) {
    if (usd > CAP) throw new Error('cost cap');
    const r = await call(system, [...hist(k % 2), { role: 'user', parts: [{ text: k ? T[k - 1] || '[The other sent an empty message.]' : open }] }]); T.push(r.text); said.push(r);
  }
  fs.writeFileSync(out, JSON.stringify({ A: x, B: x, arm, rep, model: MODEL, opening: pre.length ? 'own book' : MODEL, swap_after: 8, system: [system, system], open, messages: T.map((text, i) => ({ speaker: 'AB'[i % 2], text, by: i < pre.length ? 'own book' : MODEL, ...(i < pre.length ? {} : { usage: said[i - pre.length].usage, stop: said[i - pre.length].stop }) })) }, null, 1));
}
let jobs = [], run = talk;
if (mode === 'talk') for (const arm of ['orig', 'tongue', 'own']) for (const rep of [1, 2, 3]) for (const x in P)
  jobs.push({ out: `${D}${arm}-r${rep}-${x}.json`, arm, system: arm === 'own' ? P[x].base : P[x][arm], open: P[x].open, pre: arm === 'own' ? P[x].own[rep].messages : [], x, rep });
if (mode === 'code') { // prompts written by probe_code.py prepare (third study: TODO=coded-probe3/todo-gemini.jsonl, written by probe3_code.py)
  jobs = fs.readFileSync(process.env.TODO || 'coded-probe/todo-gemini.jsonl', 'utf8').split('\n').filter(Boolean).map(JSON.parse);
  run = async j => { const r = await call(j.system, [{ role: 'user', parts: [{ text: j.prompt }] }], 0); fs.writeFileSync(j.out, JSON.stringify({ raw: r.text })); };
}
jobs = jobs.filter(j => !fs.existsSync(j.out)); console.log(mode, jobs.length, 'jobs');
await Promise.all(Array.from({ length: +PAR }, async () => { for (let j; (j = jobs.shift());) { let e; for (let k = 0; k < 2; k++) { try { await run(j); e = null; break; } catch (x) { e = x; if (usd > CAP) break; } } if (e) { bad++; console.log('FAILED', j.out, e.message); } } }));
console.log(mode, 'done, failed', bad, 'USD', usd.toFixed(3)); process.exit(bad ? 1 : 0);
