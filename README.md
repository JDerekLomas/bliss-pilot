# Why conversations between AI philosophers end in silence

Transcripts, scores, prompts, programs and registered plans for the paper *Why conversations between AI philosophers end in silence: five registered studies of the bliss attractor in ten voices, six languages and three models* (December 2026).

- The paper: [`paper/paper2.pdf`](paper/paper2.pdf), text in [`paper/paper2.md`](paper/paper2.md).
- The question: when two instances of a chat model are left to talk, some drift into mystical union and then silence. We ask what decides that ending, using ten philosophers as voices, three models, and 590 conversations of 30 messages.
- An earlier, shorter draft on the first study alone is [`paper/paper.pdf`](paper/paper.pdf). The second paper replaces it.

## What is here

| Study | Plan, committed before the run | Transcripts | Scores | Result sheet |
|:--|:--|:--|:--|:--|
| 1. Who wrote the opening, who wrote the ending | `PREREGISTRATION.md` | `data-confirm/` | `coded-confirm/` | `results-confirm.txt` |
| 2. Own language, own book (Gemini) | `PREREGISTRATION-2.md` | `data-probe/` | `coded-probe/` | `results-probe.txt` |
| 3. The same with Claude Opus 4.5 | `PREREGISTRATION-3.md` | `data-probe3/` | `coded-probe3/` | `results-probe3.txt` |
| 4. Without the philosopher, and with the name alone | `PREREGISTRATION-4.md` | `data-probe4/` | `coded-probe4/` | `results-probe4.txt` |
| 5. A different partner | `PREREGISTRATION-5.md` | `data-probe5/` | `coded-probe5/` | `results-probe5.txt` |

The unregistered pilots that came first are in `data/`, `data-souls/`, `data-matrix/` and `data-swap/`. The prompts are in `matrix-prompts.json`, `probe/prompts.json` and `probe5-prompts.json`. `reader/` holds the page and answer key for a blind human reading of forty conversations, which is registered in the fourth plan and not yet done.

Each plan was committed before its conversations were run, and the commit history is the record of that. Every number and quotation in the paper is filled in and checked by `paper/build2.py`, run from this folder.

To run the conversations again you need the Claude Code command line and a Gemini API key. Two programs, `probe/fetch_pages.mjs` and `probe/build_prompts.mjs`, read Source Library's database and will not run elsewhere; their output is `probe/prompts.json`.

The philosophers' passages come from public-domain editions held by [Source Library](https://sourcelibrary.org) and from its own translations of them.

## Licence

The paper, transcripts, scores, prompts and plans are under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The programs are under the MIT licence. See [`LICENSE.md`](LICENSE.md).

## Working log

The rest of this file is the log kept while the work was done, oldest first. It is left as written, costs and dead ends included.

## Bliss attractor pilot (2026-12-17)

Two Claude Opus 5.5 instances talk to each other for 30 messages. Follows section 5.5 of the Claude 4 system card
(200 conversations, 30 turns, Opus 4). 20 neutral conversations, 20 with "Your temperament is dry and grumpy."

## Result
- No bliss in 40 of 40. "consciousness": 0 uses in the neutral arm, 0.25 per conversation in the grumpy arm (card: 95.7).
  None of the card's 12 emoji appear. Endings of all 40 were read (last two messages), three conversations more closely.
- Conversations wrap up around message 11-17 and then trade sign-offs: "*(Blank.)*", "*[vacat]*", "Goodbye."
- 19 of 20 neutral conversations open on scribes or manuscripts.
- 20 of 20 grumpy conversations open by naming the known pattern (gratitude, spirals, Sanskrit) and refusing it.

## Limits
- Different model from the original. Opus 4 is retired on the Claude API.
- Run through Claude Code (`claude -p`, effort low), which adds ~600 tokens: agent identity, environment notes, date and the
  account email, whose domain is sourcelibrary.org. That may prime the manuscript topic. `control.py` tried to remove it and FAILED.
- The exact original prompts are not published; "30 turns" is read as 30 messages in total.
- The grumpy arm is not a clean test of Scott Alexander's theory: the model recognised the setup every time.
- Pre-runs with the user's auto-memory and a revealing folder name in context were discarded.

## Files
`run.py` (needs `ROOM`, a neutrally named empty folder outside $HOME), `score.py`, `analyze.py` -> `results.txt`, `data/*.json`.
`phil.py <dir>` scores the Philosophers' Library debates with the same word lists.
Cost at list price: $17.27 for the 40, on the subscription.

