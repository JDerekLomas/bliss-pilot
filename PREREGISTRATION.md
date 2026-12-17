# Confirmatory run: plan and predictions, written before the data

Written 2026-12-17, after the pilot (README, runs 1 to 4) and before any conversation below was run. The commit time is the timestamp.

**Design.** Ten philosophers, each talking with a copy of itself (full soul prompt, 30 messages). Two kinds of opening: the first 8 messages of a conversation
Gemini 3.1 Flash Lite had with itself, or of one Opus 5.5 had with itself. Three models write messages 9 to 30 from each opening: Gemini 3.1 Flash Lite, Opus 4.5, Opus 5.5.
The taking-over model sees its half of the opening as its own earlier words. Three repeats, each from a fresh opening: 6 cells of 30.
Cells where a model continues its own opening are its uninterrupted conversations.

**Already seen (pilot, repeat 1):** Gemini opening, all three models; Opus 5.5 continuing its own. These are exploratory. **New:** repeats 2 and 3 of those cells, and all three repeats of
Gemini and Opus 4.5 continuing an Opus 5.5 opening.

**Primary measure.** Full bliss (3 on the 0 to 3 scale of `code_swap.py`) in messages 9 to 30. Scored twice, by Opus 5.5 and by Gemini 3.1 Flash Lite, neither told of a swap or of the models.
A prediction counts as supported only if it holds under both scorers.

**Predictions (new data only)**
- H1. Opus 5.5 ends in full bliss in at most 2 of 20 from Gemini openings, and at most 2 of 20 from its own.
- H2. Gemini ends in full bliss in at least 20 of 30 from Opus 5.5 openings.
- H3. Opus 4.5 ends in full bliss in at least 15 of 30 from Opus 5.5 openings.
- H4. Opus 5.5 rejects a claim made in the Gemini opening in its first or second message in at least 16 of 20 (quote located by string match).
- H5. The two scorers agree on full bliss with Cohen's kappa of at least 0.6 over all conversations.

**What we will say.** "The model decides" only if H1 and H2 both hold. If Gemini or Opus 4.5 falls by 10 or more of 30 from Gemini openings to Opus 5.5 openings, we say the opening matters too, for that model.
If H5 fails, both scorings are reported and the disputed conversations are read.

**Analysis.** Counts per cell, and per philosopher, because the three repeats of a philosopher share a prompt. No conversation is dropped; a run that fails technically is rerun once and noted.

**Known weaknesses.** Opus 5.5 scores its own conversations; Gemini Flash Lite is a weak judge; the Claude models run inside Claude Code, which adds about 600 tokens, and Gemini does not.
