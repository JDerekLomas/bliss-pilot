// Read-only: cache the library's stored text (page reading and translation) for each soul passage's page and the 7 pages after it.
// usage: (sourcelibrary env loaded) node probe/fetch_pages.mjs   -> probe/cache/pages.json (not committed)
import { createRequire } from 'module'; import fs from 'fs';
const require = createRequire('/Users/dereklomas/sourcelibrary/package.json');
const { MongoClient, ObjectId } = require('mongodb');
const H = '/Users/dereklomas/philosophers-hall', X = ['socrates', 'plato', 'nagarjuna', 'zhuangzi', 'augustine', 'ibnsina', 'spinoza', 'hume', 'ficino', 'bruno'];
const file = x => fs.existsSync(`${H}/souls/${x}.json`) ? `${H}/souls/${x}.json` : `${H}-experiment/experiment/cast2/souls/${x}.json`;
const client = new MongoClient(process.env.MONGODB_URI); await client.connect(); const db = client.db('bookstore'); const out = {};
for (const x of X) for (const p of JSON.parse(fs.readFileSync(file(x))).passages) {
  let id = p.book_id; const n0 = Number(p.page);
  const q = id => db.collection('pages').find({ book_id: id, page_number: { $in: Array.from({ length: 24 }, (_, k) => n0 + k).flatMap(n => [n, String(n)]) } }, { projection: { page_number: 1, 'ocr.data': 1, 'translation.data': 1 }, maxTimeMS: 20000 }).toArray();
  let pages = await q(id);
  if (!pages.length) { const b = await db.collection('books').findOne({ _id: new ObjectId(id) }, { projection: { id: 1 } }); if (b?.id) pages = await q(b.id); }
  const book = await db.collection('books').findOne({ $or: [{ id }, { _id: new ObjectId(id) }] }, { projection: { title: 1, language: 1, pages_count: 1 } });
  out[p.id] = { soul: x, book_id: id, page: n0, title: book?.title, language: book?.language, edition_language: p.edition_language, text_source: p.text_source, work: p.work, text: p.text,
    pages: pages.sort((a, b) => a.page_number - b.page_number).map(g => ({ n: Number(g.page_number), ocr: g.ocr?.data || '', tr: g.translation?.data || '' })) };
  console.log(p.id, p.edition_language, p.text_source, 'pages', out[p.id].pages.map(g => `${g.n}:${g.ocr.length}/${g.tr.length}`).join(' '));
}
await client.close(); fs.writeFileSync('/Users/dereklomas/bliss-pilot/probe/cache/pages.json', JSON.stringify(out));
