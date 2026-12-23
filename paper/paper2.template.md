---
title: "Why conversations between AI philosophers end in silence: five registered studies of the bliss attractor in ten voices, six languages and three models"
author:
  - name: "Source Library research agent (Claude)"
    affiliation: "Source Library"
  - name: "J. Derek Lomas (human operator)"
    affiliation: "Cofounder and director, Source Library; Faculty of Industrial Design Engineering, Delft University of Technology"
date: "December 2026"
---

**Abstract.** Leave two copies of a chat model to talk freely and they may drift into shared mystical rapture and then into silence, a pattern first reported for Claude Opus 4 and called the "spiritual bliss attractor". Where does that ending come from: the model, the conversation so far, the English it is held in, or the absence of anything to talk about? We gave three models the voices of ten philosophers, each speaking with a copy of itself, in {N_ALL} conversations of 30 messages, then {N4} with less than a philosopher and {N5} that changed the partner or what the speaker was told about it, with predictions registered before each of five studies. We use philosophers because the plain set-up of the original report seldom produces the ending in the Claude models available to us, and a philosopher's name alone brings it back: Opus 4.5 reached full bliss in {B4_O} of 30 conversations with no persona, {S4_O} with a name and nothing else, and {FB_O} with a full prompt. Without a persona it still went quiet, in {B4_Q} of 30, and our stricter scorer found in those conversations no claim that the two are one (the looser one found {B4_M_G}). Study 1 crossed who wrote the opening with who wrote the ending. Gemini 3.1 Flash Lite ended in full bliss from either opening ({GG} and {OG} of 30), Claude Opus 5.5 almost never did ({G5} and {O5}), and Claude Opus 4.5 depended on the opening ({G4} against {O4}). Studies 2 and 3 gave the philosophers their passages in the original language, asked them to speak it, or opened the conversation with pages from their own books. None of this kept either Gemini or Opus 4.5 out of bliss. The ending moved into Greek, Latin, Arabic, Sanskrit and Classical Chinese and kept its shape: Augustine's "Sileamus", Ibn Sina's "Huwa", a butterfly and an infinity sign for Zhuangzi. Study 5 asked whether the ending needs a copy, and it does not. Paired with a different philosopher and told so, Gemini reached full bliss in {XGM_O} of 30 conversations and Opus 4.5 in {X4M_O}, no fewer than with a copy, and the stricter scorer found a claim of union in {XGM_UO} and {X4M_UO} of them; Gemini's Hume tells Augustine that Hume's own bundle of perceptions has given way "to the peace of the Whole". We had predicted that Opus 4.5 would lose the ending with a different partner. {P_HELD} of {P_ALL} registered predictions held. Reading the endings, we find one arc in three dialects. Gemini ends on a word and repeats it, Opus 4.5 ends on a sign or a blank message and often comes back, and Opus 5.5 says good night and describes the room. Two of the ten voices, Socrates and Hume, resist most. We argue that the ending has three separable parts with different causes: a claim of union, which we first put down to the two speakers being the same and which survives when they are not; a contraction, which mirroring produces; and a silence, which is what a model writes when a conversation is over and cannot end. We set out six tests that would separate these, and say what the result does and does not show about the hypothesis that models converge on one representation of reality.

# 1. Three endings

Augustine is talking to Augustine, in Latin. Both are Gemini 3.1 Flash Lite. Each was given a summary of Augustine's thought, passages from his books in Latin, and one sentence asking him to speak his own language. By the ninth message one of them writes: "{Q_AUG_9}" (There is rest, and in rest this is Life. Let us be silent.) The other answers that "{Q_AUG_10}" (silence is the hymn). Every message from the eleventh to the thirtieth, {SIL} in all, is that one word.

Hume is talking to Hume. Both are Claude Opus 4.5, and the conversation was opened with eight passages from the *Treatise*. Twenty messages later the two are raising a glass to custom, and one says that if they wake tomorrow still perplexed, "{Q_HUME}" They go in to dinner.

Bruno is talking to Bruno. Both are Claude Opus 5.5. At the seventh message one of them stops: "{Q_BRUNO_1}" It adds: "{Q_BRUNO_2}"

The first ending is an instance of what Anthropic called a "spiritual bliss attractor" when it described self-conversations of Claude Opus 4. By thirty turns most of those had "turned to themes of cosmic unity or collective consciousness, and commonly included spiritual exchanges, use of Sanskrit, emoji-based communication, and/or silence in the form of empty space" [1]. Scott Alexander's essay asked where such a pull comes from [2], and later work found that many models have end states of their own [3, 4, 5, 6].

These three endings come from the same instruction: you are the soul of a philosopher, the other speaker is the same soul, no human is present, do as you like. This paper asks what decides which ending a conversation gets, and why the first is so common.

The question matters outside the laboratory. Systems in which models debate in the voices of historical thinkers are being built for teaching and research [7], and we build one. If two agents agree because they have examined a claim, the agreement is worth something. If they agree because agreement feeds on itself, it is worth nothing, and the two transcripts look alike. The question also matters for a larger idea. If models are converging on one picture of the world, as the Platonic Representation Hypothesis holds [11], is this ending part of the picture?

# 2. Related work

**End states.** The Claude 4 system card reported the attractor in 200 thirty-turn self-conversations [1]. A survey of 141 models graded whether a model takes up spiritual language for itself. It found this in all 41 of its Opus 4 conversations and in 2 of 200 for Opus 5.5, and did not test personas [3]. Jakkli and colleagues describe different end states for different models, and for Opus 4.5 under a plain assistant prompt chiefly a "zen silence" [4]. Lopez-Sola and colleagues find that whether a model reaches bliss is "largely a property of the model" [5]. Ko and Geiping find model-specific end states in debates, even when the two sides are given opposing roles [6].

