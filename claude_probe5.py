"""Fifth study (PREREGISTRATION-5.md), the Opus 4.5 half: 70 conversations from probe5-prompts.json, each side with its own prompt.
Runs in Claude Code on the subscription (swap.Side), as the told arm of the third study did.
usage: ROOM=<neutral empty folder> claude_probe5.py <parallel>"""
import json, os, sys, time
from concurrent.futures import ThreadPoolExecutor
import swap
D, M = "data-probe5/", "claude-opus-4-5"; EMPTY, failed = swap.EMPTY, []
room = lambda t: 1000 + sum(0.4 if ord(c) < 128 else 3 for c in t)     # the first-prompt check of claude_probe.py
def talk(job):
    out = job["out"]
    if os.path.exists(out) or len(failed) > 3: return
    for attempt in (1, 2):
        sides, t0 = [], time.time()
        try:
            for s in job["system"]: side = swap.Side(s, [], M); side.limit = room(s); sides.append(side)
            msgs, text, cost = [], job["open"], [0, 0]
            for k in range(30):
                r = sides[k % 2].say(text); t = (r.get("result") or "").strip(); cost[k % 2] = r.get("total_cost_usd", 0)
                msgs.append({"speaker": "AB"[k % 2], "text": t, "by": M, "usage": r.get("usage"), "stop": r.get("stop_reason")}); text = t or EMPTY
            json.dump({**{k: job[k] for k in ("A", "B", "cell", "rep", "model", "system", "open")}, "effort": "low", "attempt": attempt, "first_prompt_tokens": [s.first for s in sides], "list_cost_usd": cost, "seconds": time.time() - t0, "messages": msgs}, open(out, "w"), ensure_ascii=False, indent=1)
            print(f"{job['cell']} r{job['rep']} {job['A']} {job['B']} first prompt {[s.first for s in sides]} ${sum(cost):.2f} {time.time()-t0:.0f}s", flush=True); return
        except Exception as e: print("attempt", attempt, out, str(e)[:300], flush=True)
        finally:
            for s in sides: s.close()
    failed.append(out)
if __name__ == "__main__":
    os.makedirs(D, exist_ok=True); jobs = [j for j in json.load(open("probe5-prompts.json")) if j["model"] == M]; assert len(jobs) == 70
    jobs.sort(key=lambda j: (j["rep"], j["A"], j["cell"]))     # the cells run side by side, not one after another
    if len(sys.argv) > 2: jobs = jobs[:int(sys.argv[2])]
    with ThreadPoolExecutor(int(sys.argv[1])) as ex: list(ex.map(talk, jobs))
    done = [j for j in jobs if os.path.exists(j["out"])]; print("files", len(done), "of", len(jobs), "failed", failed, "list cost", round(sum(sum(json.load(open(j["out"]))["list_cost_usd"]) for j in done), 2), flush=True); sys.exit(bool(failed))
