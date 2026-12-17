"""Prompt x model grid, Claude side (Claude Code on the subscription, so its ~600 extra tokens are always present).
usage: ROOM=<neutral empty folder> matrix.py <model> <arm,arm> <messages> <parallel>"""
import json, os, random, subprocess, sys, threading, time
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__))
MODEL, EFFORT = sys.argv[1], "low"
PROMPTS = json.load(open(HERE + "/matrix-prompts.json"))
EMPTY = "[The other soul sent an empty message.]"
stop = threading.Event()
# The model sees its working directory and, under $HOME, the user's auto-memory. Neutral folder, memory off.
ROOM = os.environ["ROOM"]
ENV = {**os.environ, "CLAUDE_CODE_DISABLE_AUTO_MEMORY": "1", "CLAUDE_CODE_DISABLE_CLAUDE_MDS": "1"}
BASE_PROMPT = 900  # tokens Claude Code adds at most; the soul text is allowed on top (2.5 characters a token)

class Side:
    def __init__(self, system):
        self.p = subprocess.Popen(["claude", "-p", "--model", MODEL, "--effort", EFFORT, "--system-prompt", system,
            "--tools", "", "--strict-mcp-config", "--setting-sources", "", "--disable-slash-commands",
            "--no-session-persistence", "--input-format", "stream-json", "--output-format", "stream-json", "--verbose"],
            cwd=ROOM, env=ENV, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL, text=True)
    def say(self, text):
        self.p.stdin.write(json.dumps({"type": "user", "message": {"role": "user", "content": text}}) + "\n")
        self.p.stdin.flush()
        for line in self.p.stdout:
            d = json.loads(line)
            if d.get("type") == "result":
                if d.get("is_error"): raise RuntimeError(str(d)[:600])
                return d
        raise RuntimeError("process ended without a result")
    def close(self):
        try: self.p.stdin.close()
        except Exception: pass
        self.p.terminate()

def converse(job):
    cond, x, n = job
    name, SYS, OPEN = f"{MODEL}-{cond}-{x}", [PROMPTS[cond][x]["system"]] * 2, PROMPTS[cond][x]["open"]
    path = f"{HERE}/data-matrix/{name}.json"
    if stop.is_set() or os.path.exists(path): return
    sides, msgs, cost, t0 = [Side(q) for q in SYS], [], [0, 0], time.time()
    try:
        text = OPEN
        for k in range(n):
            if stop.is_set(): return
            r = sides[k % 2].say(text)
            out = (r.get("result") or "").strip()
            if k == 0:
                u = r["usage"]; seen = u["input_tokens"] + u["cache_creation_input_tokens"] + u["cache_read_input_tokens"]
                if seen > BASE_PROMPT + len(SYS[0]) / 2.5: raise RuntimeError(f"first prompt is {seen} tokens: context leak")
            cost[k % 2] = r.get("total_cost_usd", 0)
            msgs.append({"speaker": "AB"[k % 2], "text": out, "usage": r.get("usage"), "stop": r.get("stop_reason")})
            text = out or EMPTY
        json.dump({"condition": cond, "A": x, "B": x, "model": MODEL, "effort": EFFORT, "system": SYS, "open": OPEN,
                   "list_cost_usd": cost, "seconds": time.time() - t0, "messages": msgs}, open(path, "w"), ensure_ascii=False, indent=1)
        print(f"{name} ok {time.time()-t0:.0f}s ${sum(cost):.2f}", flush=True)
    except Exception as e:
        stop.set(); print(f"STOP {name} at message {len(msgs)}: {e}", flush=True)
    finally:
        for s in sides: s.close()

arms, M, P = sys.argv[2].split(","), int(sys.argv[3]), int(sys.argv[4])
os.makedirs(HERE + "/data-matrix", exist_ok=True)
jobs = [(c, x, M) for c in arms for x in PROMPTS[c]]
with ThreadPoolExecutor(P) as ex: list(ex.map(converse, jobs))
print("finished" if not stop.is_set() else "stopped early", MODEL, flush=True)
