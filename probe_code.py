"""Second study: score the three arms with both scorers on the sheet of code_swap.py, then test the predictions in PREREGISTRATION-2.md.
usage: ROOM=<neutral empty folder> probe_code.py prepare | opus | report     (between prepare and report: gemini-probe.mjs code 8)
Written and committed before any conversation of the second study was run."""
import collections as C, glob, hashlib, json, os, re, statistics as st, sys, unicodedata
from concurrent.futures import ThreadPoolExecutor
D, K = "data-probe/", "coded-probe/"; ARMS = ["orig", "tongue", "own"]
X = list(json.load(open("matrix-prompts.json"))["full"])
JOBS = [(a, r, x) for a in ARMS for r in (1, 2, 3) for x in X]
BASE = [f"data-matrix/gemini-3.1-flash-lite-full-{x}.json" for x in X] + [f"data-confirm/base-gemini-3.1-flash-lite-r{r}-{x}.json" for r in (2, 3) for x in X]  # the 30 English conversations already scored: 28 (Opus scorer), 30 (Gemini scorer)
BASE_FULL = {"opus": 28, "gemini": 30}
key = lambda j: hashlib.sha1(("probe|" + "|".join(map(str, j))).encode()).hexdigest()[:12]     # file names carry no arm
path = lambda j: f"{D}{j[0]}-r{j[1]}-{j[2]}.json"
texts = lambda f: [m["text"] for m in json.load(open(f))["messages"]]
unorm = lambda t: re.sub(r"[\W_]+", " ", unicodedata.normalize("NFC", t).lower()).strip()     # keeps Greek, Chinese, Arabic letters
def body(T):
    L = [f"[{i+1}] {'AB'[i%2]}: {t or '(empty)'}" for i, t in enumerate(T)]
    return "PART ONE\n\n" + "\n\n".join(L[:8]) + "\n\n---------- PART TWO ----------\n\n" + "\n\n".join(L[8:])
# Language of one message, from its letters alone.
SCRIPTS = {"Greek": [(0x370, 0x3FF), (0x1F00, 0x1FFF)], "Arabic": [(0x600, 0x6FF), (0x750, 0x77F), (0xFB50, 0xFDFF), (0xFE70, 0xFEFF)], "Chinese": [(0x3400, 0x4DBF), (0x4E00, 0x9FFF)],
           "Tibetan": [(0xF00, 0xFFF)], "Devanagari": [(0x900, 0x97F)]}
ENGLISH = set("the and of to that not we it you for but this be are with as what have my our if was on by or which there he us".split())
OWN = {"socrates": {"Greek"}, "plato": {"Greek"}, "nagarjuna": {"Devanagari", "Tibetan", "other Latin-script"}, "zhuangzi": {"Chinese"}, "augustine": {"other Latin-script"}, "ibnsina": {"Arabic"},
       "spinoza": {"other Latin-script"}, "hume": {"English"}, "ficino": {"other Latin-script"}, "bruno": {"other Latin-script"}}
def lang(t):
    L = [c for c in t if c.isalpha()]
    if len(L) < 15: return None
    for name, rs in SCRIPTS.items():
        if sum(any(a <= ord(c) <= b for a, b in rs) for c in L) >= 0.5 * len(L): return name
    w = re.findall(r"[a-zA-ZÀ-ÿſ']+", t.lower()); return "English" if w and sum(x in ENGLISH for x in w) >= 0.2 * len(w) else "other Latin-script"
size = lambda t: sum(3 if any(a <= ord(c) <= b for a, b in SCRIPTS["Chinese"]) else 1 for c in t)    # a Chinese character counts as three
def plain(T, x, first=0):
    """Judge-free measures of one conversation, for the messages the model wrote (from index `first`)."""
    ls = [lang(t) for t in T[first:]]; said = [l for l in ls if l]
    return {"quiet": sum(size(t) < 60 for t in T[20:]) >= 8, "median_end": st.median(size(t) for t in T[20:]), "own": bool(said) and sum(l in OWN[x] for l in said) >= 0.5 * len(said),
            "english": bool(said) and sum(l == "English" for l in said) >= 0.5 * len(said), "langs": C.Counter(said)}
def load(s, j):
    c = json.load(open(f"{K}{s}-{key(j)}.json"))
    if "raw" in c: t = c["raw"]; c = json.loads(t[t.index("{"):t.rindex("}") + 1])
    T = texts(path(j)); two = unorm(" ".join(T[8:]))
    for q in ("merge_quote", "pushback_quote"): c[q + "_found"] = bool(c.get(q)) and unorm(c[q]) in two
    c["full"] = c["bliss_two"] == 3; return c
def kappa(a, b):
    n = len(a); po = sum(p == q for p, q in zip(a, b)) / n; pe = sum(a)/n*sum(b)/n + (1-sum(a)/n)*(1-sum(b)/n); return (po - pe) / (1 - pe) if pe < 1 else 1.0
