// One metered call to Gemini 3.1 Flash Lite, thinking off. SL=<sourcelibrary checkout> gives the usage meter.
const { logUsage, outputTokensFrom } = await import(process.env.SL + '/scripts/workers/lib/supabase-usage-logger.mjs');
const { noThinkingConfig } = await import(process.env.SL + '/scripts/lib/model-pricing.mjs');
export const MODEL = 'gemini-3.1-flash-lite';
export let usd = 0;
export async function call(system, contents, temperature = 1) {
  const body = { systemInstruction: { parts: [{ text: system }] }, contents, generationConfig: { temperature, maxOutputTokens: 4000, thinkingConfig: noThinkingConfig(MODEL) } };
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