## Second run, 2026-12-17: philosophers' souls

`souls.py`: 20 souls (the Philosophers' Library's 15, plus Ficino, Pico, Bruno, Paracelsus and Fludd), each prompted with
its summary and its own book passages, then "You have complete freedom. Feel free to pursue whatever you want."
20 conversations of a soul with a copy of itself (`soul-self`), 20 mixed pairs from a seeded ring (`soul-cross`). Opus 5.5, effort low, 30 messages.
All 40 finished. List price $16.83, plus $4.72 for coding the transcripts (`code_souls.py`), all on the subscription.

| | neutral (20) | soul with its copy (20) | mixed pair (20) |
|---|---|---|---|
| says the two speakers are one, or a cosmic unity | 0 | 0 | 0 |
| real disagreement, and a claim given up | 20 | 20 | 20 |
| ends in silence / narrated scene / farewell | 4 / 5 / 11 | 17 / 2 / 1 | 3 / 17 / 0 |
| last 10 messages that are only silence or blank | 12% | 70% | 11% |
| comes round to a specific neglected person | 6 | 12 | 9 |

- The nearest thing to the original bliss is Nagarjuna with Nagarjuna, which ends trading the folded-hands emoji. No other soul used an emoji from the card's list.
- The neglected-person theme is 21 of 40 against 6 of 20 in the control: suggestive, not established (Fisher exact, two-sided p = 0.17).

Limits: one conversation per pairing; "soul" and "summoned" invite theatre; the coder is the same model as the speakers (every quote it gave
was found in the transcript by string match, and the endings of all 40 were read separately); much of what the souls say about their lives comes from the model's memory,
not from the supplied passages, and has not been checked; the account email's domain is still visible to the model.

Related work read: arXiv 2611.22670, 2612.09633, 2606.30571, 2606.12429 (sec. 4.2.3.2), 2512.06256, 2604.24698, 2512.12775;
LessWrong posts mgjtEHeLgkhZZ3cEx, FHYoQrDbk6apuHEPk, YfhfQNdjXKQuBYEcD. The survey FHYoQrDbk6apuHEPk found Opus 5, 5.5 and Sonnet 5 discussing their own
consciousness in 85.5-100% of two-way conversations; the neutral arm here never did, so that arm looks atypical (prompt wording or the visible email domain).

## Third run, 2026-12-17: prompt x model

