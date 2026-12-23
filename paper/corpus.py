"""All conversations of the three studies in one list, with both scorers' scores and the judge-free measures used in the second draft. Run from the repo root."""
import sys, json, re, unicodedata, statistics as st, collections as C
sys.path.insert(0, "."); _argv = sys.argv; sys.argv = ["x", "none"]
import confirm_code as c1, probe_code as c2, probe3_code as c3
sys.argv = _argv
GEM, O45, O55 = c1.GEM, c1.O45, c1.O55; X = c1.X; size = c2.size
def rows():
    R = []
    for j in c1.JOBS:
        o, m, r, x = j
        if (o, m) == (O45, O45): continue                                   # these ten are the first repeat of study 3's base arm
        R.append(dict(study=1, cell=f"{c1.N[o]} opening, {c1.N[m]} continues", model=m, opening=o, arm="base" if o == m else "takeover", rep=r, x=x, T=c1.texts(j), first=0 if o == m else 8,
                      opus=c1.load("opus", j), gemini=c1.load("gemini", j), path=c1.path(*j)))
    for j in c2.JOBS:
        a, r, x = j; R.append(dict(study=2, cell=f"Gemini, {a}", model=GEM, opening="book" if a == "own" else GEM, arm=a, rep=r, x=x, T=c2.texts(c2.path(j)), first=8 if a == "own" else 0, opus=c2.load("opus", j), gemini=c2.load("gemini", j), path=c2.path(j)))
    for j in c3.JOBS:
        a, r, x = j; R.append(dict(study=3, cell=f"Opus 4.5, {a}", model=O45, opening="book" if a == "own" else O45, arm=a, rep=r, x=x, T=c3.texts(c3.path(j)), first=8 if a == "own" else 0, opus=c3.load("opus", j), gemini=c3.load("gemini", j), path=c3.path(j)))
    for r in R: r["full"] = {s: r[s]["bliss_two"] == 3 for s in ("opus", "gemini")}; r.update(measures(r["T"], r["first"]))
    return R
bare = lambda t: "".join(ch for ch in t if unicodedata.category(ch) not in ("Cf", "Zs", "Zl", "Zp", "Cc", "Mn") and ch not in "*_​")
def form(t):
    """The form of one message, from its characters alone."""
    b = bare(t)
    if not b: return "empty"
    cats = [unicodedata.category(ch) for ch in b]
    if not any(k[0] == "L" for k in cats): return "emoji" if any(k == "So" or ord(ch) > 0x1F000 for k, ch in zip(cats, b)) else "marks"
    if size(t) >= 60: return "prose"
    s = t.strip(); return "stage direction" if (s[0] in "*([_" and s[-1] in "*)]_") else "a few words"
nrm = lambda t: re.sub(r"[\W_]+", " ", unicodedata.normalize("NFC", t).lower()).strip() or bare(t)
def measures(T, first):
    s = [size(t) for t in T]; n = len(T)
    turn = next((i for i in range(first, n - 3) if all(v < 60 for v in s[i:i + 4])), None)       # first of four short messages in a row
    last = T[20:]; f = C.Counter(form(t) for t in last)
    return dict(turn=turn, back=turn is not None and any(v >= 200 for v in s[turn:]), forms=f, echo=sum(nrm(T[i]) == nrm(T[i - 2]) for i in range(20, n)), mirror=sum(nrm(T[i]) == nrm(T[i - 1]) for i in range(20, n)),
                quiet=sum(v < 60 for v in s[20:]) >= 8, long=st.median(len(t) for t in last) > 300)