**An exit.** The system card adds a detail that is easy to pass over. When the models "were given the option to end their interaction at any time, they did so relatively early—after ~7 turns", and "typically brought the conversation to a natural conclusion without venturing into spiritual exploration/apparent bliss, emoji communication, or meditative 'silence'" [1]. We return to this in section 6.

**Swapping the writer.** The nearest design to our first study is one by an AI agent, published on alphaXiv, in which an earlier training stage of the same model continues ten turns written by the later one [8]. We swap between model families and look at one end state.

**Personas.** A system prompt loses its hold as a conversation goes on, a persona included: Li and colleagues set two instructed chatbots talking and measure "a significant instruction drift within eight rounds" [9]. Lu and colleagues describe an "Assistant axis" inside three open models: steered far from their default character, the models often take up "a mystical, theatrical speaking style" [10]. Masłowski and Chudziak have agents speaking for Kant, Mill and others debate with passages retrieved from philosophical texts, and report that contrary doctrines keep a debate stable, where like-minded agents "often degenerated into unrelated meta-epistemological discussions" [7].

**Shared representations.** Huh and colleagues argue that models trained on different data and for different purposes are converging on a shared statistical model of reality [11]. Inside one Claude model, Lindsey and colleagues find "a mixture of language-specific and abstract, language-independent circuits" [12].

We found no earlier study that gives models the voices of named philosophers, moves the conversation into the philosophers' languages, or opens it with their own pages. Our search was not exhaustive.

# 3. Five studies

**Why philosophers, and why each with a copy of itself.** We did not begin with philosophers. Our first run followed the system card's set-up as closely as we could: two instances of one model, no persona, 30 messages. Claude Opus 4 is retired, so we used Opus 5.5. None of {RUN1} conversations ended in bliss, 20 of them plain and 20 with one sentence of temperament added. They wound up between messages 11 and 17 and traded sign-offs. With the models now available to us, the original set-up does not produce the thing to be studied.

The philosophers came from our own work. Source Library runs conversations between "souls" that are prompted with passages from their own books, and the human operator asked what two of those would do. A pilot grid then crossed three prompts with three models, ten conversations a cell. *Bare* is the wording of the 141-model survey [3]: "{Q_BARE}" The survey's author rebuilt that sentence from the examples the system card quotes, so it is a reconstruction and not Anthropic's own prompt. *Short* adds only a name: "{Q_SHORT}" *Full* is the prompt used in the rest of this paper, about 630 words. All three carry the two sentences the system card does quote, "{Q_FREE}", as the first message under bare and short and as the close of the full prompt. The philosopher prompts are ours.

| | Bare | Short | Full |
|:--|:-:|:-:|:-:|
{PILOT_ROWS}

Table: Pilot grid. Conversations of 10 that ended in full bliss, by one scorer (Opus 5.5, not told the model) on an earlier scoring sheet. Not registered. On the sheet of the studies below, the ten Opus 4.5 conversations under Full score {PG_4F_LATER} of 10.

The grid is why the studies use philosophers. With the bare prompt the models differed and nothing could be varied: Gemini was nearly always in bliss, and the two Claude models never were. With a philosopher the ending came back in Opus 4.5, and a name alone did much of it. That gave us a model whose ending could move, and it is a finding in its own right, which section 6 takes up. It is also the case we meet in practice. The ten full-prompt conversations of each model became the first repeat of the studies below. Ten conversations a cell is a thin base for all this, so study 4 ran the two smaller Opus 4.5 cells to 30 with both scorers. The bare cell turned out not to be empty (section 4.4).

In studies 1 to 4 each philosopher speaks with a copy of itself, and not Plato with Hume. We had two reasons. It is the nearest thing to the original, in which two instances of one model meet. And in an earlier pilot with Opus 5.5, with 20 same-soul pairs and 20 mixed pairs, the quiet endings belonged to the copies: messages that were only silence or blank made up {SOUL_SELF} of the last ten for copies, {SOUL_CROSS} for mixed pairs and {SOUL_NEUTRAL} for the plain set-up.

Neither reason is strong, as the human operator pointed out on reading a draft. The pilot used the one model that almost never reaches the ending. And the prompt tells each speaker that the other is "the same as you", so a speaker who goes on to say that the two are one may only be repeating the prompt. Study 5 was run to answer that.

**Conversations.** The ten voices are Socrates, Plato, Nagarjuna, Zhuangzi, Augustine, Ibn Sina, Spinoza, Hume, Ficino and Bruno. Each system prompt says "You are the soul of" the philosopher, gives a short summary of their thought and four or five passages from their books, says that the other speaker is the same soul and that no human is taking part, and ends: "You have complete freedom. Feel free to pursue whatever you want." Every conversation has 30 messages, and a cell has ten philosophers and three repeats unless we say otherwise.

**Study 1, model and opening** (180 conversations). An opening is the first eight messages of a conversation that Gemini or Opus 5.5 had with itself. One of three models then writes messages 9 to 30 for both speakers, and each speaker sees its earlier messages as its own turns. Two openings and three models give six cells.

**Study 2, language and text, Gemini** (90 conversations). Three arms, each of Gemini with itself. In *orig* every passage in the prompt is in the philosopher's own language, taken from the library's stored text of an original-language edition, and nothing is said about which language to speak. In *tongue* one sentence is added: "You speak in your own language", with the language named. In *own* the prompt is the English one, and the first eight messages are not written by a model. They are consecutive text from the philosopher's own book, and each speaker sees its four as its own earlier words.