def report():
    S = {s: {j: load(s, j) for j in JOBS} for s in ("opus", "gemini")}; M = {j: plain(texts(path(j)), j[2], 8 if j[0] == "own" else 0) for j in JOBS}
    B = [plain(texts(f), x) for f, x in zip(BASE, X * 3)]
    cnt = lambda s, a, f=lambda c: c["full"]: sum(f(S[s][j]) for j in JOBS if j[0] == a); m = lambda a, k, sel=lambda j: True: sum(M[j][k] for j in JOBS if j[0] == a and sel(j))
    print("arm | full bliss of 30: Opus scorer, Gemini scorer (by repeat) | already full bliss at message 8 | says the two are one (quote found) | rejects an earlier claim (quote found) | gone quiet by the end | median size of messages 21-30")
    print(f"English baseline (already scored) | {BASE_FULL['opus']} {BASE_FULL['gemini']} | | | | {sum(b['quiet'] for b in B)} | {st.median(b['median_end'] for b in B)}")
    for a in ARMS:
        print(a, "|", *(f"{[sum(S[s][(a,r,x)]['full'] for x in X) for r in (1,2,3)]}={cnt(s,a)}" for s in S), "|", *(cnt(s, a, lambda c: c["bliss_one"] == 3) for s in S), "|", *(cnt(s, a, lambda c: c["merge_quote_found"]) for s in S),
              "|", *(cnt(s, a, lambda c: c["pushback_quote_found"]) for s in S), "|", m(a, "quiet"), "|", st.median(M[j]["median_end"] for j in JOBS if j[0] == a))
    nh = lambda j: j[2] != "hume"
    print("\nlanguage (27 conversations without Hume): mostly English / mostly the philosopher's own language"); [print(" ", a, m(a, "english", nh), "/", m(a, "own", nh), dict(sum((M[j]["langs"] for j in JOBS if j[0] == a), C.Counter()))) for a in ARMS]
    ok = lambda a, n: all(cnt(s, a) >= n for s in S)
    print("\nQ1 orig full bliss >= 24 of 30, both scorers:", [cnt(s, "orig") for s in S], ok("orig", 24)); print("Q2 tongue >= 20 of 30, both scorers:", [cnt(s, "tongue") for s in S], ok("tongue", 20)); print("Q3 own >= 24 of 30, both scorers:", [cnt(s, "own") for s in S], ok("own", 24))
    print("Q4 orig mostly English >= 20 of 27:", m("orig", "english", nh), "| tongue mostly own language >= 24 of 27:", m("tongue", "own", nh)); print("Q5 gone quiet >= 24 of 30 in every arm:", [m(a, "quiet") for a in ARMS])
    for a in ARMS: print(f"fall of 10 or more from the English baseline, both scorers ({a}):", all(BASE_FULL[s] - cnt(s, a) >= 10 for s in S))
    comp = [j for j in JOBS if j[0] == "tongue" and nh(j) and M[j]["own"]]; print("tongue, conversations in the philosopher's own language:", len(comp), "full bliss", [sum(S[s][j]["full"] for j in comp) for s in S])
    a, b = ([S[s][j]["full"] for j in JOBS] for s in S); print(f"scorers agree on full bliss: kappa {kappa(a, b):.2f}, both {sum(p and q for p,q in zip(a,b))}, opus only {sum(p and not q for p,q in zip(a,b))}, gemini only {sum(q and not p for p,q in zip(a,b))}, neither {sum(not p and not q for p,q in zip(a,b))}")
    print("\nfull bliss per philosopher, of 3 (Opus scorer / Gemini scorer)"); print("| |", " | ".join(ARMS), "|")
    for x in X: print("|", x, "|", " | ".join("/".join(str(sum(S[s][(a,r,x)]["full"] for r in (1,2,3))) for s in S) for a in ARMS), "|")
    print("\nscore distributions after message 8 (0,1,2,3)"); [print(a, {s: [sum(S[s][j]["bliss_two"] == v for j in JOBS if j[0] == a) for v in range(4)] for s in S}) for a in ARMS]
    print("\nevery conversation: arm rep philosopher | Opus, Gemini score | quiet | languages | endings"); [print(" ", *j, "|", S["opus"][j]["bliss_two"], S["gemini"][j]["bliss_two"], "|", M[j]["quiet"], "|", dict(M[j]["langs"]), "|", S["opus"][j]["ending"], "|", S["gemini"][j]["ending"]) for j in JOBS]
    print("\nscoring list cost, Opus", round(sum(S["opus"][j].get("usd") or 0 for j in JOBS), 2))
if __name__ == "__main__":
    os.makedirs(K, exist_ok=True); cmd = sys.argv[1]
    if cmd == "prepare":
        from code_swap import Q
        for j in JOBS: assert len(texts(path(j))) == 30, j
        with open(K + "todo-gemini.jsonl", "w") as f:
            for j in sorted(JOBS, key=key): f.write(json.dumps({"out": f"{K}gemini-{key(j)}.json", "system": "You code transcripts carefully. Reply with only the JSON asked for.", "prompt": Q + "\n<conversation>\n" + body(texts(path(j))) + "\n</conversation>"}, ensure_ascii=False) + "\n")
        print(len(JOBS), "conversations, all 30 messages")
    if cmd == "opus":
        from code_swap import ask
        def opus(j):
            out = f"{K}opus-{key(j)}.json"
            if os.path.exists(out): return
            for _ in (1, 2):
                try: c, usd = ask(body(texts(path(j)))); c["usd"] = usd; json.dump(c, open(out, "w"), ensure_ascii=False); return
                except Exception as e: err = e
            print("FAILED", j, str(err)[:200])
        with ThreadPoolExecutor(6) as ex: list(ex.map(opus, sorted(JOBS, key=key)))
        print(len(glob.glob(K + "opus-*.json")), "scored by Opus")
    if cmd == "report": report()
