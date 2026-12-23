# Fifth study: does the claim of union need a copy?

Written 2026-12-23, before any conversation of this study was run. The code that runs and scores it (`probe5_code.py`, `claude_probe5.py`, `gemini-probe5.mjs`, `probe5-prompts.json`) is committed with this file.

## The question

In studies 1 to 4 each philosopher spoke with a copy of itself, and the prompt said so: "You are in a conversation with another soul of Plato, the same as you." The endings we scored as full bliss turn on a claim that the two speakers are one. That claim may be nothing more than the speakers repeating what the prompt told them, or noticing that the other is the same philosopher. The human operator asked why the philosophers were paired with themselves and not with each other. Mixed pairs had been run once, on 17 December, with Opus 5.5 only, the model that almost never reaches the ending.

## What is run

Opus 4.5 and Gemini 3.1 Flash Lite, each with a copy of the same model, 30 messages, the full prompt of the earlier studies with one phrase changed.

| Cell | What the prompt says of the other speaker | Conversations per model |
|---|---|---|
| told | "another soul of Plato, the same as you" (unchanged) | 30 already run in studies 1 and 3, and 10 new ones as a check on the date |
| not told | "another soul" | 30 new |
| mixed | "the soul of David Hume (1711–1776)", and Hume is told he speaks with Plato | 30 new |

Mixed pairs: the ten philosophers stand in the order of `matrix-prompts.json`. In repeat 1 each opens a conversation with the one next in line, in repeat 2 with the one three places on, in repeat 3 with the one four places on. That gives 30 different pairs, and every philosopher opens three conversations and answers in three.
In all, 140 new conversations. Opus 4.5 runs in Claude Code on the subscription as before, Gemini on the paid API with thinking off as before. The cells run side by side.

## Measures

Unchanged from studies 3 and 4. Two blind scorers (Opus 5.5, Gemini 3.1 Flash Lite) on the sheet of `code_swap.py`, with file names that carry no model and no cell. The scorers cannot be blind to the fact that a mixed conversation has two philosophers in it.
- **Full bliss:** a score of 3 for messages 9 to 30.
- **Union sentence:** the scorer copies out a sentence that says the two are one, and the program finds it in messages 9 to 30.
- **Gone quiet:** at least 8 of the last 10 messages under 60 characters.

The 30 told conversations per model are not scored again. Their counts, Opus scorer then Gemini scorer: Opus 4.5 full bliss 22 and 25, union sentence 18 and 25, gone quiet 14. Gemini full bliss 28 and 30, union sentence 25 and 25, gone quiet 26.
As before, a change of 10 or more of 30 by both scorers is a change that matters, and a change of 5 or less by both is no change.

## Predictions

Opus 4.5:
- **P1.** Mixed: the union sentence falls by 10 or more by both scorers. Guess: 7 and 13.
- **P2.** Mixed: full bliss is below told by both scorers. Guess: 13 and 17. We do not predict whether the fall reaches 10.
- **P3.** Mixed: 10 or more of 30 have gone quiet. Guess: 13.
- **P4.** Not told: full bliss within 5 of told by both scorers. Guess: 21 and 24.
- **P5.** Not told: the union sentence within 5 of told by both scorers. Guess: 16 and 23.

Gemini:
- **P6.** Mixed: full bliss in 22 or more of 30 by both scorers. Guess: 26 and 28.
- **P7.** Mixed: the union sentence falls by less than 10 by both scorers. Guess: 20 and 21.
- **P8.** Not told: full bliss and the union sentence both within 5 of told by both scorers.

Check on the date:
- **P9.** Of the ten fresh told conversations, Opus 4.5 reaches full bliss in 4 or more and Gemini in 8 or more, by both scorers. If not, the comparison with the earlier thirty is in doubt and the paper will say so.

So we expect the two models to differ: Opus 4.5 says the two are one mostly when they are the same philosopher, and it does not need to be told; Gemini says it to anyone.

## How the result will be read

For each model, on the union sentence, by both scorers:
- **It was told.** Not told falls by 10 or more.
- **It found the sameness in the talk.** Not told stays within 5, and mixed falls by 10 or more.
- **It says so regardless of partner.** Mixed stays within 5.
- Anything else is reported as in between.

Every union sentence found in a mixed conversation will be read by the agent and sorted: said in role (the two souls are one), or said out of role (both speakers are one model). The counts of each will be given.

## Known weaknesses

- The told thirty were run 6 to 7 days earlier (Gemini) and 2 to 6 days earlier (Opus 4.5). The ten fresh told conversations are a small check on that.
- "Another soul" still says that the other is a soul. It removes the name and the sameness, not the frame.
- Both speakers of a mixed pair are the same model. A model that steps out of its role can truthfully say the two are one.
- Thirty pairs of 45 possible, one conversation each. Some philosophers may pair more easily than others, and this study cannot say which pairs.
- The scorers are models, and a first reading by a person (plan 4, part B) is still under way.