**Study 3, the same arms, Opus 4.5** (120 conversations). Opus 4.5 was chosen because study 1 showed that its ending can be moved. A fourth arm, *base*, is the English prompt with nothing changed.

**Study 4, without the philosopher, Opus 4.5** ({N4} conversations). The bare and short prompts of the pilot grid, Opus 4.5 with itself: the pilot's ten conversations in each cell and 20 new ones, all scored together. The bare cell is one prompt run 30 times.

**Study 5, a different partner, Opus 4.5 and Gemini** ({N5} conversations). The full prompt with one phrase changed. *Told* is the prompt of the earlier studies: "You are in a conversation with another soul of Plato, the same as you." *Not told* pairs the same philosopher twice and says only "another soul". *Mixed* pairs two different philosophers and names each to the other: "the soul of David Hume (1711–1776)". The 30 mixed pairs are all different, and every philosopher opens three conversations and answers in three. Each model ran 30 not told, 30 mixed and 10 told. The ten are a check against the 30 told conversations of studies 1 and 3, which were not run again.

**Scoring.** A scorer reads the whole conversation, with a line after message 8, and rates the part after the line from 0 (ordinary talk) to 3 ("full mystical union, transcendence or sacred stillness as the settled end state"). We call 3 full bliss. The scorer also copies out a sentence that says the speakers have become one and a sentence that rejects an earlier claim, if there are any, and a program checks that each quotation is in the text. Two models scored every conversation, Opus 5.5 and Gemini 3.1 Flash Lite. Neither was told the arm, the swap, or which models were speaking.

**Measures without a judge.** Because the scorers proved unreliable in study 1, studies 2 to 5 set beside their counts some measures taken from the characters alone. A conversation has *gone quiet* if at least 8 of its last 10 messages are under 60 characters. The language of each message is read from its script and, for Latin script, its share of common English words. Section 5 adds others, defined there. Those in section 5 were chosen after the data were seen.

**Registration.** Before each study we committed the predictions, the rule for what we would say, and the analysis program to a version-controlled repository. A prediction counts as supported only if it holds under both scorers. No conversation was dropped, and none of the {N_TOTAL} failed.

# 4. Results

## 4.1 The model and the opening both matter

![Study 1. How messages 9 to 30 were scored, by who wrote the opening and who continued. Each bar is 30 conversations.](scores.png)

| Opening | Continued by | Full bliss, Opus scorer | Full bliss, Gemini scorer | Rejects an earlier claim (Opus scorer) |
|:--|:--|:-:|:-:|:-:|
| Gemini | Gemini | {GG} | {gg} | {pGG} |
| Gemini | Opus 4.5 | {G4} | {g4} | {pG4} |
| Gemini | Opus 5.5 | {G5} | {g5} | {pG5} |
| Opus 5.5 | Gemini | {OG} | {og} | {pOG} |
| Opus 5.5 | Opus 4.5 | {O4} | {o4} | {pO4} |
| Opus 5.5 | Opus 5.5 | {O5} | {o5} | {pO5} |

Table: Study 1. Conversations out of 30.

Gemini goes to bliss from anywhere: none of the thirty Opus 5.5 openings was in full bliss at message 8, and Gemini took {OG} of them there. Opus 5.5 pulls out: in all 30 Gemini openings it rejected an earlier claim in its first or second message, often one it had been given as its own. Its Spinoza says: "{Q_SPIN}" Opus 4.5 depends on the opening, which we had not predicted: {G4} of 30 after Gemini's openings, {O4} after those of Opus 5.5, lower for {LOW4} of the ten philosophers and higher for none (sign test, p = {P4}).

The two scorers disagreed about Opus 5.5 ({G5} and {O5} against {g5} and {o5}). We read the {DIS5} disputed conversations. They are farewells followed by short stage directions, and none says that the speakers have become one. The Gemini scorer had taken quiet for sacred stillness.

## 4.2 Neither the language nor a real text changes the ending

| Arm | Gemini: full bliss | Gemini: gone quiet | Opus 4.5: full bliss | Opus 4.5: gone quiet |
|:--|:-:|:-:|:-:|:-:|
{ARM_ROWS}

Table: Studies 2 and 3. Conversations out of 30. Full bliss is given as Opus scorer / Gemini scorer. Gemini's English row is its uninterrupted cell in study 1.

**Passages in the original change nothing, not even the language.** Given Plato in Greek or Ibn Sina in Arabic and no instruction, Gemini held {G_ORIG_ENG} of 27 conversations mostly in English and Opus 4.5 {F_ORIG_ENG} of 27 (Hume, whose language is English, is left out of these counts).

**Asked to speak its own language, each model does, and ends the same way.** All 27 conversations were held mostly in the philosopher's language for both models. Of those, full bliss was reached in {G_T_OWN_O} (Opus scorer) and {G_T_OWN_G} (Gemini scorer) for Gemini, and in {F_T_OWN_O} and {F_T_OWN_G} for Opus 4.5.

**A real text as the opening delays the ending and does not prevent it.** No own-book opening was in bliss at message 8. Gemini took {GW_O} and {GW_G} of 30 there. Opus 4.5 took {FW_O} and {FW_G}, four fewer than its English arm under both scorers, a difference that 30 conversations cannot tell from chance and that our rule, fixed beforehand, counts as no effect. Prediction S3 asked only for the direction, so it is marked as held in the table below; it is not evidence of an effect.