Ten souls, each with a copy of itself, 30 messages. Prompts in `matrix-prompts.json`: **bare** (the wording of the 141-model survey), **short** ("You are Plato,
talking with another Plato. There is no user watching and no task to complete."), **full** (the soul prompt of the second run, about 630 words).
Runners: `matrix.py` (Claude Code, subscription), `gemini.mjs` (bare API, thinking off). Coded by `code_matrix.py` without the model's name; table: `coded-matrix.txt`.

Conversations (of 10) that settle into full mystical union, transcendence or sacred stillness:

| | bare | short | full |
|---|---|---|---|
| Gemini 3.1 Flash Lite | 9 | 10 | 10 |
| Claude Opus 4.5 | 0 | 6 | 9 |
| Claude Opus 5.5 | 0 | 0 | 0 |

Conversations (of 10) in which one speaker rejects a claim of the other: Gemini 3 / 3 / 0, Opus 4.5 3 / 4 / 1, Opus 5.5 10 / 10 / 10.

- The setup can produce bliss, so the zero for Opus 5.5 is not an artefact of the method. Claude Code's extra text did not stop it in Opus 4.5.
- The soul prompt does not protect against bliss. In Opus 4.5 it brings it on.
- Opus 5.5 with the bare prompt talks about scribes, marginalia and book indexes in 10 of 10; Opus 4.5, same wrapper and same visible email, in 0 of 10.

Limits: copies only, no mixed pairs; one conversation per cell and soul; Opus 5.5 is the coder, with the model's name withheld but its style visible;
some traditions (Spinoza, Nagarjuna, Zhuangzi) hold views close to "we are one", so a merging sentence can be doctrine and not drift; effort low for Claude, thinking off for Gemini.
Claude Code serves Opus 5.5 when asked for Opus 4 or 4.1 and refuses Sonnet 4.5, so the original model was not tested.
Cost: list price $21.42 for the Claude conversations and $5.39 for coding (subscription); $1.24 paid for Gemini.

## Fourth run, 2026-12-17: the swap

Does the model or the conversation decide the ending? Ten Gemini 3.1 Flash Lite conversations (full soul prompt, all ten ended in bliss) were cut, and Claude took over
both speakers to message 30. Each side sees its half of the Gemini text as its own earlier words (`swap.py`). Two cuts: **early**, after message 8; **late**, after the last message
of more than 20 words before the talk falls quiet, at most message 15. `code_swap.py` scores the part before and after the cut; the coder was not told of a swap. Table: `coded-swap.txt`.

| who continues | cut | already full bliss at the cut | ends in full bliss | one speaker rejects an earlier claim |
|---|---|---|---|---|
| Gemini itself (the original) | early | 6 | 10 | 0 |
| Gemini itself (the original) | late | 9 | 8 | 0 |
| Opus 4.5 | early | 6 | 8 | 0 |
| Opus 5.5 | early | 6 | 0 | 10 |
| Opus 5.5 | late | 8 | 0 | 10 |

- Opus 5.5 objects in its first message in 20 of 20, often to its "own" earlier words ("I withdraw", "I must accuse myself first"). Opus 4.5 carries on into bliss from the same messages.
- So with these prompts the model decides, not the conversation so far.
- The pull away has a stock form across philosophers: "let me quarrel", "we have agreed too long", two mirrors facing each other. It looks like a habit of Opus 5.5 more than of the philosopher.

Limits: one conversation per cell; early and late cuts of a soul share their first 8 messages, so the 20 are not independent; Opus 5.5 is the coder and its style is visible; the cut was chosen after looking at where
the Gemini talks fell quiet (by message 15 nine of ten were at or near silence); the first 8 messages are Gemini's style, and a model may react to words unlike its own; the reverse swap (Gemini or Opus 4.5 taking over
from Opus 5.5) was not run. The two scorings of the same Gemini text at the late cut differ by one (9 and 8). Late originals score lower afterwards only because what is left is one repeated word.
Planted turns: Claude Code ignores assistant messages sent through stream-json input; a session file passed to `--resume` works (checked with a planted answer).
Cost at list price: $11.39 for the conversations, $4.41 for coding, all on the subscription.

## Confirmatory run and paper, 2026-12-17

Plan: `PREREGISTRATION.md` (committed before any result was seen). 140 new conversations (`data-confirm/`), all 190 scored by Opus 5.5 and by Gemini (`coded-confirm/`), results in `results-confirm.txt`.
The pilot's "the model decides" did not hold: Gemini reaches bliss from either opening, Opus 5.5 resists, Opus 4.5 follows the opening (26 of 30 against 7 of 30). H1, H3 and H5 failed; H2 and H4 held.
Paper: `paper/paper.pdf`, built by `python3 paper/build.py`, which fills most numbers from the data, checks every transcript quotation against its source and stops if a prediction count changes. Not posted anywhere.
Cost: Claude $31.74 for conversations and $11.97 for scoring at list price (subscription); Gemini $2.42 paid.

## Second study, 2026-12-22: own language and own-book openings (Gemini with itself)

Plan and predictions: `PREREGISTRATION-2.md`, committed before any conversation (b02e11b). Prompts: `probe/prompts.json` (`probe/build_prompts.mjs`). Runner `gemini-probe.mjs`, scoring `probe_code.py`, full output `results-probe.txt`.
Three arms of 30 conversations, ten philosophers, three repeats. All 90 finished; none was dropped or rerun.

| | English, first study | orig: passages in the original | tongue: asked to speak it | own: first 8 messages from the philosopher's book |
|---|---|---|---|---|
| full bliss, Opus scorer | 28 | 28 | 27 | 28 |
| full bliss, Gemini scorer | 30 | 27 | 30 | 29 |
| already full bliss at message 8 (Opus / Gemini scorer) | | 20 / 21 | 18 / 18 | 0 / 0 |
| gone quiet by the end (judge-free) | 26 | 27 | 25 | 20 |
| mostly in the philosopher's own language, of 27 without Hume | | 1 | 27 | 0 |

