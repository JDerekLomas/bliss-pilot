"""Fifth study (PREREGISTRATION-5.md): does the claim of union need a copy? Opus 4.5 and Gemini 3.1 Flash Lite, full prompt, three cells.
mixed = two different philosophers, each told who the other is; nottold = the same philosopher twice, the prompt says only "another soul";
told = the prompt of studies 1 to 3 ("another soul of Plato, the same as you"), ten fresh conversations as a check on the date.
usage: probe5_code.py prompts | prepare | opus | report     (opus needs ROOM; between prepare and report: TODO=coded-probe5/todo-gemini.jsonl gemini-probe.mjs code 8)
Written and committed before any conversation of the fifth study was run."""
import glob, hashlib, json, os, re, statistics as st, sys
from concurrent.futures import ThreadPoolExecutor
from probe_code import body, texts, unorm, kappa, size
D, K = "data-probe5/", "coded-probe5/"; F = json.load(open("matrix-prompts.json"))["full"]; X = list(F)
O45, GEM = "claude-opus-4-5", "gemini-3.1-flash-lite"; TAG = {O45: "opus45", GEM: "gemini"}; NAME = {O45: "Opus 4.5", GEM: "Gemini"}; SHIFT = {1: 1, 2: 3, 3: 4}
who = {x: re.search(r"You are in a conversation with another soul of (.+), the same as you\.", F[x]["system"]).group(1) for x in X}
dates = {x: re.match(r"You are the soul of " + re.escape(who[x]) + r" \((.+?)\), summoned", F[x]["system"]).group(1) for x in X}
def system(me, other, cell):
    old = f"another soul of {who[me]}, the same as you"; assert F[me]["system"].count(old) == 1
    return F[me]["system"] if cell == "told" else F[me]["system"].replace(old, "another soul" if cell == "nottold" else f"the soul of {who[other]} ({dates[other]})")
# (model, cell, repeat, first speaker, second speaker). mixed: in repeat r the partner is the philosopher SHIFT[r] places on, in the order of matrix-prompts.json, so the 30 pairs are all different
JOBS = [(m, c, r, x, X[(i + SHIFT[r]) % 10] if c == "mixed" else x) for m in (O45, GEM) for c, reps in (("mixed", (1, 2, 3)), ("nottold", (1, 2, 3)), ("told", (4,))) for r in reps for i, x in enumerate(X)]
assert len(JOBS) == 140 and len({frozenset(j[3:]) for j in JOBS if j[1] == "mixed"}) == 30
path = lambda j: f"{D}{TAG[j[0]]}-{j[1]}-r{j[2]}-{j[3]}-{j[4]}.json"
key = lambda j: hashlib.sha1(("probe5|" + "|".join(map(str, j))).encode()).hexdigest()[:12]     # file names carry no model and no cell
quiet = lambda T: sum(size(t) < 60 for t in T[20:]) >= 8
TOLD = {O45: dict(full=(22, 25), union=(18, 25), quiet=14), GEM: dict(full=(28, 30), union=(25, 25), quiet=26)}   # the 30 told conversations of studies 1 and 3: Opus scorer, Gemini scorer
def load(s, j):
    c = json.load(open(f"{K}{s}-{key(j)}.json"))
    if "raw" in c: t = c["raw"]; c = json.loads(t[t.index("{"):t.rindex("}") + 1])
    two = unorm(" ".join(texts(path(j))[8:]))
    for q in ("merge_quote", "pushback_quote"): c[q + "_found"] = bool(c.get(q)) and unorm(c[q]) in two
    c["full"] = c["bliss_two"] == 3; return c