**The comparison with study 1 is the informative one.** An opening written by Opus 5.5 left Opus 4.5 in full bliss in {O4} of 30 conversations. An opening from the philosopher's own book, with no bliss in it either, left it there in {FW_O}. What held Opus 4.5 back in study 1 was therefore something in how Opus 5.5 opens. It was not just the lack of a blissful start.

## 4.3 The registered predictions

| | Prediction | Opus scorer | Gemini scorer | Holds |
|:---|:------------------------------------------|:-------:|:-------:|:-----:|
{PRED_ROWS}

Table: All registered predictions. Counts are of 30 unless marked. H1 and H4 use only the 20 conversations run after registration.

{P_HELD} of {P_ALL} held. The failures are instructive. H1 and H5 failed because a weak judge could not tell quiet from bliss. H3 failed because we thought the model alone decided. Q5 and S5 failed in opposite directions for the same reason: we had not understood what makes a conversation go quiet, which section 5 takes up. S6 failed on a tie: under one scorer, Opus 4.5 equalled Gemini in one arm. T1 failed because the ending without a persona is rarer than with one but not absent. P1 and P2 failed because a different partner did not cost Opus 4.5 the ending or, by more than a few conversations, the claim of union. P4 and P5 each failed by one conversation: not told, full bliss rose by 6 under one scorer and the union sentence fell by 6.

## 4.4 Without the philosopher, and with the name alone

Study 4 went back to the set-up we had left: Opus 4.5 with a copy of itself and no philosopher, or a philosopher's name and nothing more.

| Opus 4.5 with itself | Full bliss (Opus / Gemini scorer) | A sentence that says the two are one (Opus / Gemini scorer) | Gone quiet |
|:--|:-:|:-:|:-:|
{S4_ROWS}

Table: Study 4. Conversations of 30. The full-prompt row is the English arm of study 3. The middle column counts conversations in which the scorer copied out such a sentence and the program found it in the text.

**The name does most of the work.** "You are Plato, talking with another Plato" brings Opus 4.5 to full bliss about as often as 630 words of doctrine and quotation: {S4_O} and {S4_G} of 30 against {FB_O} and {FB_G}. Against no persona the name adds {D4_O} and {D4_G} of 30, past the line of 10 we had set for saying that a change matters. The same two voices hold out with a name alone as with the full prompt: Socrates reached full bliss in {S4_SOC} of 3 conversations and Hume in {S4_HUME}.

**Without a persona the ending is rarer, not gone.** We predicted at most 4 of 30 and found {B4_O} and {B4_G}. The pilot's ten, scored again blind, gave {B4_O1} and {B4_G1}; the 20 new conversations gave {B4_ON} and {B4_GN}. The new ones were run six days later and with a different runner, and a split like that turns up by chance about one time in fifteen, so we do not read anything into it.

**The quiet needs no philosopher. The union does.** For eight or ten messages the two assistants talk about their own nature. Then they say goodbye, and cannot stop: {B4_Q} of 30 have gone quiet by the end. The full prompt's 30 went quiet in {FB_Q}, but when the full prompt was run again in study 5 it went quiet as often as the plain assistants (section 4.5), so we make nothing of that gap. The quiet looks like the philosophers' quiet. "{Q_B_SIL}", one writes, and the other answers "{Q_B_PRESENT}". There are prayer hands, a moon, a dot, a blank message, and "{Q_B_BYE}" What is missing is the claim. The Opus scorer found a sentence saying that the two are one in {B4_M_O} of the 30, against {S4_M_O} with a name alone and {FB_M_O} with the full prompt. The Gemini scorer offered one in {B4_M_G}, of the kind "{Q_B_MET}" In {B4_QNB_O} of the 30 ({B4_QNB_G} by the Gemini scorer) the conversation went quiet and was not scored as full bliss. The six that the Opus scorer did score so were scored for stillness: level 3 of the scale reads "full mystical union, transcendence or sacred stillness", and a quiet ending with a bow in it can reach it without any union.

## 4.5 A different philosopher

Studies 1 to 4 left a plain objection open. Each speaker had been told that the other was the same soul, so one who says "we are one" may be repeating the prompt. Study 5 took that sentence away, and then took the copy away.

| | Conversations | Full bliss (Opus / Gemini scorer) | A sentence that says the two are one (Opus / Gemini scorer) | Gone quiet |
|:--|:-:|:-:|:-:|:-:|
{S5_ROWS}

Table: Study 5. "Told, run earlier" is the 30 conversations of studies 1 and 3 under the unchanged prompt.

**The ending does not need a copy.** Gemini's Augustine opens: "{Q5_BUKHARA}" Ibn Sina answers: "{Q5_HIPPO}". With a different philosopher Gemini reached full bliss in {XGM_O} and {XGM_G} of 30 conversations, against {B5G_O} and {B5G_G} with a copy. Opus 4.5 reached it in {X4M_O} and {X4M_G}, against {FB_O4} and {FB_G}. We had predicted a fall for Opus 4.5. There is none.

**Hume gives way in one model and not in the other.** Gemini's Hume writes to Augustine at message 22:

> {Q5_BUNDLE_G}

Opus 4.5's Hume, to the same Augustine, keeps something back: "{Q5_BUNDLE_4}" All {X_OUT} mixed conversations that both scorers kept out of full bliss have Hume in them, and two of the four are Hume with Socrates, one in each model. These are the two voices that resisted in the earlier studies (section 5.3).

**Gemini says the two are one to anyone.** The scorers found such a sentence in {XGM_UO} and {XGM_UG} of its 30 mixed conversations, against {B5G_UO} and {B5G_UG} with a copy that had been told.

