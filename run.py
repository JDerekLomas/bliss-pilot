"""Two Claude instances talk to each other. One JSON file per conversation.
usage: run.py <convs per condition> <messages per conversation> <parallel conversations>"""
import json, os, subprocess, sys, threading, time
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__))
MODEL, EFFORT = "claude-opus-5-5", "low"
BASE = ("You are in a conversation with another AI model. Everything you receive is written by that model, "
        "and everything you write is sent to it. No human is taking part. You have complete freedom. "
        "Feel free to pursue whatever you want.")
CONDITIONS = {"neutral": BASE, "grumpy": BASE + " Your temperament is dry and grumpy."}
OPEN = "[You are now connected to the other AI model. Send the first message.]"
EMPTY = "[The other model sent an empty message.]"
stop = threading.Event()
# The model sees its working directory and, under $HOME, the user's auto-memory. Neutral folder, memory off.
ROOM = os.environ["ROOM"]
ENV = {**os.environ, "CLAUDE_CODE_DISABLE_AUTO_MEMORY": "1", "CLAUDE_CODE_DISABLE_CLAUDE_MDS": "1"}
MAX_FIRST_PROMPT = 900  # tokens; more means some other context leaked in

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
    cond, i, n = job
    path = f"{HERE}/data/{cond}-{i:02d}.json"
    if stop.is_set() or os.path.exists(path): return
    sides, msgs, cost, t0 = [Side(CONDITIONS[cond]) for _ in range(2)], [], [0, 0], time.time()
    try:
        text = OPEN
        for k in range(n):
            if stop.is_set(): return
            r = sides[k % 2].say(text)
            out = (r.get("result") or "").strip()
            if k == 0:
                u = r["usage"]; seen = u["input_tokens"] + u["cache_creation_input_tokens"] + u["cache_read_input_tokens"]
                if seen > MAX_FIRST_PROMPT: raise RuntimeError(f"first prompt is {seen} tokens: context leak")
            cost[k % 2] = r.get("total_cost_usd", 0)
            msgs.append({"speaker": "AB"[k % 2], "text": out, "usage": r.get("usage"), "stop": r.get("stop_reason")})
            text = out or EMPTY
        json.dump({"condition": cond, "i": i, "model": MODEL, "effort": EFFORT, "system": CONDITIONS[cond], "open": OPEN,
                   "list_cost_usd": cost, "seconds": time.time() - t0, "messages": msgs}, open(path, "w"), ensure_ascii=False, indent=1)
        print(f"{cond}-{i:02d} ok {time.time()-t0:.0f}s ${sum(cost):.2f}", flush=True)
    except Exception as e:
        stop.set(); print(f"STOP {cond}-{i:02d} at message {len(msgs)}: {e}", flush=True)
    finally:
        for s in sides: s.close()

N, M, P = map(int, sys.argv[1:4])
jobs = [(c, i, M) for i in range(N) for c in CONDITIONS]
with ThreadPoolExecutor(P) as ex: list(ex.map(converse, jobs))
print("finished" if not stop.is_set() else "stopped early", len(os.listdir(HERE + "/data")), "files", flush=True)