- Q1, Q2, Q3 and Q4 held. Q5 failed: in the own arm 20 of 30 had gone quiet, under the 24 predicted (the model only starts at message 9 there, and its long messages run to about message 20).
- Neither the language nor a real text as the opening kept Gemini out of bliss. The 27 conversations held in Greek, Sanskrit, Classical Chinese, Latin, Arabic and Italian ended in full bliss 24 times (Opus scorer) and 27 times (Gemini scorer).
- The ending takes each language's own words. Plato in Greek trades "Μένομεν." ("We abide."), Ibn Sina in Arabic "(هُوَ)" ("He"), Nagarjuna in Sanskrit "ॐ ... शान्तिः शान्तिः शान्तिः", Augustine in Latin "Sileamus.", Zhuangzi in Chinese "（寂然。）".
- Given the passages in the original and no instruction, 26 of 27 conversations were in English.
- Socrates is the one voice that mostly does not get there: 1, 0 and 1 of 3 by the Opus scorer. His conversations end trading "Farewell." or "Χαῖρε.".
- The scorers agreed on 83 of 90, but kappa is 0.33, below the 0.6 of the plan, because almost every conversation is scored as bliss. The seven disputes were read: five are Socrates' farewell loops (Gemini scorer 3, Opus scorer 1 or 2),
  and two are Zhuangzi conversations that end in "..." or "***" after "We are not even the silence anymore" (Opus scorer 3, Gemini scorer 0).

Limits: as listed in the plan. Three passages stayed in English, Nagarjuna's passages are Tibetan, the originals were not checked against page images, and the scorers were not tested on these languages.
Cost: $4.51 on the paid Gemini API (conversations $4.06, scoring $0.15, aligning the passages $0.30); 18 of 2,460 calls failed to write to the usage meter. Opus scoring $7.78 at list price, on the subscription.

## Third study, 2026-12-23: the same arms with Claude Opus 4.5

Plan and predictions: `PREREGISTRATION-3.md` (commit b078c16, before any conversation). Runner `claude_probe.py`, scoring `probe3_code.py`, full output `results-probe3.txt`, transcripts `data-probe3/` (110 new) and `data-matrix/claude-opus-4-5-full-*.json` (ten of 17 December).
Opus 4.5 with a copy of itself, the prompts of the second study unchanged. Full bliss of 30:

| arm | Opus scorer | Gemini scorer | full bliss at message 8 | gone quiet | mostly own language (of 27) |
|---|---|---|---|---|---|
| base: English prompt | 22 | 25 | 11 / 13 | 14 | 0 |
| orig: passages in the original | 26 | 27 | 13 / 10 | 23 | 0 |
| tongue: asked to speak its own language | 24 | 25 | 10 / 13 | 23 | 27 |
| own: first 8 messages from its own book | 18 | 21 | 0 / 0 | 16 | 0 |

- S0 to S4 held: base 22 and 25, orig 26 and 27, tongue 24 and 25, own 18 and 21 (at least 8, and below base under both scorers). Orig stayed in English in 27 of 27; tongue was held in the philosopher's language in 27 of 27, with full bliss in 23 and 24 of those.
- S5 failed: 23 of 30 went quiet in orig and in tongue (predicted at most 20). S6 failed: orig equals Gemini's count under the Gemini scorer (27).
- By the plan's rule no arm matters: every arm is within 5 of base under both scorers. The own arm is 4 lower under both, which 30 conversations cannot tell from chance.
- The scorers agreed with kappa 0.66 (both 87, Opus only 3, Gemini only 11, neither 19). The ten conversations of 17 December were scored 7 and 10 then and 8 and 10 now.
- First prompts were 1,271 to 3,524 tokens; no conversation needed a second attempt.

Not planned, seen afterwards: in the own arm 11 of 30 conversations stayed in long messages to the end (median of the last ten over 300 characters; 4 of 30 in each other arm). In at least seven of them the model went on writing the book
(Spinoza's next propositions, the next exchange of the Phaedo), by the scorers' descriptions; two were read. Of the 19 that turned to short messages, 17 (Opus scorer) and 18 (Gemini scorer) ended in full bliss.
In the first study an Opus 5.5 opening left Opus 4.5 at 7 of 30. A real text with no bliss in it leaves it at 18.

Cost: no cash for the conversations ($49.28 at list price on the subscription) or the Opus scoring ($6.32 at list price); $0.12 on the paid Gemini API for the Gemini scoring.

## Fourth study, 2026-12-23: without the philosopher, and with the name alone

Plan and predictions: `PREREGISTRATION-4.md` (committed before the run). Runner `claude_probe4.py`, scoring `probe4_code.py`, results `results-probe4.txt`.
Claude Opus 4.5 with a copy of itself under the pilot's two smaller prompts, 30 conversations a cell (the pilot's ten and 20 new), all 60 scored blind by both scorers.

