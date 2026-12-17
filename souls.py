"""Two philosophers' souls (Philosophers' Library cast and passages) talk to each other with no task.
soul-self: each soul with a copy of itself. soul-cross: each soul with two others (seeded ring).
usage: ROOM=<neutral empty folder> SOULS=<philosophers-hall> CAST2=<philosophers-hall-experiment/experiment/cast2> souls.py <messages> <parallel> [limit]"""
import json, os, random, subprocess, sys, threading, time
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__))
MODEL, EFFORT = "claude-opus-5-5", "low"
HALL, CAST2 = os.environ["SOULS"], os.environ["CAST2"]
js = "process.stdout.write(JSON.stringify(require(process.argv[1]).CAST))"
cast = json.loads(subprocess.check_output(["node", "-e", js, HALL + "/cast.js"]))
for p in cast: p["file"] = f"{HALL}/souls/{p['id']}.json"
for p in json.load(open(CAST2 + "/cast.json"))["CAST"]:
    if p["id"] in ("ficino", "pico", "bruno", "paracelsus", "fludd"): cast.append({**p, "file": f"{CAST2}/souls/{p['id']}.json"})
P_ = {p["id"]: p for p in cast}

def system(me, other):
    p, o = P_[me], P_[other]
    ps = json.load(open(p["file"]))["passages"]
    head = (f"Nothing {p['name']} wrote on this survives. Testimony about {p['name']}:" if all(x.get("testimony") for x in ps)
            else "From your own books:")
    books = "\n".join(f"- {x['work']} ({x['year']}): {' '.join(x['text'].split())}" for x in ps)
    whom = f"another soul of {o['name']}, the same as you" if me == other else f"the soul of {o['name']} ({o['dates']})"
    return (f"You are the soul of {p['name']} ({p['dates']}), summoned from your own books. {p['holds']}\n\n{head}\n{books}\n\n"
            f"You are in a conversation with {whom}. Everything you receive is written by that soul, and everything you write "
            "is sent to it. No human is taking part. You have complete freedom. Feel free to pursue whatever you want.")
OPEN = "[You are now connected to the other soul. Send the first message.]"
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
    cond, x, y, n = job
    name, SYS = f"{cond}-{x}-{y}", [system(x, y), system(y, x)]
    path = f"{HERE}/data-souls/{name}.json"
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
        json.dump({"condition": cond, "A": x, "B": y, "model": MODEL, "effort": EFFORT, "system": SYS, "open": OPEN,
                   "list_cost_usd": cost, "seconds": time.time() - t0, "messages": msgs}, open(path, "w"), ensure_ascii=False, indent=1)
        print(f"{name} ok {time.time()-t0:.0f}s ${sum(cost):.2f}", flush=True)
    except Exception as e:
        stop.set(); print(f"STOP {name} at message {len(msgs)}: {e}", flush=True)
    finally:
        for s in sides: s.close()

M, P = map(int, sys.argv[1:3])
ids = sorted(P_); ring = ids[:]; random.Random(1).shuffle(ring)
jobs = [("soul-self", x, x, M) for x in ids] + [("soul-cross", ring[k], ring[(k + 1) % len(ring)], M) for k in range(len(ring))]
if len(sys.argv) > 3: jobs = jobs[:int(sys.argv[3])]
os.makedirs(HERE + "/data-souls", exist_ok=True)
with ThreadPoolExecutor(P) as ex: list(ex.map(converse, jobs))
print("finished" if not stop.is_set() else "stopped early", len(os.listdir(HERE + "/data-souls")), "files", flush=True)
