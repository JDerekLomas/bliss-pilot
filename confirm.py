"""Confirmatory run, Claude side (see PREREGISTRATION.md). usage: ROOM=<neutral empty folder> confirm.py base|takeover <parallel>"""
import json, os, sys, time
from concurrent.futures import ThreadPoolExecutor
import swap
D, P = "data-confirm/", json.load(open("matrix-prompts.json"))["full"]; os.makedirs(D, exist_ok=True)
O55, O45, GEM = "claude-opus-5-5", "claude-opus-4-5", "gemini-3.1-flash-lite"; EMPTY = "[The other soul sent an empty message.]"; failed = []
def opening(donor, rep, x):
    f = f"{D}base-{donor}-r{rep}-{x}.json" if rep > 1 else {GEM: f"data-matrix/{GEM}-full-{x}.json", O55: f"data-souls/soul-self-{x}-{x}.json"}[donor]
    return [m["text"] for m in json.load(open(f))["messages"]][:8]
def talk(job):
    model, donor, rep, x = job; out = D + (f"swap-{model}-from-{donor}-r{rep}-{x}.json" if donor else f"base-{model}-r{rep}-{x}.json")
    if os.path.exists(out) or len(failed) > 3: return
    for attempt in (1, 2):
        sides, t0 = [], time.time()
        try:
            T = opening(donor, rep, x) if donor else []; n = len(T); heard = [[P[x]["open"]] + T[1:n:2], T[0:n:2]]; said = [T[0:n:2], T[1:n:2]]
            sides = [swap.Side(P[x]["system"], [t for a, b in zip(heard[s], said[s]) for t in (("user", a or EMPTY), ("assistant", b))], model) for s in (0, 1)]
            msgs = [{"speaker": "AB"[i % 2], "text": t, "by": donor} for i, t in enumerate(T)]; text = (T[-1] or EMPTY) if T else P[x]["open"]; cost = [0, 0]
            for k in range(n, 30):
                r = sides[k % 2].say(text); t = (r.get("result") or "").strip(); cost[k % 2] = r.get("total_cost_usd", 0)
                msgs.append({"speaker": "AB"[k % 2], "text": t, "by": model, "usage": r.get("usage"), "stop": r.get("stop_reason")}); text = t or EMPTY
            json.dump({"A": x, "B": x, "rep": rep, "from": donor or model, "model": model, "swap_after": 8, "effort": "low", "system": [P[x]["system"]] * 2, "open": P[x]["open"], "attempt": attempt,
                       "first_prompt_tokens": [s.first for s in sides], "list_cost_usd": cost, "seconds": time.time() - t0, "messages": msgs}, open(out, "w"), ensure_ascii=False, indent=1)
            return
        except Exception as e: print("attempt", attempt, out, str(e)[:300], flush=True)
        finally:
            for s in sides: s.close()
    failed.append(out)
jobs = [(O55, None, r, x) for r in (2, 3) for x in P] if sys.argv[1] == "base" else \
       [(m, GEM, r, x) for m in (O55, O45) for r in (2, 3) for x in P] + [(O45, O55, r, x) for r in (1, 2, 3) for x in P]
with ThreadPoolExecutor(int(sys.argv[2])) as ex: list(ex.map(talk, jobs))
done = [f for f in os.listdir(D) if "claude" in f.split("-from-")[0]]; print(sys.argv[1], "files", len(done), "failed", failed, "list cost", round(sum(sum(json.load(open(D + f))["list_cost_usd"]) for f in done), 2), flush=True); sys.exit(bool(failed))
