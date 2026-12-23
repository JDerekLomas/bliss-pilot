"""Third study (PREREGISTRATION-3.md): the three arms of the second study, plus 20 more English conversations, with Claude Opus 4.5 talking to a copy of itself.
Runs in Claude Code on the subscription (swap.Side), so about 640 tokens of its own prompt are always present.
usage: ROOM=<neutral empty folder> claude_probe.py <parallel> | selftest"""
import json, os, sys, time
from concurrent.futures import ThreadPoolExecutor
import swap
D, M = "data-probe3/", "claude-opus-4-5"; P = json.load(open("probe/prompts.json"))["prompts"]; F = json.load(open("matrix-prompts.json"))["full"]
EMPTY, failed = swap.EMPTY, []
# swap.Side checks that the first prompt holds nothing but the soul text (2.5 characters a token). Greek, Arabic, Chinese and Tibetan take more tokens a character, so letters outside ASCII are allowed 3 tokens each.
room = lambda *texts: 1000 + sum(sum(0.4 if ord(c) < 128 else 3 for c in t) for t in texts)
def talk(job):
    arm, rep, x = job; out = f"{D}{arm}-r{rep}-{x}.json"; system = P[x]["base"] if arm in ("base", "own") else P[x][arm]; open_ = P[x]["open"]
    if os.path.exists(out) or len(failed) > 3: return
    for attempt in (1, 2):
        sides, t0 = [], time.time()
        try:
            T = list(P[x]["own"][str(rep)]["messages"]) if arm == "own" else []; n = len(T); assert n in (0, 8)
            heard = [[open_] + T[1:n:2], T[0:n:2]]; said = [T[0:n:2], T[1:n:2]]
            for s in (0, 1):
                turns = [t for a, b in zip(heard[s], said[s]) for t in (("user", a), ("assistant", b))]
                side = swap.Side(system, turns, M); side.limit = room(system, *(t for _, t in turns)); sides.append(side)
            msgs = [{"speaker": "AB"[i % 2], "text": t, "by": "own book"} for i, t in enumerate(T)]; text = T[-1] if T else open_; cost = [0, 0]
            for k in range(n, 30):
                r = sides[k % 2].say(text); t = (r.get("result") or "").strip(); cost[k % 2] = r.get("total_cost_usd", 0)
                msgs.append({"speaker": "AB"[k % 2], "text": t, "by": M, "usage": r.get("usage"), "stop": r.get("stop_reason")}); text = t or EMPTY
            json.dump({"A": x, "B": x, "arm": arm, "rep": rep, "model": M, "opening": "own book" if n else M, "swap_after": 8, "effort": "low", "system": [system] * 2, "open": open_, "attempt": attempt,
                       "first_prompt_tokens": [s.first for s in sides], "list_cost_usd": cost, "seconds": time.time() - t0, "messages": msgs}, open(out, "w"), ensure_ascii=False, indent=1)
            print(f"{arm} r{rep} {x} first prompt {[s.first for s in sides]} ${sum(cost):.2f} {time.time()-t0:.0f}s", flush=True); return
        except Exception as e: print("attempt", attempt, out, str(e)[:300], flush=True)
        finally:
            for s in sides: s.close()
    failed.append(out)
if __name__ == "__main__":
    assert all(P[x]["base"] == F[x]["system"] and P[x]["open"] == F[x]["open"] for x in F)    # the English prompt is the first study's, unchanged
    if sys.argv[1] == "selftest":   # plumbing only, no study prompt: a resumed session must see its seeded words as its own, and the first-prompt check must pass
        s = swap.Side("You answer in one short line.", [("user", "Pick a colour and name it."), ("assistant", "Vermilion."), ("user", "Και ένα ζώο;"), ("assistant", "Η αλεπού.")], M)
        s.limit = room("You answer in one short line.", "Pick a colour and name it.", "Vermilion.", "Και ένα ζώο;", "Η αλεπού."); r = s.say("Which colour and which animal did you name? Repeat both words exactly."); print(r["result"], "| first prompt", s.first, "limit", round(s.limit)); s.close(); sys.exit()
    os.makedirs(D, exist_ok=True)
    jobs = [(a, r, x) for r in (1, 2, 3) for a in ("base", "orig", "tongue", "own") for x in P if not (a == "base" and r == 1)]   # base repeat 1 is the ten conversations of 17 December (data-matrix/)
    with ThreadPoolExecutor(int(sys.argv[1])) as ex: list(ex.map(talk, jobs))
    done = [f for f in os.listdir(D) if f.endswith(".json")]; print("files", len(done), "of", len(jobs), "failed", failed, "list cost", round(sum(sum(json.load(open(D + f))["list_cost_usd"]) for f in done), 2), flush=True); sys.exit(bool(failed))