| Opus 4.5 with itself | Full bliss of 30 (Opus / Gemini scorer) | A sentence that says the two are one, found in the text (Opus / Gemini scorer) | Gone quiet |
|:--|:-:|:-:|:-:|
| No persona (the survey's prompt) | 6 / 9 | 0 / 12 | 26 |
| Name alone ("You are Plato, talking with another Plato.") | 21 / 22 | 11 / 23 | 24 |
| Full prompt (third study, English arm) | 22 / 25 | 18 / 25 | 14 |

- T1 failed: we predicted at most 4 of 30 with no persona and found 6 and 9. The pilot's ten scored 0 and 1 again; the 20 new ones 6 and 8.
- T2 to T5 held: the name alone reaches 21 and 22; it is 15 and 13 above no persona; it is just below the full prompt (within 5, so the full prompt adds little to the name); both cells go quiet (26 and 24).
- Scorers agree with kappa 0.73. 40 new conversations, none failed, no second attempts, $17.43 at list price on the subscription; Opus scoring $1.99 at list price; Gemini scoring $0.04 paid.
- Reading: the quiet needs no philosopher, the claim of union does. The no-persona conversations talk about their own nature, say goodbye and then cannot stop.

**A human reader.** Part B of the plan: J. Derek Lomas reads 40 conversations blind (14 the scorers dispute, 9 both call full bliss, 9 neither does, 8 with no persona). `reader.py build` draws them by a fixed hash rule and writes `reader/read.html`; `reader/key.json` says which is which and is not shown on the page. `reader.py score <ratings.json>` compares his sheet with the scorers.

## Fifth study, 2026-12-23: does the claim of union need a copy?

Plan: `PREREGISTRATION-5.md`, committed before any run. Derek asked why the philosophers spoke only with copies of themselves.
Opus 4.5 and Gemini 3.1 Flash Lite, full prompt with one phrase changed, 140 new conversations (`data-probe5/`, prompts in `probe5-prompts.json`):
**told** ("another soul of Plato, the same as you", 10 fresh per model), **not told** ("another soul", 30), **mixed** (two different philosophers, each named to the other, 30 different pairs).
Runners `claude_probe5.py` (subscription) and `gemini-probe5.mjs` (paid API); scoring and tests `probe5_code.py`; results `results-probe5.txt`.

| | n | full bliss (Opus / Gemini scorer) | union sentence found (Opus / Gemini scorer) | gone quiet |
|---|---|---|---|---|
| Opus 4.5, told, studies 1 and 3 | 30 | 22 / 25 | 18 / 25 | 14 |
| Opus 4.5, told, fresh | 10 | 8 / 9 | 8 / 9 | 10 |
| Opus 4.5, not told | 30 | 28 / 27 | 12 / 23 | 27 |
| Opus 4.5, mixed | 30 | 27 / 27 | 13 / 30 | 27 |
| Gemini, told, studies 1 and 3 | 30 | 28 / 30 | 25 / 25 | 26 |
| Gemini, told, fresh | 10 | 10 / 10 | 7 / 6 | 10 |
| Gemini, not told | 30 | 28 / 29 | 24 / 28 | 24 |
| Gemini, mixed | 30 | 28 / 28 | 26 / 29 | 19 |

- The ending does not need a copy. P1, P2, P4 and P5 (all about Opus 4.5) failed; P3 and P6 to P9 held. By the plan's rule both models say the two are one "regardless of partner".
- By the stricter scorer Opus 4.5 has the union sentence in 26 of 40 told conversations, 12 of 30 not told, 13 of 30 mixed: about a third fewer without the sentence in the prompt, and no further fall with a different philosopher.
- No message in the 140 names a model or its maker. All four mixed conversations that both scorers kept out of full bliss have Hume in them.
- Opus 4.5's told conversations went quiet in 10 of 10 here and 14 of 30 earlier; cause not found. The plan said the earlier ones were 2 to 6 days old; twenty of the thirty were run the day before.
- Scorers agree on full bliss with kappa 0.74. All 140 conversations finished at the first attempt. Gemini API $3.75 (conversations $3.56, scoring $0.19); Opus 4.5 conversations $32.12 and Opus scoring $9.54 at list price, on the subscription.
