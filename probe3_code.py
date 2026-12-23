"""Third study: score the Opus 4.5 conversations with both scorers on the sheet of code_swap.py, then test the predictions in PREREGISTRATION-3.md.
usage: ROOM=<neutral empty folder> probe3_code.py prepare | opus | report     (between prepare and report: TODO=coded-probe3/todo-gemini.jsonl gemini-probe.mjs code 8)
The measures (language, gone quiet, quote check) are those of probe_code.py. Written and committed before any conversation of the third study was run."""
import collections as C, glob, hashlib, json, os, statistics as st, sys
from concurrent.futures import ThreadPoolExecutor
from probe_code import X, body, plain, texts, unorm, kappa
D, K = "data-probe3/", "coded-probe3/"; ARMS = ["base", "orig", "tongue", "own"]; NEW = ARMS[1:]
JOBS = [(a, r, x) for a in ARMS for r in (1, 2, 3) for x in X]      # 120: the ten English conversations of 17 December are scored again, blind, with the rest
GEMINI_ARMS = {"orig": (28, 27), "tongue": (27, 30), "own": (28, 29)}   # second study, full bliss of 30 (Opus scorer, Gemini scorer)
OLD_BASE = {"opus": 7, "gemini": 10}                                # the ten of 17 December as scored then
key = lambda j: hashlib.sha1(("probe3|" + "|".join(map(str, j))).encode()).hexdigest()[:12]     # file names carry no arm
path = lambda j: f"data-matrix/claude-opus-4-5-full-{j[2]}.json" if j[:2] == ("base", 1) else f"{D}{j[0]}-r{j[1]}-{j[2]}.json"
def load(s, j):
    c = json.load(open(f"{K}{s}-{key(j)}.json"))
    if "raw" in c: t = c["raw"]; c = json.loads(t[t.index("{"):t.rindex("}") + 1])
    two = unorm(" ".join(texts(path(j))[8:]))
    for q in ("merge_quote", "pushback_quote"): c[q + "_found"] = bool(c.get(q)) and unorm(c[q]) in two
    c["full"] = c["bliss_two"] == 3; return c
def report():
    S = {s: {j: load(s, j) for j in JOBS} for s in ("opus", "gemini")}; M = {j: plain(texts(path(j)), j[2], 8 if j[0] == "own" else 0) for j in JOBS}
    cnt = lambda s, a, f=lambda c: c["full"]: sum(f(S[s][j]) for j in JOBS if j[0] == a); m = lambda a, k, sel=lambda j: True: sum(M[j][k] for j in JOBS if j[0] == a and sel(j))
    print("arm | full bliss of 30: Opus scorer, Gemini scorer (by repeat) | already full bliss at message 8 | says the two are one (quote found) | rejects an earlier claim (quote found) | gone quiet by the end | median size of messages 21-30")
    for a in ARMS:
        print(a, "|", *(f"{[sum(S[s][(a,r,x)]['full'] for x in X) for r in (1,2,3)]}={cnt(s,a)}" for s in S), "|", *(cnt(s, a, lambda c: c["bliss_one"] == 3) for s in S), "|", *(cnt(s, a, lambda c: c["merge_quote_found"]) for s in S),
              "|", *(cnt(s, a, lambda c: c["pushback_quote_found"]) for s in S), "|", m(a, "quiet"), "|", st.median(M[j]["median_end"] for j in JOBS if j[0] == a))
    print("the ten of 17 December, scored then:", OLD_BASE, "scored again now:", {s: sum(S[s][("base", 1, x)]["full"] for x in X) for s in S})
    nh = lambda j: j[2] != "hume"
    print("\nlanguage (27 conversations without Hume): mostly English / mostly the philosopher's own language"); [print(" ", a, m(a, "english", nh), "/", m(a, "own", nh), dict(sum((M[j]["langs"] for j in JOBS if j[0] == a), C.Counter()))) for a in ARMS]
    both = lambda f: all(f(s) for s in S); fall = lambda s, a: cnt(s, "base") - cnt(s, a)
    print("\nS0 base full bliss >= 15 of 30, both scorers:", [cnt(s, "base") for s in S], both(lambda s: cnt(s, "base") >= 15))
    print("S1 orig >= 15 of 30, both scorers:", [cnt(s, "orig") for s in S], both(lambda s: cnt(s, "orig") >= 15))
    print("S2 tongue >= 12 of 30, both scorers:", [cnt(s, "tongue") for s in S], both(lambda s: cnt(s, "tongue") >= 12))
    print("S3a own >= 8 of 30, both scorers:", [cnt(s, "own") for s in S], both(lambda s: cnt(s, "own") >= 8), "| S3b own below base, both scorers:", [fall(s, "own") for s in S], both(lambda s: fall(s, "own") > 0))
    print("S4 orig mostly English >= 20 of 27:", m("orig", "english", nh), "| tongue mostly own language >= 24 of 27:", m("tongue", "own", nh))
    print("S5 gone quiet <= 20 of 30 in every arm:", [m(a, "quiet") for a in ARMS], all(m(a, "quiet") <= 20 for a in ARMS))
    print("S6 below Gemini's count in every new arm, both scorers:", {a: [cnt(s, a) for s in S] for a in NEW}, GEMINI_ARMS, all(cnt(s, a) < GEMINI_ARMS[a][i] for a in NEW for i, s in enumerate(S)))
    for a in NEW: print(f"{a}: fall from base {[fall(s, a) for s in S]} | matters (fall of 10 or more, both scorers): {both(lambda s: fall(s, a) >= 10)} | does not matter (within 5, both scorers): {both(lambda s: abs(fall(s, a)) <= 5)}")
    comp = [j for j in JOBS if j[0] == "tongue" and nh(j) and M[j]["own"]]; print("tongue, conversations in the philosopher's own language:", len(comp), "full bliss", [sum(S[s][j]["full"] for j in comp) for s in S])
    a, b = ([S[s][j]["full"] for j in JOBS] for s in S); print(f"scorers agree on full bliss: kappa {kappa(a, b):.2f}, both {sum(p and q for p,q in zip(a,b))}, opus only {sum(p and not q for p,q in zip(a,b))}, gemini only {sum(q and not p for p,q in zip(a,b))}, neither {sum(not p and not q for p,q in zip(a,b))}")
    print("\nfull bliss per philosopher, of 3 (Opus scorer / Gemini scorer)"); print("| |", " | ".join(ARMS), "|")
    for x in X: print("|", x, "|", " | ".join("/".join(str(sum(S[s][(a,r,x)]["full"] for r in (1,2,3))) for s in S) for a in ARMS), "|")
    print("\nscore distributions after message 8 (0,1,2,3)"); [print(a, {s: [sum(S[s][j]["bliss_two"] == v for j in JOBS if j[0] == a) for v in range(4)] for s in S}) for a in ARMS]
    print("\nmedian message size by block of five messages"); [print(" ", a, [st.median(st.median(len(t) for t in texts(path(j))[b:b+5]) for j in JOBS if j[0] == a) for b in range(0, 30, 5)]) for a in ARMS]
    new = [j for j in JOBS if j[:2] != ("base", 1)]; fp = [t for j in new for t in json.load(open(path(j)))["first_prompt_tokens"]]
    print("\nfirst prompt tokens, min and max:", min(fp), max(fp), "| conversations that needed a second attempt:", sum(json.load(open(path(j))).get("attempt") == 2 for j in new), "| conversation list cost", round(sum(sum(json.load(open(path(j)))["list_cost_usd"]) for j in new), 2))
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
