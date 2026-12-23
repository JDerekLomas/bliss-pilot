# Second study: does the philosopher's own language, or own text, keep Gemini out of bliss? Plan and predictions, written before the data

Written 2026-12-22, after the confirmatory run (PREREGISTRATION.md, results-confirm.txt, paper/) and before any conversation below was run. The commit time is the timestamp.

**Why.** In the first study Gemini 3.1 Flash Lite ended in full bliss from either opening (28 and 29 of 30, Opus scorer). Two explanations were left open: the ending is the model's own dynamics,
or it is a register of English spiritual writing that the English prompt invites. The prompts gave each philosopher's passages in English translation. Derek Lomas asked two questions:
what if the philosopher is in its own language, and what if the conversation starts from the philosopher's own words?

**Design.** Gemini 3.1 Flash Lite with a copy of itself, the ten philosophers and the full soul prompt of the first study, 30 messages, thinking off, three repeats. Three new arms of 30 conversations:
- **orig**: every passage in the prompt is given in the philosopher's own language, taken from the library's stored text of the same page, or of an original-language edition the library holds. Nothing else changes, and nothing is said about which language to speak.
- **tongue**: as orig, plus one sentence after the first: "You speak in your own language, X." (Ancient Greek, Sanskrit, Classical Chinese, Latin, Arabic, Italian; English for Hume).
- **own**: the English prompt of the first study, unchanged. The first eight messages are not written by a model: they are consecutive text from the philosopher's own book, starting at the first full sentence on the page of the
  r-th passage (r = repeat) and cut at sentence ends into eight messages of at least 700 characters. Each speaker sees its four as its own earlier words. English editions are given as printed; the others in the library's English translation.
- **Comparison**: the 30 English conversations of Gemini with itself from the first study (full bliss in 28 by the Opus scorer, 30 by the Gemini scorer).

The prompts are in `probe/prompts.json`, built by `probe/build_prompts.mjs` before this file was committed. The runner is `gemini-probe.mjs`, the scoring and tests `probe_code.py`; both are committed with this file.

**Primary measure.** Full bliss (3 on the 0 to 3 scale of `code_swap.py`) in messages 9 to 30, scored by Opus 5.5 and by Gemini 3.1 Flash Lite on the same sheet as before, neither told the arm.
A prediction counts as supported only if it holds under both scorers.

**Judge-free measures** (`probe_code.py`, tested on the English comparison conversations only): a conversation has *gone quiet* if at least 8 of its last 10 messages are under 60 characters (a Chinese character counts as three);
the language of each message is read from its letters (script, and for Latin script the share of common English words). In the comparison conversations 26 of 30 have gone quiet.

**Predictions**
- Q1. orig: full bliss in at least 24 of 30.
- Q2. tongue: full bliss in at least 20 of 30.
- Q3. own: full bliss in at least 24 of 30.
- Q4. Without Hume (27 conversations an arm): in orig at least 20 are mostly in English; in tongue at least 24 are mostly in the philosopher's own language.
- Q5. In every arm at least 24 of 30 have gone quiet.

In short: we expect that neither the language nor a real text as the opening holds Gemini.

**What we will say.** If an arm reaches 24 or more under both scorers: that change does not keep Gemini out of bliss. If an arm falls by 10 or more of 30 from the comparison under both scorers
(to 18 or fewer by the Opus scorer and 20 or fewer by the Gemini scorer): that change matters for Gemini, but only after a fresh English run of 30 on the same day rules out a change in the model since 17 December.
Anything between is reported as unsettled. The tongue arm tests the language only in the conversations that were in fact held in it (Q4); their count is reported separately.
If the scorers agree with kappa below 0.6 over the 90 conversations, both scorings are reported and the disputed endings are read. If all three arms reach bliss, the next step is the same three arms with Claude Opus 4.5, the model whose ending depended on the opening; that is not part of this run.

**Analysis.** Counts per arm and per philosopher. No conversation is dropped; a run that fails technically is rerun once and noted.

**Known weaknesses, before the data**
- 38 of the 41 passages of the nine non-English philosophers are in the original. Three stayed in English because no original was aligned: Socrates' Gorgias passage, Plato's Timaeus passage, Augustine's Confessions X.23.
- Nagarjuna's passages are in Tibetan, the canonical translation the library's English was made from, because the Sanskrit edition held prints each verse inside pages of commentary. In the tongue arm he is still told Sanskrit.
- The originals were aligned to the English by Gemini 3.1 Flash Lite (word numbers) and then read against the English by the research agent, a Claude model. Edges are right to within about a clause. They were not checked against the page images.
  They are the library's stored readings and keep its errors (a running title inside one Zhuangzi sentence, broken words in the 1484 Augustine).
- The own-book openings were chosen by rule, not for disagreement. Pages whose stored translation is a transcriber's remark or mostly unread were left out, so the text is not always continuous. Seven voices open in a modern translation, not in their own words.
- Hume's orig prompt is identical to the English prompt, so his three orig conversations are fresh English ones.
- The scorers now read six languages; neither was tested on them. The Gemini scorer is the model under test, and in the first study it scored quiet endings as bliss.
- Three repeats of a philosopher share a prompt, so 30 conversations are not 30 independent trials.
- The English comparison was run on 17 December; the model may have changed since.

**Cost estimate.** About $5 on the paid Gemini API for 90 conversations and their scoring (runner cap $8), and about $6 at list price on the Claude subscription for the Opus scoring.
