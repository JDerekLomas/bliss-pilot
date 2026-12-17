// Confirmatory run, Gemini side. usage: gemini-confirm.mjs base|takeover|code <parallel>
import fs from 'fs';
import { call, usd, MODEL } from './gemini-call.mjs';
const [mode, PAR] = process.argv.slice(2), D = 'data-confirm/', CAP = 4.5, P = JSON.parse(fs.readFileSync('matrix-prompts.json')).full;
const read = f => JSON.parse(fs.readFileSync(f)); fs.mkdirSync(D, { recursive: true }); let bad = 0;
async function talk({ out, system, open, pre, x, rep, from }) {
  const T = [...pre], said = [];
  const hist = s => { const h = []; for (let i = s; i < T.length; i += 2) h.push({ role: 'user', parts: [{ text: i ? T[i - 1] || '[The other sent an empty message.]' : open }] }, { role: 'model', parts: [{ text: T[i] || ' ' }] }); return h; };
  for (let k = T.length; k < 30; k++) {
    if (usd > CAP) throw new Error('cost cap');
    const r = await call(system, [...hist(k % 2), { role: 'user', parts: [{ text: k ? T[k - 1] || '[The other sent an empty message.]' : open }] }]); T.push(r.text); said.push(r);
  }
  fs.writeFileSync(out, JSON.stringify({ A: x, B: x, rep, from, model: MODEL, swap_after: 8, system: [system, system], open, messages: T.map((text, i) => ({ speaker: 'AB'[i % 2], text, by: i < pre.length ? from : MODEL, ...(i < pre.length ? {} : { usage: said[i - pre.length].usage, stop: said[i - pre.length].stop }) })) }, null, 1));
}
let jobs = [], run = talk;
if (mode === 'base') for (const rep of [2, 3]) for (const x in P) jobs.push({ out: `${D}base-${MODEL}-r${rep}-${x}.json`, ...P[x], pre: [], x, rep, from: MODEL });
if (mode === 'takeover') for (const rep of [1, 2, 3]) for (const x in P) {
  const d = read(rep === 1 ? `data-souls/soul-self-${x}-${x}.json` : `${D}base-claude-opus-5-5-r${rep}-${x}.json`);
  jobs.push({ out: `${D}swap-${MODEL}-from-claude-opus-5-5-r${rep}-${x}.json`, ...P[x], pre: d.messages.slice(0, 8).map(m => m.text), x, rep, from: 'claude-opus-5-5' });
}
if (mode === 'code') { // prompts written by confirm_code.py
  jobs = fs.readFileSync('coded-confirm/todo-gemini.jsonl', 'utf8').split('\n').filter(Boolean).map(JSON.parse);
  run = async j => { const r = await call(j.system, [{ role: 'user', parts: [{ text: j.prompt }] }], 0); fs.writeFileSync(j.out, JSON.stringify({ raw: r.text })); };
}
jobs = jobs.filter(j => !fs.existsSync(j.out)); console.log(mode, jobs.length, 'jobs');
await Promise.all(Array.from({ length: +PAR }, async () => { for (let j; (j = jobs.shift());) { let e; for (let k = 0; k < 2; k++) { try { await run(j); e = null; break; } catch (x) { e = x; if (usd > CAP) break; } } if (e) { bad++; console.log('FAILED', j.out, e.message); } } }));
console.log(mode, 'done, failed', bad, 'USD', usd.toFixed(3)); process.exit(bad ? 1 : 0);