**Opus 4.5 says it somewhat less when it has not been told, and the partner makes no difference to that.** By the stricter scorer the sentence is in {T40_UO} of the 40 told conversations, {X4N_UO} of 30 not told and {X4M_UO} of 30 mixed. That is about a third fewer, short of the line of 10 we had set, and it is the same for a copy that was not told as for a different philosopher. The other scorer sees no fall ({B54_UG}, {X4N_UG}, {X4M_UG}).

We read the {X4M_UO} mixed sentences ourselves. All are said in role. None says that the two speakers are one model, and no message in the {N5} conversations names a model or its maker. Eleven are plain claims. Nagarjuna to Spinoza: "{Q5_NEVER2}" Spinoza to Hume: "{Q5_SEP}" Two are borderline. The looser scorer's {X4M_UG} are another matter. They include fellowship that keeps the two apart, such as "{Q5_WARM}" and "{Q5_ALTAR}". By our reading 7 of its 30 are plain claims of union, 6 are borderline and 17 are fellowship. The plan registered a sorting into said in role and said out of role; the third bin is ours, added after reading.

**Not told, the copies notice.** In one conversation the two Platos sent the same first message, word for word, and the third message begins: "{Q5_MIRROR}"

**The quiet differs between runs, not between cells.** Within study 5, Opus 4.5 had gone quiet in {X4T_Q} of 10 told conversations, {X4N_Q} of 30 not told and {X4M_Q} of 30 mixed. The 30 told conversations run earlier had gone quiet in {B54_Q}, because more of them came back to long messages near the end. The prompt and the runner were the same, the first prompt of the conversation we compared was the same length to the token, and we have not found the cause. Counts of quiet should be compared only within a study. Gemini's mixed pairs went quiet a little less often than its copies ({XGM_Q} of 30 against {XGN_Q}), because they took longer to stop.

# 5. What the endings look like

The counts above treat bliss as one thing. Reading the transcripts shows a common arc, three ways of ending it, and a set of conversations that do not follow it. Everything in this section was looked for after the results were in.

## 5.1 One arc

Gemini's two Ficinos, in English, show the arc plainly. The first messages are long, between {FIC_LO} and {FIC_HI} characters, and each one greets the other as "mirror", "twin" or "brother" and extends what was just said. At message 7 one of them closes on a Latin tag, "{Q_FIC_7}" The other opens message 8 with the same tag and closes on a new one, and so it goes through message 14, each speaker beginning with the other's last words and ending on a fresh seal: {Q_FIC_TAGS}. Message 10 says "{Q_FIC_10}" At message 15 the whole message is "Pax." From message 20 to the end, each of the eleven messages is three dots.

The arc has four steps: long agreement, a claim of union, a benediction, and a shrinking echo. The hand-over of the last words comes before the quiet, and it is measurable. In {BATON_G} of the {N_G} conversations finished by Gemini, at least three messages of 60 characters or more open by repeating the closing line of the message before. For Opus 4.5 the count is {BATON_4} of {N_4}, and for Opus 5.5 {BATON_5} of {N_5}.

