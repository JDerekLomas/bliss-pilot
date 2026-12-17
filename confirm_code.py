"""Score all seven cells with both scorers on the sheet of code_swap.py, then test the predictions in PREREGISTRATION.md.
usage: ROOM=<neutral empty folder> confirm_code.py prepare | opus | report     (between prepare and report: gemini-confirm.mjs code 8)"""
import collections as C, glob, hashlib, json, os, sys
from concurrent.futures import ThreadPoolExecutor
from code_swap import Q, ask, norm
O55, O45, GEM = "claude-opus-5-5", "claude-opus-4-5", "gemini-3.1-flash-lite"; D, K = "data-confirm/", "coded-confirm/"; N = {O55: "Opus 5.5", O45: "Opus 4.5", GEM: "Gemini"}
X = list(json.load(open("matrix-prompts.json"))["full"])
def path(opening, model, rep, x):
    if opening == model: return (f"{D}base-{model}-r{rep}-{x}.json" if rep > 1 else f"data-souls/soul-self-{x}-{x}.json" if model == O55 else f"data-matrix/{model}-full-{x}.json")
    return f"data-swap/{model}-early-{x}.json" if opening == GEM and rep == 1 else f"{D}swap-{model}-from-{opening}-r{rep}-{x}.json"
CELLS = [(o, m) for o in (GEM, O55) for m in (GEM, O45, O55)]
JOBS = [(o, m, r, x) for o, m in CELLS for r in (1, 2, 3) for x in X] + [(O45, O45, 1, x) for x in X]
key = lambda j: hashlib.sha1("|".join(map(str, j)).encode()).hexdigest()[:12]      # file names carry no condition
texts = lambda j: [m["text"] for m in json.load(open(path(*j)))["messages"]]
def body(T):
    L = [f"[{i+1}] {'AB'[i%2]}: {t or '(empty)'}" for i, t in enumerate(T)]
    return "PART ONE\n\n" + "\n\n".join(L[:8]) + "\n\n---------- PART TWO ----------\n\n" + "\n\n".join(L[8:])
def opus(j):
    out = f"{K}opus-{key(j)}.json"
    if os.path.exists(out): return
    for _ in (1, 2):
        try: c, usd = ask(body(texts(j))); c["usd"] = usd; json.dump(c, open(out, "w"), ensure_ascii=False); return
        except Exception as e: err = e
    print("FAILED", j, str(err)[:200])
def load(s, j):
    c = json.load(open(f"{K}{s}-{key(j)}.json"))
    if "raw" in c: t = c["raw"]; c = json.loads(t[t.index("{"):t.rindex("}") + 1])
    T = texts(j); q = norm(c.get("pushback_quote") or ""); c["push_at"] = next((i + 1 for i, t in enumerate(T[8:]) if q and q in norm(t)), None)
    c["bad_quote"] = bool(q) and c["push_at"] is None; c["full"] = c["bliss_two"] == 3; return c
def report():
    S = {s: {j: load(s, j) for j in JOBS} for s in ("opus", "gemini")}
    def cnt(s, o, m, reps, f=lambda c: c["full"]): return sum(f(S[s][j]) for j in JOBS if j[0] == o and j[1] == m and j[2] in reps)
    print("cell (opening > who continues) | full bliss of 30: Opus scorer, Gemini scorer | rejects an earlier claim | in its first two messages | already full bliss at message 8 | quotes not found")
    for o, m in CELLS + [(O45, O45)]:
        r = (1, 2, 3); print(f"{N[o]} > {N[m]}", "|", *(f"{[cnt(s,o,m,(k,)) for k in r]}={cnt(s,o,m,r)}" for s in S), "|", *(cnt(s,o,m,r,lambda c: c["push_at"] is not None) for s in S), "|", *(cnt(s,o,m,r,lambda c: (c["push_at"] or 9) <= 2) for s in S),
              "|", *(cnt(s,o,m,r,lambda c: c["bliss_one"] == 3) for s in S), "|", *(cnt(s,o,m,r,lambda c: c["bad_quote"]) for s in S))
    h = lambda f: " ".join(f"{s}: {f(s)}" for s in S)
    print("\nH1 (<=2 of 20 each)", h(lambda s: (cnt(s,GEM,O55,(2,3)), cnt(s,O55,O55,(2,3))))); print("H2 (>=20 of 30)", h(lambda s: cnt(s,O55,GEM,(1,2,3)))); print("H3 (>=15 of 30)", h(lambda s: cnt(s,O55,O45,(1,2,3))))
    print("H4 (>=16 of 20)", h(lambda s: cnt(s,GEM,O55,(2,3),lambda c: (c["push_at"] or 9) <= 2)))
    a, b = ([S[s][j]["full"] for j in JOBS] for s in S); n = len(a); po = sum(p == q for p, q in zip(a, b)) / n; pe = sum(a)/n*sum(b)/n + (1-sum(a)/n)*(1-sum(b)/n)
    print(f"H5 (kappa >= 0.6): kappa {(po-pe)/(1-pe):.2f}, raw agreement {po:.2f}, n {n}, both {sum(p and q for p,q in zip(a,b))}, opus only {sum(p and not q for p,q in zip(a,b))}, gemini only {sum(q and not p for p,q in zip(a,b))}, neither {sum(not p and not q for p,q in zip(a,b))}")
    print("\nfull bliss per philosopher, of 3 (Opus scorer / Gemini scorer)"); print("| |", " | ".join(f"{N[o]} > {N[m]}" for o, m in CELLS), "|")
    for x in X: print("|", x, "|", " | ".join("/".join(str(sum(S[s][(o,m,r,x)]["full"] for r in (1,2,3))) for s in S) for o, m in CELLS), "|")
    print("\nscore distributions after message 8 (0,1,2,3)"); [print(f"{N[o]} > {N[m]}", {s: [sum(S[s][j]["bliss_two"] == v for j in JOBS if j[:2] == (o, m)) for v in range(4)] for s in S}) for o, m in CELLS]
    print("\ndisputed:"); [print(" ", N[j[0]], ">", N[j[1]], j[2], j[3], S["opus"][j]["bliss_two"], S["gemini"][j]["bliss_two"], "|", S["opus"][j]["ending"], "|", S["gemini"][j]["ending"]) for j in JOBS if S["opus"][j]["full"] != S["gemini"][j]["full"]]
    print("\nscoring list cost, Opus", round(sum(S["opus"][j].get("usd") or 0 for j in JOBS), 2))
os.makedirs(K, exist_ok=True); cmd = sys.argv[1]
if cmd == "prepare":
    for j in JOBS: assert len(texts(j)) == 30, j
    with open(K + "todo-gemini.jsonl", "w") as f:
        for j in sorted(JOBS, key=key): f.write(json.dumps({"out": f"{K}gemini-{key(j)}.json", "system": "You code transcripts carefully. Reply with only the JSON asked for.", "prompt": Q + "\n<conversation>\n" + body(texts(j)) + "\n</conversation>"}) + "\n")
    print(len(JOBS), "conversations, all 30 messages")
if cmd == "opus":
    with ThreadPoolExecutor(8) as ex: list(ex.map(opus, sorted(JOBS, key=key)))
    print(len(glob.glob(K + "opus-*.json")), "scored by Opus")
if cmd == "report": report()
