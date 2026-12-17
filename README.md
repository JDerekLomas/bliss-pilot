# Bliss attractor pilot (2026-12-17)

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