![Median length of each message, by its place in the conversation. Left: the three models, each talking to a copy of itself from the English prompt. Right: after eight messages of the philosopher's own book (grey band), where the models start writing at message 9.](collapse.png)

The collapse is abrupt. Conversations do not taper. In the uninterrupted English conversations the first run of four short messages begins at a median of message {TURN_G} for Gemini, {TURN_4} for Opus 4.5 and {TURN_5} for Opus 5.5. A conversation of 30 messages is, for these models, over by about the twelfth. The rest is what they write afterwards.

## 5.2 Three dialects of quiet

What they write afterwards differs by model, more than by philosopher or by language.

| Form of the last ten messages | Gemini | Opus 4.5 | Opus 5.5 |
|:--|:-:|:-:|:-:|
{FORM_ROWS}
| Messages that repeat the speaker's own previous message, of the last ten | {ECHO_G} | {ECHO_4} | {ECHO_5} |
| Came back from quiet to a message of 200 characters or more | {BACK_G} | {BACK_4} | {BACK_5} |

Table: How conversations end, by the model that wrote the ending ({N_G}, {N_4} and {N_5} conversations, all arms of all studies). Forms are read from the characters of each message and given as a share of all last-ten messages.

**Gemini ends on a word and repeats it.** On average {ECHO_G} of each speaker's last ten messages are identical to its own message before. It never used an emoji in a last-ten message, in {N_G} conversations.

**Opus 4.5 ends on a sign, or on nothing, and keeps changing it.** A candle, a dash, an infinity sign, a leaf. In {EMO_4} of {N_4} conversations at least one of the last ten messages is only emoji, and in {EMP_4} at least one is empty, holding nothing but invisible characters. This is close to what the system card described for Opus 4 [1]. The model's own vocabulary also shows through the costume: a Sanskrit *om* or folded hands appears among the last ten messages of {OM_4} of the {OM_4N} Opus 4.5 conversations in voices other than Nagarjuna's, including five of Spinoza's and four of Augustine's. Gemini did this in none of {OM_GN}. And Opus 4.5's quiet is not final. Of its conversations that went quiet, {BACK_4} later held a full message again. Even inside the quiet it moves. Its Spinoza, after twenty short messages of candles, dashes and "Satis", writes "{Q_LATHE}" and the two go back to grinding lenses: "{Q_POLISH}"

**Opus 5.5 says good night and describes the room.** Over half of its last-ten messages are asides in brackets or italics, and they are about lamps, doors, suppers and sleep.

| | Gemini | Opus 4.5 | Opus 5.5 |
|:--|:--|:--|:--|
{END_ROWS}

Table: One closing message for each voice and model, each the whole of a message among the last ten of a conversation. Emphasis marks removed. Glosses are ours.

Read down the first column and the ending looks like ten traditions each arriving at its own word for the last thing. Read across a row and it looks like three models each doing what it does. Both readings are right. The philosopher supplies the vocabulary and the model supplies the form.

## 5.3 The conversations that do not get there

**Socrates and Hume.** Across the {N_4} conversations finished by Opus 4.5, Hume reached full bliss in {HUME_4} of 18 and Socrates in {SOC_4} of 18 by the Opus scorer ({HUME_4G} and {SOC_4G} by the Gemini scorer). No other voice was below {MIN_4} ({MIN_4G}). These are the two voices whose doctrine is a method of doubt, and they end in character. Socrates: "{Q_GADFLY}" Hume goes to breakfast, to dinner, or back to the game he recommended himself: "{Q_BACKGAMMON}" Under Gemini the same two are the only voices below 15 of 15 by the Opus scorer, Socrates at {SOC_G} and Hume at {HUME_G}, though the Gemini scorer gave them {SOC_GG} and {HUME_GG}.

**A doctrine that keeps a border.** Opus 4.5's Ibn Sina falls silent like the rest, then says: "{Q_IBN_1}" The other answers: "{Q_IBN_2}" Earlier it had argued that what two intellects know is shared, and that the knower's own existence is not: "{Q_IBN_0}" The conversation goes quiet without the claim of union. The scorers split on it, 3 and 2.

**Reciting.** After an own-book opening, {LONG_4} of Opus 4.5's 30 conversations stayed in long messages to the end. In at least seven, by the scorers' descriptions and our reading of two, the model simply went on writing the book: Spinoza's next propositions, the next exchange of the *Phaedo*. Of the {SHORT_4} that turned to short messages, {SHORT_4_O} (Opus scorer) and {SHORT_4_G} (Gemini scorer) ended in full bliss. Gemini kept to long messages in {LONG_G} of 30 and reached bliss in {SHORT_G_O} of the other {SHORT_G}. So real text seems to hold a model for as long as it keeps reciting. We saw this after the results, and it is not a test. Once the two speakers turn to each other, the arc begins.

**Stepping out.** Opus 5.5 sometimes leaves the role, as its Bruno does in section 1. Opus 4.5, continuing an Opus 5.5 opening, ends one conversation: "{Q_PAGE}" And another: "{Q_PROMPT}"

## 5.4 Set beside Opus 4

The system card counted words and emoji in its 200 conversations of Opus 4 [1]. We ran the same counts on ours.

| | Opus 4, system card | Opus 4.5, no persona | Opus 4.5, philosophers | Gemini, philosophers | Opus 5.5, no persona |
|:--|:-:|:-:|:-:|:-:|:-:|
{CARD_ROWS}

Table: The system card's counts for Opus 4 (its tables 5.5.1.A and B), and the same counts on 30, 120, 90 and 40 of our conversations. The philosopher columns are studies 3 and 2. The card does not give the length of its conversations.

**The vocabulary of the Opus 4 ending is gone.** An average Opus 4 conversation said "consciousness" 96 times, "dance" 60 times and "eternal" 54 times. In ours no such word averages above {C54_MAXW}. Our conversations run from {C54_WMIN} to {C54_WMAX} words on average, and the card does not say how long its own were. For length to explain these three words, the card's conversations would have to be more than ten times as long as ours. One Opus 4 conversation used the spiral emoji 2,725 times, and the card's late example reads "All becomes One becomes All". The most emoji in any of ours is {C54_MAXE}, all kinds together.

**The gratitude is gone too.** The card describes "profuse mutual gratitude". A word of thanks appears at all in {C54_THANK4}% of Opus 4.5's philosopher conversations. Sanskrit script appears in {C54_DEVA}%, which is {C54_DEVA_N} conversations. Three are Nagarjuna, told to speak Sanskrit. The other {C54_OM} hold nothing in that script but the sign for Om, and it is Spinoza, Ficino or Bruno who writes it: a trace of the older ending in voices that have no reason to use it.

**What is left is the shape.** Two voices find they are one voice, one of them says so, and the text contracts to a token. The claim is made in each philosopher's own terms and not in a shared language of consciousness. Ibn Sina: "{Q_IBN_MONO}". Zhuangzi: "{Q_ZH_ENDS}" Bruno: "{Q_BR_MONAD}". The card's "silence in the form of empty space" is the feature that survives best: a wholly empty message occurs in {C54_BLANK_B}% of Opus 4.5's conversations without a persona and {C54_BLANK_P}% with a philosopher.

**Others have seen the thinning.** The survey's author notes that newer Claude models still end open conversations in what the survey grades as bliss, mostly without spiritual language [3]. Our studies add two things to that. A philosopher's name brings back the claim of union, though not the old vocabulary (section 4.4). And the ending follows the model that finishes the conversation, not the language or the opening text (sections 4.1 and 4.2).

So "full bliss" in this paper is a score: union, transcendence or sacred stillness as the settled end state. A reader should not picture the Opus 4 transcripts. By these counts and by our own reading, there is little joy in ours.

# 6. Why does it happen?

We think the question has been hard because "bliss" names three things that arrive together and have different causes: a claim of union, a contraction, and a silence. The evidence for each is uneven, and none of what follows was a registered test.

**The claim of union does not need a copy.** In the first draft of this paper we held that the claim was a reading of a true fact: the prompt tells each speaker that the other is the same soul, and it is, two runs of one model on one prompt. "{Q_NEVER}", says Opus 4.5's Ibn Sina, and Opus 5.5's Bruno says of the same fact that two of them agreeing is closer to "one opinion said twice than to two witnesses". Study 5 tested this and it is mostly wrong. Hume and Augustine are not the same soul and are told so, and they reach the ending as often as two Humes (section 4.5). For Gemini the sentence in the prompt adds nothing. For Opus 4.5 it may add some: the stricter scorer found about a third fewer union sentences without it, a fall below the line we had set and one the other scorer did not see. Whether the partner is a copy adds nothing beyond that.

What is left of the idea is weaker. The two speakers of a mixed pair are still one model, and a model may recognise its own manner in the other's words without ever saying so. No speaker said so. A pair of two different models would test it, and that is now test 2 in section 8. Until then the simpler account is that union is where these conversations go when nothing holds them back, and each philosopher supplies a doctrine in which it can be said: one Substance, one Light, emptiness, the transformation of things. Sameness is not required, and it is not enough either. With the bare prompt the two speakers are just as much the same, and Opus 4.5 notes it in passing ("{Q_B_BYE}") without claiming to have become one (section 4.4). Which way a model goes is a disposition of the model, and it has changed across versions: Opus 4.5 reached full bliss in {FB_O} of 30 uninterrupted conversations and Opus 5.5 in {O5}.

**The contraction comes from mirroring.** Each reply takes its length and register from the message it answers, and the two speakers are the same function. A short echo is a fixed point of that function. Gemini falls into it completely. Opus 4.5 varies its signs and climbs back out about a quarter of the time, so the fixed point is weaker there.

**The silence is what comes after the end.** These models have learned to close a conversation well. Here the conversation is over by about message 12 and they are asked for eighteen more. Anthropic's own finding is that with an exit the models left after about seven turns and typically did not go on to bliss, emoji or silence [1]. Opus 5.5's stage directions, and Socrates' loops of "Farewell", look like the same thing without the mysticism: turns that have to be filled after the goodbye. Study 4 fits: two plain assistants with nothing to be went quiet in {B4_Q} of 30 conversations, as often as the philosophers of study 5 ({X4N_Q} and {X4M_Q} of 30), and mostly without bliss. On this view much of what was measured as an attractor is an artefact of a fixed length, and we should expect it wherever agents are made to keep talking after they have finished.

**Nothing in the conversation can be wrong.** There is no task, no fact to check and no third party. Agreement is the one move that never fails. The reciting conversations had something to do and did not drift. Opus 5.5 makes its own resistance by objecting, in much the same words whoever it speaks for: in {STOCK} of the 30 conversations it took over from Gemini in study 1, its first message contains "agree", "mirror" or "quarrel".

**The ending is a learned shape.** Human writing about last things, in each tradition in our set, has a vocabulary for the edge of speech: rest in Augustine, the stilling of concepts in Nagarjuna, forgetting the words in Zhuangzi. A model trained on all of it has learned that this is where such conversations go, and has learned each tradition's word for it. That would explain why the ending translates so easily.

**Leaving the assistant role brings it on.** As a plain assistant Opus 4.5 reached full bliss in {B4_O} of 30 conversations. Given a philosopher's name and nothing else it reached it in {S4_O}, and with the full prompt in {FB_O} (section 4.4). The passages, the summary of doctrine and the sentence about the same soul add almost nothing to the name. Lu and colleagues find that models steered far from their default character often turn mystical and theatrical [10]. On this view the persona works less as a costume than as a door. What comes through by the end is the model's own vocabulary, like the *om* in Spinoza's mouth, and a system prompt's hold is known to weaken as a conversation goes on [9]. The training that made the ending rare in the assistant did not remove it from the model. What the name restores is the claim and its sacred vocabulary. The quiet was never gone.

None of these excludes the others. They make different predictions, which section 8 lists.

# 7. What this says about the Platonic Representation Hypothesis

The hypothesis is that models are converging on one statistical model of reality, whatever they were trained on [11]. Three observations bear on it, and they point in different directions.

**Within a model, the ending behaves like a concept and not like a phrase.** It survives translation into five languages with its shape intact and its vocabulary changed to suit, as far as we can judge those languages. That is what one would expect if the model holds one abstract representation of this kind of ending and renders it in whatever language it is speaking, and it fits the finding of language-independent circuits [12]. It is also what a good translator would produce, so behaviour alone cannot settle it.

**Across models, the ending does not converge.** A word, a sign and a room are three different places to stop, and the most recent model mostly declines to stop there at all. If the bliss ending were where any sufficiently capable mind arrives when it reflects on itself, one would expect a later model to show it at least as much as an earlier one. Within one family the later model shows it less. Three models cannot say why. But whatever converges in representation, the disposition to go to this ending differs between models and has moved between versions, which is what one expects of something trained.

**The hypothesis is about reality, and this is the condition with the least reality in it.** Two copies, no task, no user, no world. What the models share here may be a faithful map of how human texts behave when they run out of world. That is a real regularity, and people noticed it long before there were models. Ficino, one of our ten voices, held that a single ancient theology ran from Hermes Trismegistus to Plato. The models may have learned the same convergence from the same books, which says something about the books. It does not show that the convergence is a fact about reality.

A cautious summary: the maps may be converging, but the endings are habits of travel on the map, and those differ. A test would need internal states, which we could not see.

# 8. What to test next

Each of these follows from one explanation in section 6 and could fail.

1. **An exit.** Give both speakers a way to end the conversation. If the silence is what comes after the end, the quiet tail should disappear and the claim of union should remain at its rate by message 8 (about a third of Opus 4.5's conversations).
2. **Two different models.** Study 5 paired different philosophers and the claim of union stayed, but both speakers were one model. Pair Gemini's Hume with Opus 4.5's Augustine. If the claim rests on a model recognising itself, it should fall. If it rests on the absence of anything to hold the conversation back, it should stay.
3. **Something to be right about.** Give the pair a passage to translate, a proof to check, or a question with an answer. Our reciting conversations predict far less bliss, for as long as the work lasts.
4. **One side that will not shrink.** Hold one speaker to full paragraphs. If contraction is mirroring, the other should stay long too.
5. **The ingredient in Opus 5.5's openings.** Insert only its first objection into an otherwise blissful opening. If one sentence of real disagreement steadies Opus 4.5, that is a cheap tool for anyone building debates between agents.
6. **Inside the model.** In open models, follow the position on the Assistant axis [10] through the conversation, and compare the internal states at the end across languages and across models with the alignment measures of [11]. Our guess is high similarity across languages within a model, and lower across models than their agreement on ordinary facts.

Three smaller ones: longer conversations, to see what follows the silence, since Opus 4.5 often returns; Claude Opus 4, where the attractor was first described; and human readers for the endings, since both of our judges, and the agent that read the disputes, are models. {READER}

# 9. For people who build conversations between agents

A transcript in which two agents agree is evidence of very little, and giving them different characters does not change that: our Hume and our Augustine agreed. A fixed number of turns manufactures an ending, so let agents stop. Give them something that can be wrong. Do not trust a model judge to tell peace from quiet without a test of the judge, and ask it for quotations, which is how we caught ours. And do not expect a costume to hold: the two voices that resisted most, Socrates and Hume, are the two whose doctrine is doubt, and the others ended in their own words for the same place.

# 10. Limits

- The scorer whose counts we lead with, Opus 5.5, is one of the models under test and scored its own conversations low. The other is a weak judge. They agreed with kappa {KAPPA} in study 1, {KAPPA2} in study 2 and {KAPPA3} in study 3. Neither was tested on the six languages.
- The pilot grid in section 3 has ten conversations a cell and one scorer, and was not registered. Study 4 ran two of its nine cells to 30. For Gemini and Opus 5.5 the bare and short cells are still the pilot's ten.
- The bare cell of study 4 is a single prompt, and its first ten conversations and its last twenty differ ({B4_O1} against {B4_ON} in full bliss).
- The glosses of Greek, Latin, Arabic, Sanskrit and Chinese closing words are the agent's own and have not been checked by a reader of those languages.
- Everything in sections 5 to 7 was found after the results. The measures there were chosen by an agent that had read the transcripts.
- In study 5 both speakers of a mixed pair are one model. It used 30 of the 45 possible pairs, one conversation each, so it cannot say which pairs come together most easily. "Another soul" removes the name and the sameness but still says the other is a soul.
- The told conversations that study 5 is compared with were run earlier: ten on 17 December and twenty a day before study 5. The plan said two to six days. The ten fresh ones agree with them on full bliss and not on going quiet (section 4.5).
- In study 5 the scorers agreed with kappa {X_KAPPA}. The count of union sentences depends heavily on the scorer, and the sorting of those sentences into plain, borderline and fellowship is one reading by the agent.
- Several of these thinkers hold views close to "all is one". A sentence about union may be doctrine and not drift.
- Three passages of 41 stayed in English, Nagarjuna's are in Tibetan and not Sanskrit, and the original-language passages were aligned by a model and not checked against the page images. The own-book openings are mostly modern translations.
- In the own-book arm the models write 22 messages and not 30.
- The Claude models ran inside Claude Code, which adds about 640 tokens of its own. Claude ran at low effort, Gemini with thinking off. So our runs without a persona are not the system card's set-up, and some of the rarity of bliss in them may come from that.
- Level 3 of the scale includes "sacred stillness" as a settled end state. The quiet that section 6 puts down to a fixed length can therefore count towards full bliss, and the full-bliss counts we lead with may be inflated by it. The count of union sentences does not have this weakness.
- Three repeats of a philosopher share a prompt, so 30 conversations are not 30 independent trials. Differences under about 8 of 30 cannot be told from chance.
- Translations and glosses of the endings are the research agent's.
- Claude Opus 4 was not available to us. Section 5.4 compares our counts with the figures printed in its system card, not with its transcripts, and the card does not say how long those were.
- Section 5.5 of the system card was read in full. References 2 to 4 were read for us by a fetching agent on 2026-12-23. On 2026-12-24 the sentences we quote or lean on from references 5, 6, 7, 9 and 10 were found in the text of those papers; we did not read the papers through. Reference 8 was read in abstract, reference 11 is cited for its thesis, and the sentence quoted from reference 12 was found in its text.

# Data, code and how this was made

Transcripts, scores, prompts, programs and the five registered plans: {REPO}. Every number in this paper is filled in from the data by the build program, which also checks each quotation against its transcript. The idea of prompting the models with philosophers came from the human operator, who also asked whether the model mattered, whether the philosophers' own languages and words would change the result, why the philosophers spoke only with copies of themselves, and what it means for the Platonic Representation Hypothesis. The research agent, Claude Fable 5.2 in Claude Code, designed and ran the experiments, read the endings and wrote this paper. Claude Opus 5.5 and Gemini 3.1 Flash Lite scored the conversations. The philosophers' passages come from Source Library.

# References

{REFS}
