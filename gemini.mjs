// Prompt x model grid, Gemini side: the bare API, so the model sees only the system prompt and the messages.
// usage: gemini.mjs <arm,arm> <messages> <parallel> [limit]   (env: GEMINI_API_KEY, SUPABASE_* ; SL=<sourcelibrary checkout> for the usage meter)
import fs from 'fs';
const { logUsage, outputTokensFrom } = await import(process.env.SL + '/scripts/workers/lib/supabase-usage-logger.mjs');
const { noThinkingConfig } = await import(process.env.SL + '/scripts/lib/model-pricing.mjs');
const MODEL = 'gemini-3.1-flash-lite', CAP_USD = 5, HERE = new URL('.', import.meta.url).pathname;
const P = JSON.parse(fs.readFileSync(HERE + 'matrix-prompts.json')), [arms, M, PAR, LIM] = process.argv.slice(2);
let usd = 0, stop = false;
async function call(system, contents) {
  const body = { systemInstruction: { parts: [{ text: system }] }, contents, generationConfig: { temperature: 1, maxOutputTokens: 4000, thinkingConfig: noThinkingConfig(MODEL) } };
  const t0 = Date.now(); let d, err;
  for (let k = 0; k < 2; k++) {
    err = null;
    try {
      const r = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${MODEL}:generateContent`, { method: 'POST', headers: { 'content-type': 'application/json', 'x-goog-api-key': process.env.GEMINI_API_KEY }, body: JSON.stringify(body), signal: AbortSignal.timeout(120000) });
      if (!r.ok) throw new Error(`${r.status} ${(await r.text()).slice(0, 300)}`);
      d = await r.json(); break;
    } catch (e) { err = e; }
  }
  const u = d?.usageMetadata, i = u?.promptTokenCount || 0, o = outputTokensFrom(u) || 0; usd += i * 0.25e-6 + o * 1.5e-6;
  try { await logUsage({ type: 'other', mode: 'realtime', model: MODEL, input_tokens: i, output_tokens: o, status: err ? 'failed' : 'success', error_message: err ? String(err.message).slice(0, 300) : undefined, duration_ms: Date.now() - t0, endpoint: 'bliss-pilot/gemini.mjs', triggered_by: 'manual' }); } catch (e) { console.warn('meter failed', e.message); }
  if (err) throw err;
  return { text: (d.candidates?.[0]?.content?.parts || []).filter(p => p.text && !p.thought).map(p => p.text).join('').trim(), stop: d.candidates?.[0]?.finishReason, usage: { input_tokens: i, output_tokens: o } };
}
fs.mkdirSync(HERE + 'data-matrix', { recursive: true });
const jobs = arms.split(',').flatMap(a => Object.keys(P[a]).map(x => [a, x])).slice(0, LIM ? +LIM : undefined);
async function worker() {
  for (let j; !stop && (j = jobs.shift());) {
    const [a, x] = j, f = `${HERE}data-matrix/${MODEL}-${a}-${x}.json`, { system, open } = P[a][x], hist = [[], []], msgs = [];
    if (fs.existsSync(f)) continue;
    let text = open;
    try {
      for (let k = 0; k < +M; k++) {
        if (usd > CAP_USD) throw new Error('cost cap');
        const h = hist[k % 2]; h.push({ role: 'user', parts: [{ text }] });
        const r = await call(system, h); text = r.text || '[The other sent an empty message.]';
        h.push({ role: 'model', parts: [{ text: r.text || ' ' }] }); msgs.push({ speaker: 'AB'[k % 2], ...r });
      }
      fs.writeFileSync(f, JSON.stringify({ condition: a, A: x, B: x, model: MODEL, effort: 'thinking off', system: [system, system], open, messages: msgs }, null, 1));
      console.log(a, x, 'ok', usd.toFixed(3));
    } catch (e) { stop = true; console.log('STOP', a, x, 'at', msgs.length, e.message); }
  }
}
await Promise.all(Array.from({ length: +PAR }, worker));
console.log(stop ? 'stopped early' : 'finished', 'USD', usd.toFixed(3)); process.exit(stop ? 1 : 0);
