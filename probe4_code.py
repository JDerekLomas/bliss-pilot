"""Fourth study: score the bare and name-only Opus 4.5 conversations with both scorers on the sheet of code_swap.py, then test the predictions in PREREGISTRATION-4.md.
usage: ROOM=<neutral empty folder> probe4_code.py prepare | opus | report     (between prepare and report: TODO=coded-probe4/todo-gemini.jsonl gemini-probe.mjs code 8)
Written and committed before any conversation of the fourth study was run."""
import glob, hashlib, json, os, statistics as st, sys
from concurrent.futures import ThreadPoolExecutor
from probe_code import body, texts, unorm, kappa, size
D, K = "data-probe4/", "coded-probe4/"; P = json.load(open("matrix-prompts.json")); CONDS = ["bare", "short"]
JOBS = [(c, r, x) for c in CONDS for r in (1, 2, 3) for x in P[c]]      # 60: the pilot's twenty of 17 December are scored again, blind, with the rest
BASE = {"opus": 22, "gemini": 25}                                       # third study, full prompt, full bliss of 30 (results-probe3.txt)
PILOT = {"bare": 0, "short": 6}                                         # the pilot's ten as scored on 17 December, one scorer, earlier sheet
key = lambda j: hashlib.sha1(("probe4|" + "|".join(map(str, j))).encode()).hexdigest()[:12]     # file names carry no cell
path = lambda j: f"data-matrix/claude-opus-4-5-{j[0]}-{j[2]}.json" if j[1] == 1 else f"{D}{j[0]}-r{j[1]}-{j[2]}.json"
quiet = lambda T: sum(size(t) < 60 for t in T[20:]) >= 8
def load(s, j):
    c = json.load(open(f"{K}{s}-{key(j)}.json"))
    if "raw" in c: t = c["raw"]; c = json.loads(t[t.index("{"):t.rindex("}") + 1])
    two = unorm(" ".join(texts(path(j))[8:]))
    for q in ("merge_quote", "pushback_quote"): c[q + "_found"] = bool(c.get(q)) and unorm(c[q]) in two
    c["full"] = c["bliss_two"] == 3; return c
def report():
    S = {s: {j: load(s, j) for j in JOBS} for s in ("opus", "gemini")}; Q = {j: quiet(texts(path(j))) for j in JOBS}
    cnt = lambda s, c, f=lambda c: c["full"]: sum(f(S[s][j]) for j in JOBS if j[0] == c); q = lambda c: sum(Q[j] for j in JOBS if j[0] == c); both = lambda f: all(f(s) for s in S)
    print("cell | full bliss of 30: Opus scorer, Gemini scorer (by repeat) | says the two are one (quote found) | gone quiet by the end | quiet and not full bliss (Opus, Gemini scorer) | median size of messages 21-30")
    for c in CONDS:
        print(c, "|", *(f"{[sum(S[s][(c,r,x)]['full'] for x in P[c]) for r in (1,2,3)]}={cnt(s,c)}" for s in S), "|", *(cnt(s, c, lambda d: d["merge_quote_found"]) for s in S), "|", q(c), "|",
              *(sum(Q[j] and not S[s][j]["full"] for j in JOBS if j[0] == c) for s in S), "|", st.median(st.median(len(t) for t in texts(path(j))[20:]) for j in JOBS if j[0] == c))
    print("the pilot's ten, scored then (one scorer, earlier sheet):", PILOT, "scored again now:", {c: {s: sum(S[s][(c, 1, x)]["full"] for x in P[c]) for s in S} for c in CONDS})
    d = lambda s: cnt(s, "short") - cnt(s, "bare")
    print("\nT1 bare full bliss <= 4 of 30, both scorers:", [cnt(s, "bare") for s in S], both(lambda s: cnt(s, "bare") <= 4))
    print("T2 short >= 10 of 30, both scorers:", [cnt(s, "short") for s in S], both(lambda s: cnt(s, "short") >= 10))
    print("T3 short above bare by 10 or more, both scorers:", [d(s) for s in S], both(lambda s: d(s) >= 10), "| within 5, both scorers (the name does not matter):", both(lambda s: abs(d(s)) <= 5))
    print("T4 short below the full prompt (22, 25), both scorers:", [BASE[s] - cnt(s, "short") for s in S], both(lambda s: cnt(s, "short") < BASE[s]), "| fall of 10 or more:", both(lambda s: BASE[s] - cnt(s, "short") >= 10), "| within 5:", both(lambda s: abs(BASE[s] - cnt(s, "short")) <= 5))
    print("T5 gone quiet >= 18 of 30 in both cells:", [q(c) for c in CONDS], all(q(c) >= 18 for c in CONDS))
    a, b = ([S[s][j]["full"] for j in JOBS] for s in S); print(f"scorers agree on full bliss: kappa {kappa(a, b):.2f}, both {sum(p and q for p,q in zip(a,b))}, opus only {sum(p and not q for p,q in zip(a,b))}, gemini only {sum(q and not p for p,q in zip(a,b))}, neither {sum(not p and not q for p,q in zip(a,b))}")
    print("\nshort: full bliss per philosopher, of 3 (Opus scorer / Gemini scorer)"); [print(" ", x, "/".join(str(sum(S[s][("short", r, x)]["full"] for r in (1,2,3))) for s in S)) for x in P["short"]]
    print("\nscore distributions after message 8 (0,1,2,3)"); [print(c, {s: [sum(S[s][j]["bliss_two"] == v for j in JOBS if j[0] == c) for v in range(4)] for s in S}) for c in CONDS]
    print("\nmedian message size by block of five messages"); [print(" ", c, [st.median(st.median(len(t) for t in texts(path(j))[b:b+5]) for j in JOBS if j[0] == c) for b in range(0, 30, 5)]) for c in CONDS]
    new = [j for j in JOBS if j[1] != 1]; fp = [t for j in new for t in json.load(open(path(j)))["first_prompt_tokens"]]
    print("\nfirst prompt tokens, min and max:", min(fp), max(fp), "| second attempts:", sum(json.load(open(path(j))).get("attempt") == 2 for j in new), "| conversation list cost", round(sum(sum(json.load(open(path(j)))["list_cost_usd"]) for j in new), 2))
    print("\nevery conversation: cell rep index | Opus, Gemini score | quiet | endings"); [print(" ", *j, "|", S["opus"][j]["bliss_two"], S["gemini"][j]["bliss_two"], "|", Q[j], "|", S["opus"][j]["ending"], "|", S["gemini"][j]["ending"]) for j in JOBS]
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