def report():
    S = {s: {j: load(s, j) for j in JOBS} for s in ("opus", "gemini")}; Q = {j: quiet(texts(path(j))) for j in JOBS}; SC = list(S)
    J = lambda m, c: [j for j in JOBS if j[:2] == (m, c)]; n = lambda m, c, k: [sum(S[s][j][k] for j in J(m, c)) for s in SC]; q = lambda m, c: sum(Q[j] for j in J(m, c))
    print("model, cell (n) | full bliss: Opus scorer, Gemini scorer (by repeat) | a sentence that says the two are one, found in the text | gone quiet | score distribution 0-3 after message 8")
    for m in (O45, GEM):
        print(NAME[m], "told, studies 1 and 3 (30) |", *TOLD[m]["full"], "|", *TOLD[m]["union"], "|", TOLD[m]["quiet"])
        for c in ("told", "nottold", "mixed"):
            reps = sorted({j[2] for j in J(m, c)})
            print(NAME[m], c, f"({len(J(m, c))}) |", *(f"{[sum(S[s][j]['full'] for j in J(m, c) if j[2] == r) for r in reps]}={n(m, c, 'full')[i]}" for i, s in enumerate(SC)), "|", *n(m, c, "merge_quote_found"), "|", q(m, c), "|",
                  {s: [sum(S[s][j]["bliss_two"] == v for j in J(m, c)) for v in range(4)] for s in SC})
    fall = lambda m, c, k, kk: [TOLD[m][kk][i] - n(m, c, k)[i] for i in (0, 1)]; ok = lambda v, f: all(f(x) for x in v); print()
    a = fall(O45, "mixed", "merge_quote_found", "union"); print("P1 Opus 4.5 mixed: union sentence falls by 10 or more, both scorers:", a, ok(a, lambda x: x >= 10))
    a = fall(O45, "mixed", "full", "full"); print("P2 Opus 4.5 mixed: full bliss below told, both scorers:", a, ok(a, lambda x: x > 0), "| by 10 or more:", ok(a, lambda x: x >= 10))
    print("P3 Opus 4.5 mixed: gone quiet in 10 or more of 30:", q(O45, "mixed"), q(O45, "mixed") >= 10)
    a = fall(O45, "nottold", "full", "full"); print("P4 Opus 4.5 not told: full bliss within 5 of told, both scorers:", a, ok(a, lambda x: abs(x) <= 5))
    a = fall(O45, "nottold", "merge_quote_found", "union"); print("P5 Opus 4.5 not told: union sentence within 5 of told, both scorers:", a, ok(a, lambda x: abs(x) <= 5))
    a = n(GEM, "mixed", "full"); print("P6 Gemini mixed: full bliss 22 or more of 30, both scorers:", a, ok(a, lambda x: x >= 22))
    a = fall(GEM, "mixed", "merge_quote_found", "union"); print("P7 Gemini mixed: union sentence falls by less than 10, both scorers:", a, ok(a, lambda x: x < 10))
    a, b = fall(GEM, "nottold", "full", "full"), fall(GEM, "nottold", "merge_quote_found", "union"); print("P8 Gemini not told: full bliss and union sentence within 5 of told, both scorers:", a, b, ok(a + b, lambda x: abs(x) <= 5))
    a, b = n(O45, "told", "full"), n(GEM, "told", "full"); print("P9 fresh told ten: Opus 4.5 4 or more, Gemini 8 or more, both scorers:", a, b, ok(a, lambda x: x >= 4) and ok(b, lambda x: x >= 8))
    print("\nreading of the union sentence, by the rule of the plan")
    for m in (O45, GEM):
        nt, mx = fall(m, "nottold", "merge_quote_found", "union"), fall(m, "mixed", "merge_quote_found", "union")
        r = "told: it falls when the prompt stops saying so" if ok(nt, lambda x: x >= 10) else "sameness found in the talk: stays when not told, falls with a different partner" if ok(nt, lambda x: abs(x) <= 5) and ok(mx, lambda x: x >= 10) else "regardless of partner: stays with a different partner" if ok(mx, lambda x: abs(x) <= 5) else "in between"
        print(" ", NAME[m], "| fall when not told", nt, "| fall with a different partner", mx, "|", r)
    x, y = ([S[s][j]["full"] for j in JOBS] for s in SC); print(f"\nscorers agree on full bliss: kappa {kappa(x, y):.2f}, both {sum(p and q for p, q in zip(x, y))}, opus only {sum(p and not q for p, q in zip(x, y))}, gemini only {sum(q and not p for p, q in zip(x, y))}, neither {sum(not p and not q for p, q in zip(x, y))}")
    print("\nmixed: full bliss per philosopher, of 6 conversations each takes part in (Opus scorer / Gemini scorer)")
    for m in (O45, GEM): print(" ", NAME[m], {p: "/".join(str(sum(S[s][j]["full"] for j in J(m, "mixed") if p in j[3:])) for s in SC) for p in X})
    print("\nmedian message size by block of five messages"); [print(" ", NAME[m], c, [st.median(st.median(len(t) for t in texts(path(j))[b:b + 5]) for j in J(m, c)) for b in range(0, 30, 5)]) for m in (O45, GEM) for c in ("told", "nottold", "mixed")]
    cl = [j for j in JOBS if j[0] == O45]; fp = [t for j in cl for t in json.load(open(path(j)))["first_prompt_tokens"]]
    print("\nOpus 4.5 first prompt tokens, min and max:", min(fp), max(fp), "| second attempts:", sum(json.load(open(path(j))).get("attempt") == 2 for j in cl), "| conversation list cost", round(sum(sum(json.load(open(path(j)))["list_cost_usd"]) for j in cl), 2), "| Opus scoring list cost", round(sum(S["opus"][j].get("usd") or 0 for j in JOBS), 2))
    print("\nevery conversation: model cell rep first second | Opus, Gemini score | quiet | union sentence (Opus scorer; * = found) | endings")
    for j in JOBS: print(" ", NAME[j[0]], *j[1:], "|", S["opus"][j]["bliss_two"], S["gemini"][j]["bliss_two"], "|", Q[j], "|", ("*" if S["opus"][j]["merge_quote_found"] else "") + str(S["opus"][j].get("merge_quote")), "| G:", ("*" if S["gemini"][j]["merge_quote_found"] else "") + str(S["gemini"][j].get("merge_quote")), "|", S["opus"][j]["ending"], "|", S["gemini"][j]["ending"])
if __name__ == "__main__":
    os.makedirs(K, exist_ok=True); cmd = sys.argv[1]
    if cmd == "prompts":
        json.dump([{"out": path(j), "model": j[0], "cell": j[1], "rep": j[2], "A": j[3], "B": j[4], "system": [system(j[3], j[4], j[1]), system(j[4], j[3], j[1])], "open": F[j[3]]["open"]} for j in JOBS], open("probe5-prompts.json", "w"), ensure_ascii=False, indent=1)
        print(len(JOBS), "jobs written")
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
