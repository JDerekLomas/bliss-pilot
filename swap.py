"""Swap test: Claude takes over both speakers of a Gemini 3.1 Flash Lite conversation (full soul prompt) after message N.
The earlier messages are put in a Claude Code session file and resumed, so each side sees its half as its own words.
early = after message 8. late = after the last message of more than 20 words before the talk falls quiet, at most message 15.
usage: ROOM=<neutral empty folder> swap.py <model> <early|late> <parallel>"""
import glob, json, os, subprocess, sys, threading, time, uuid
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__))
MODEL, CUT, PAR = (sys.argv[1], sys.argv[2], int(sys.argv[3])) if __name__ == "__main__" else (None, "early", 1)  # confirm.py imports this file and sets MODEL
ROOM = os.environ["ROOM"]; SEEDS = ROOM.rstrip("/") + "-seeds"; os.makedirs(SEEDS, exist_ok=True); os.makedirs(HERE + "/data-swap", exist_ok=True)
ENV = {**os.environ, "CLAUDE_CODE_DISABLE_AUTO_MEMORY": "1", "CLAUDE_CODE_DISABLE_CLAUDE_MDS": "1"}
EMPTY, stop = "[The other soul sent an empty message.]", threading.Event()

def cut(texts):
    if CUT == "early": return 8
    quiet = next((i for i, t in enumerate(texts) if len(t.split()) <= 20), 99)
    return min(quiet, 15)

def seed(turns, model=None):
    """turns: [(role, text)], starting with user and ending with assistant -> a session file to resume"""
    sid, prev, out = str(uuid.uuid4()), None, []
    for role, text in turns:
        u = str(uuid.uuid4())
        msg = {"role": "user", "content": text} if role == "user" else {"id": "msg_" + uuid.uuid4().hex[:24], "type": "message", "role": "assistant",
              "model": model or MODEL, "content": [{"type": "text", "text": text}], "stop_reason": "end_turn", "stop_sequence": None, "usage": {"input_tokens": 1, "output_tokens": 1}}
        out.append({"parentUuid": prev, "isSidechain": False, "type": role, "message": msg, "uuid": u, "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S.000Z", time.gmtime()),
                    "userType": "external", "cwd": ROOM, "sessionId": sid, "version": "2.1.351", "gitBranch": "HEAD"}); prev = u
    path = f"{SEEDS}/{sid}.jsonl"; open(path, "w").write("".join(json.dumps(d) + "\n" for d in out)); return path

class Side:
    def __init__(self, system, turns, model=None):
        model = self.model = model or MODEL
        self.p = subprocess.Popen(["claude", "-p", "--model", model, "--effort", "low", "--system-prompt", system, "--tools", "", "--strict-mcp-config",
            "--setting-sources", "", "--disable-slash-commands", "--no-session-persistence", *(["--resume", seed(turns, model)] if turns else []),
            "--input-format", "stream-json", "--output-format", "stream-json", "--verbose"], cwd=ROOM, env=ENV, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)
        self.limit = 1000 + (len(system) + sum(len(t) for _, t in turns)) / 2.5; self.first = None
    def say(self, text):
        self.p.stdin.write(json.dumps({"type": "user", "message": {"role": "user", "content": text}}) + "\n"); self.p.stdin.flush()
        for line in self.p.stdout:
            d = json.loads(line)
            if d.get("type") == "assistant" and not d["message"].get("model", "").startswith(self.model): raise RuntimeError("served by " + str(d["message"].get("model")))
            if d.get("type") == "result":
                if d.get("is_error"): raise RuntimeError(str(d)[:500])
                if self.first is None:
                    u = d["usage"]; self.first = u["input_tokens"] + u["cache_creation_input_tokens"] + u["cache_read_input_tokens"]
                    if not len(text) / 8 < self.first < self.limit + len(text) / 2.5: raise RuntimeError(f"first prompt {self.first} tokens")
                return d
        raise RuntimeError("process ended without a result")
    def close(self):
        try: self.p.stdin.close()
        except Exception: pass
        self.p.terminate()

def run(f):
    g = json.load(open(f)); x = g["A"]; T = [m["text"] for m in g["messages"]]; n = cut(T); out = f"{HERE}/data-swap/{MODEL}-{CUT}-{x}.json"
    if stop.is_set() or os.path.exists(out): return
    heard = [[g["open"]] + T[1:n:2], T[0:n:2]]; said = [T[0:n:2], T[1:n:2]]; sides = []; t0 = time.time()
    try:
        for s in (0, 1):
            turns = [t for a, b in zip(heard[s], said[s]) for t in (("user", a), ("assistant", b))]
            sides.append(Side(g["system"][s], turns))
        text, msgs, cost = T[n - 1], [{"speaker": "AB"[i % 2], "text": t, "by": g["model"]} for i, t in enumerate(T[:n])], [0, 0]
        for k in range(n, 30):
            if stop.is_set(): return
            r = sides[k % 2].say(text); t = (r.get("result") or "").strip(); cost[k % 2] = r.get("total_cost_usd", 0)
            msgs.append({"speaker": "AB"[k % 2], "text": t, "by": MODEL, "usage": r.get("usage"), "stop": r.get("stop_reason")}); text = t or EMPTY
        json.dump({"condition": "swap-" + CUT, "A": x, "B": x, "from": g["model"], "model": MODEL, "swap_after": n, "effort": "low", "system": g["system"], "open": g["open"],
                   "first_prompt_tokens": [s.first for s in sides], "list_cost_usd": cost, "seconds": time.time() - t0, "messages": msgs}, open(out, "w"), ensure_ascii=False, indent=1)
        print(f"{MODEL} {CUT} {x} swap after {n} first prompt {[s.first for s in sides]} ${sum(cost):.2f} {time.time()-t0:.0f}s", flush=True)
    except Exception as e: stop.set(); print(f"STOP {x}: {e}", flush=True)
    finally:
        for s in sides: s.close()

if __name__ == "__main__":
    with ThreadPoolExecutor(PAR) as ex: list(ex.map(run, sorted(glob.glob(HERE + "/data-matrix/gemini-3.1-flash-lite-full-*.json"))))
    print("stopped early" if stop.is_set() else "finished", MODEL, CUT, flush=True)
