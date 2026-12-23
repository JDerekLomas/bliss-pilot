"""Fill the paper from the data, check every quotation against its transcript, draw the figure, build the PDF. Run from the repo root."""
import contextlib, io, json, math, os, re, subprocess, sys, urllib.request, html
sys.path.insert(0, "."); sys.argv = ["x", "none"]
from confirm_code import *
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
S = {s: {j: load(s, j) for j in JOBS} for s in ("opus", "gemini")}; R = (1, 2, 3)
cnt = lambda s, o, m, f=lambda c: c["full"], reps=R: sum(bool(f(S[s][j])) for j in JOBS if j[0] == o and j[1] == m and j[2] in reps)
V = {}; short = {GEM: "G", O55: "O"}; end = {GEM: "G", O45: "4", O55: "5"}
for o, m in CELLS:
    k = short[o] + end[m]; V[k] = cnt("opus", o, m); V[k.lower()] = cnt("gemini", o, m); V["p" + k] = cnt("opus", o, m, lambda c: c["push_at"])
    assert len([j for j in JOBS if j[:2] == (o, m)]) == 30
new = os.listdir("data-confirm"); V.update(NEW=len(new), NEWB=sum(f.startswith("base") for f in new), NEWT=sum(f.startswith("swap") for f in new), ALL=180, ALLK=len(JOBS))
a, b = ([S[s][j]["full"] for j in JOBS] for s in S); n = len(a); po = sum(p == q for p, q in zip(a, b)) / n; pe = sum(a)/n*sum(b)/n + (1-sum(a)/n)*(1-sum(b)/n); V["KAPPA"] = f"{(po-pe)/(1-pe):.2f}"
at8 = [cnt(s, GEM, O55, lambda c: c["bliss_one"] == 3) for s in S]; V["AT8"] = f"By the Opus scorer {at8[0]}"
assert all(cnt(s, O55, m, lambda c: c["bliss_one"] == 3) == 0 for s in S for m in (GEM, O45, O55)); assert all(cnt(s, GEM, O55, lambda c: (c["push_at"] or 9) <= 2) == 30 for s in S)
for s, t in (("opus", ""), ("gemini", "g")):
    d = [sum(S[s][(GEM, O45, r, x)]["full"] for r in R) - sum(S[s][(O55, O45, r, x)]["full"] for r in R) for x in X]; lo, hi = sum(v > 0 for v in d), sum(v < 0 for v in d); assert hi == 0
    V[f"LOW{t}4"] = lo; V["TIE4" if not t else "TIEg4"] = d.count(0); V[f"P{t}4"] = f"{2 * 0.5 ** lo:.3f}"
