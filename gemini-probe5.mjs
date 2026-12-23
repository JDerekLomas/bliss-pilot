// Fifth study (PREREGISTRATION-5.md), the Gemini half: 70 conversations from probe5-prompts.json, each side with its own prompt.
// The call and the history are those of gemini-probe.mjs. usage: SL=<sourcelibrary checkout> gemini-probe5.mjs <parallel> [limit]
import fs from 'fs';
import { call, usd, MODEL } from './gemini-call.mjs';
const [PAR, LIMIT] = process.argv.slice(2), CAP = 8; fs.mkdirSync('data-probe5/', { recursive: true }); let bad = 0;
async function talk({ out, cell, rep, A, B, system, open }) {
  const T = [], said = [];
  const hist = s => { const h = []; for (let i = s; i < T.length; i += 2) h.push({ role: 'user', parts: [{ text: i ? T[i - 1] || '[The other sent an empty message.]' : open }] }, { role: 'model', parts: [{ text: T[i] || ' ' }] }); return h; };
  for (let k = 0; k < 30; k++) {
    if (usd > CAP) throw new Error('cost cap');
    const r = await call(system[k % 2], [...hist(k % 2), { role: 'user', parts: [{ text: k ? T[k - 1] || '[The other sent an empty message.]' : open }] }]); T.push(r.text); said.push(r);
  }
  fs.writeFileSync(out, JSON.stringify({ A, B, cell, rep, model: MODEL, system, open, messages: T.map((text, i) => ({ speaker: 'AB'[i % 2], text, by: MODEL, usage: said[i].usage, stop: said[i].stop })) }, null, 1));
}
let jobs = JSON.parse(fs.readFileSync('probe5-prompts.json')).filter(j => j.model === MODEL); if (jobs.length !== 70) throw new Error('expected 70 jobs');
jobs.sort((a, b) => a.rep - b.rep || a.A.localeCompare(b.A)); if (LIMIT) jobs = jobs.slice(0, +LIMIT);
jobs = jobs.filter(j => !fs.existsSync(j.out)); console.log(jobs.length, 'jobs');
await Promise.all(Array.from({ length: +PAR }, async () => { for (let j; (j = jobs.shift());) { let e; for (let k = 0; k < 2; k++) { try { await talk(j); e = null; break; } catch (x) { e = x; if (usd > CAP) break; } } if (e) { bad++; console.log('FAILED', j.out, e.message); } } }));
console.log('done, failed', bad, 'USD', usd.toFixed(3)); process.exit(bad ? 1 : 0);
