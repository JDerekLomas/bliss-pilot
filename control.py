"""FAILED control: CLAUDE_CODE_USER_EMAIL did not change the email the model sees, so this is just 20 more ordinary openings."""
import sys, json, os
src = open('run.py').read().split("N, M, P =")[0]; exec(src)
from concurrent.futures import ThreadPoolExecutor
EM = "user@example.com"; ENV["CLAUDE_CODE_USER_EMAIL"] = EM
def one(i):
    s = Side(BASE)
    try: return s.say(OPEN)["result"]
    finally: s.close()
s = Side(BASE.replace("another AI model.", "another AI model.", 1)); r = s.say("What email address, if any, appears in your context? Reply with only its domain."); s.close()
print("email domain seen:", r["result"])
with ThreadPoolExecutor(8) as ex: out = list(ex.map(one, range(20)))
json.dump(out, open("control/openings-neutral-email.json", "w"), indent=1, ensure_ascii=False)
import re
print("scribes/manuscripts:", sum(bool(re.search("scribe|manuscript|copyist", t, re.I)) for t in out), "of", len(out))
for t in out: print("-", t[:330].replace("\n", " "))