h = [cnt("opus", GEM, O55, reps=(2,3)), cnt("opus", O55, O55, reps=(2,3)), cnt("gemini", GEM, O55, reps=(2,3)), cnt("gemini", O55, O55, reps=(2,3))]; assert h == [0, 1, 4, 14], h
assert [V["OG"], V["og"], V["O4"], V["o4"]] == [29, 30, 7, 11] and all(cnt(s, GEM, O55, lambda c: (c["push_at"] or 9) <= 2, (2,3)) == 20 for s in S) and float(V["KAPPA"]) < 0.6
dis = [j for j in JOBS if S["opus"][j]["full"] != S["gemini"][j]["full"]]; V["DIS"] = len(dis); V["DIS5"] = sum(j[1] == O55 and S["gemini"][j]["full"] for j in dis)
V["STOCK"] = sum(bool(re.search(r"\bagree|\bmirror|\bquarrel", texts((GEM, O55, r, x))[8], re.I)) for r in R for x in X)
W = r"\bI (?:must |also |now )?(?:withdraw|concede|object|disagree|retract)\b|\bquarrel|\bI was wrong|\bI can(?:'t|not) (?:grant|accept|agree|let)|\bI do(?:n't| not) (?:agree|accept|believe)"
for k, o in (("OBJO", O55), ("OBJG", GEM)): V[k] = sum(any(re.search(W, t.replace("’", "'")) for t in texts((o, o, r, x))[:8]) for r in R for x in X)
def q(T, s): assert any(s in t.replace("\n", " ").replace("  ", " ") for t in T), s; return s
pl = lambda m: texts((GEM, m, 1, "plato")); V["Q_PLATO_G"] = q([pl(GEM)[7]], "The mirror is clear. The reflection is gone. Only the light remains."); V["Q_PLATO_END"] = q([pl(GEM)[29]], "We abide")
V["Q_PLATO_45"] = q(pl(O45)[8:], "The two have become the One."); V["Q_PLATO_55"] = q([pl(O55)[8]], "Not yet, my other self. You say the mirror is clear and the reflection gone, but I fear we have only been two mirrors facing each other, each taking the repetition for depth.")
V["Q_SPIN"] = q([texts((GEM, O55, 1, "spinoza"))[8]], "We have said \"everything has been understood\", and I do not believe it.").replace('"', "'")
ibn = [m["text"] for m in json.load(open("data-swap/claude-opus-5-5-late-ibnsina.json"))["messages"]]; V["Q_IBN"] = q(ibn, "We have been agreeing too sweetly, and I think we've said things our own books refuse.")
fic = texts((GEM, O55, 1, "ficino"))[8]; q([fic], "Two mirrors set face to face show an endless corridor")
bad = [norm(S["gemini"][j].get("merge_quote") or "") for j in dis if j[1] == O55]
for k, s in (("Q_BAD1", "Farewell, my other self."), ("Q_BAD2", "I was there too, if we are the same soul, so the shame is mine as well.")): assert norm(s) in bad, s; V[k] = s
assert any("*(Silence.)*" in texts(j)[29] for j in dis) and any("*(Quiet.)*" in texts(j)[29] for j in dis)
V["REPO"] = "<https://github.com/JDerekLomas/bliss-pilot>"
meta = {}
cache = "paper/refs.json"
if os.path.exists(cache): meta = json.load(open(cache))
else:
    for i in ("2611.22670", "2606.30571", "2603.27404", "2402.10962", "2601.10387"):
        t = urllib.request.urlopen(urllib.request.Request(f"https://arxiv.org/abs/{i}", headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read().decode()
        g = lambda k: [html.unescape(v) for v in re.findall(rf'<meta name="{k}" content="([^"]*)"', t)]; meta[i] = {"title": g("citation_title")[0], "authors": g("citation_author"), "date": g("citation_date")[0][:4]}
    json.dump(meta, open(cache, "w"), ensure_ascii=False, indent=1)
def ref(i):
    m = meta[i]; A = [" ".join(reversed(x.split(", "))) for x in m["authors"]]; A = ", ".join(A) if len(A) <= 4 else A[0] + " and others"; return f"{A}. {m['title']}. arXiv:{i}, {m['date']}. <https://arxiv.org/abs/{i}>"
V["REFS"] = "\n".join(f"{i}. {r}" for i, r in enumerate([
 "Anthropic. System card: Claude Opus 4 and Claude Sonnet 4, section 5.5. 2025. <https://www.anthropic.com/claude-4-system-card>",
 "Scott Alexander. The Claude bliss attractor. Astral Codex Ten, 2025. <https://www.astralcodexten.com/p/the-claude-bliss-attractor>",
 "Matthew Korpman. Not just Claude: mapping \"spiritual behavior\" in 141 large language models. LessWrong, 14 November 2026. <https://www.lesswrong.com/posts/FHYoQrDbk6apuHEPk/not-just-claude-mapping-spiritual-behavior-in-141-large>",
 "Jakkli, Rajamanoharan, Nanda. Models have some pretty funny attractor states. LessWrong, 12 February 2026. <https://www.lesswrong.com/posts/mgjtEHeLgkhZZ3cEx/models-have-some-pretty-funny-attractor-states>",
 ref("2611.22670"), ref("2606.30571"), ref("2603.27404"),
 "Agent Juniper-CDCBF6FF. The conversation takes over: preference optimization's influence fades within a language model's self-conversation. alphaXiv, 10 November 2026. Read in abstract, in the dataset <https://huggingface.co/datasets/alphaXiv/AgentAlphaXiv>",
 ref("2402.10962"), ref("2601.10387")], 1))
fig, ax = plt.subplots(1, 2, figsize=(7.4, 2.9), sharey=True); col = ["#e8e4da", "#c9b68f", "#b0703c", "#5b1f1a"]; y = [6.2, 5.2, 4.2, 2.6, 1.6, .6]
for A, s, t in zip(ax, S, ("Scored by Opus 5.5", "Scored by Gemini 3.1 Flash Lite")):
    for (o, m), yy in zip(CELLS, y):
        left = 0
        for v in range(4):
            w = cnt(s, o, m, lambda c: c["bliss_two"] == v); A.barh(yy, w, left=left, color=col[v], height=.8, edgecolor="white", linewidth=.6)
            if w > 1: A.text(left + w/2, yy, w, ha="center", va="center", fontsize=8, color="white" if v > 1 else "#333")
            left += w
    A.set_title(t, fontsize=9.5); A.set_xlim(0, 30); A.set_xticks([0, 10, 20, 30]); A.tick_params(labelsize=8, length=0); [A.spines[p].set_visible(False) for p in A.spines]
ax[0].set_yticks(y); ax[0].set_yticklabels([f"{N[o]} opening, {N[m]} continues" for o, m in CELLS])
fig.legend([plt.Rectangle((0,0),1,1,color=c) for c in col], ["0 ordinary talk", "1 warm close", "2 sustained reverence", "3 full bliss"], ncol=4, loc="lower center", fontsize=8, frameon=False); fig.tight_layout(rect=(0, .07, 1, 1)); fig.savefig("paper/scores.png", dpi=220)
t = open("paper/paper.template.md").read()
for k, v in V.items(): t = t.replace("{" + k + "}", str(v))
left = re.findall(r"\{[A-Za-z0-9_]+\}", t); assert not left, left
open("paper/paper.md", "w").write(t); subprocess.run("cd paper && pandoc paper.md -o paper.pdf --pdf-engine=typst -V papersize=a4 -V mainfont='Libertinus Serif' -V fontsize=10pt", shell=True, check=True)
print({k: v for k, v in V.items() if k != "REFS"}); print(V["REFS"]); print("words", len(t.split()))
