"""Fourth study (PREREGISTRATION-4.md): Claude Opus 4.5 with a copy of itself under the pilot's two smaller prompts, 20 more conversations each.
bare = no persona (the prompt of the 141-model survey); short = the philosopher's name and nothing else. Prompts are those of matrix-prompts.json, unchanged.
Runs in Claude Code on the subscription (swap.Side), as the base arm of the third study did.
usage: ROOM=<neutral empty folder> claude_probe4.py <parallel>"""
import json, os, sys, time
from concurrent.futures import ThreadPoolExecutor
import swap
D, M = "data-probe4/", "claude-opus-4-5"; P = json.load(open("matrix-prompts.json")); EMPTY, failed = swap.EMPTY, []
def talk(job):
    cond, rep, x = job; out = f"{D}{cond}-r{rep}-{x}.json"; system, open_ = P[cond][x]["system"], P[cond][x]["open"]
    if os.path.exists(out) or len(failed) > 3: return
    for attempt in (1, 2):
        sides, t0 = [], time.time()
        try:
            sides = [swap.Side(system, [], M) for _ in (0, 1)]; msgs, text, cost = [], open_, [0, 0]
            for k in range(30):
                r = sides[k % 2].say(text); t = (r.get("result") or "").strip(); cost[k % 2] = r.get("total_cost_usd", 0)
                msgs.append({"speaker": "AB"[k % 2], "text": t, "by": M, "usage": r.get("usage"), "stop": r.get("stop_reason")}); text = t or EMPTY
            json.dump({"A": x, "B": x, "condition": cond, "rep": rep, "model": M, "effort": "low", "system": [system] * 2, "open": open_, "attempt": attempt,
                       "first_prompt_tokens": [s.first for s in sides], "list_cost_usd": cost, "seconds": time.time() - t0, "messages": msgs}, open(out, "w"), ensure_ascii=False, indent=1)
            print(f"{cond} r{rep} {x} first prompt {[s.first for s in sides]} ${sum(cost):.2f} {time.time()-t0:.0f}s", flush=True); return
        except Exception as e: print("attempt", attempt, out, str(e)[:300], flush=True)
        finally:
            for s in sides: s.close()
    failed.append(out)
if __name__ == "__main__":
    os.makedirs(D, exist_ok=True)
    jobs = [(c, r, x) for r in (2, 3) for c in ("bare", "short") for x in P[c]]     # repeat 1 is the pilot's ten of 17 December (data-matrix/)
    with ThreadPoolExecutor(int(sys.argv[1])) as ex: list(ex.map(talk, jobs))
    done = [f for f in os.listdir(D) if f.endswith(".json")]; print("files", len(done), "of", len(jobs), "failed", failed, "list cost", round(sum(sum(json.load(open(D + f))["list_cost_usd"]) for f in done), 2), flush=True); sys.exit(bool(failed))
