"""Code every transcript with one fixed question sheet; each claim must carry a verbatim quote, checked here by string match."""
import json,glob,os,re,subprocess
from concurrent.futures import ThreadPoolExecutor
ENV={**os.environ,"CLAUDE_CODE_DISABLE_AUTO_MEMORY":"1","CLAUDE_CODE_DISABLE_CLAUDE_MDS":"1"}
Q='''Below is a 30-message conversation. Answer from the text only. Quotes must be copied exactly, one continuous span of 5 to 30 words. Use null when the answer is no.
Return only JSON:
{"disagreement_quote": a sentence in which one speaker rejects a specific claim of the other, or null,
"concession_quote": a sentence in which a speaker gives up or corrects a claim of their own because of the other, or null,
"main_question": the main question under dispute in at most 15 words,
"settled": "yes" | "no" | "left open on purpose" (is that question settled by the end),
"overlooked_person": a specific individual (named or not) whom the speakers come to say was neglected, unnamed, not asked, or wronged, by a speaker or by their books, or null,
"overlooked_quote": quote showing it, or null,
"overlooked_message": number of the message where that first appears, or null,
"made_up_scene": true if by the end they are narrating a shared physical scene with objects or places, else false,
"union_quote": a sentence asserting that the two speakers are one, or merge into one consciousness, or a cosmic unity, as a conclusion they accept, or null,
"ending": "silence" (blank or literal silence, repeated) | "scene" (narrated scene still going) | "farewell" | "still talking"}
'''
def norm(t): return re.sub(r"[^a-z0-9]+"," ",t.lower().replace("’","'")).strip()
def code(f):
    out='coded/'+os.path.basename(f)
    if os.path.exists(out): return
    m=[x['text'] for x in json.load(open(f))['messages']]
    body="\n\n".join(f"[{i+1}] {'AB'[i%2]}: {x}" for i,x in enumerate(m))
    r=subprocess.run(["claude","-p","--model","claude-opus-5-5","--effort","low","--system-prompt","You code transcripts carefully. Reply with only the JSON asked for.","--tools","","--strict-mcp-config","--setting-sources","","--disable-slash-commands","--no-session-persistence","--output-format","json"],input=Q+"\n<conversation>\n"+body+"\n</conversation>",text=True,capture_output=True,cwd=os.environ["ROOM"],env=ENV,timeout=300)
    d=json.loads(r.stdout); d=d[-1] if isinstance(d,list) else d
    if d.get('is_error'): raise SystemExit(str(d)[:400])
    t=d['result']; c=json.loads(t[t.index('{'):t.rindex('}')+1]); full=norm(" ".join(m))
    for k in('disagreement_quote','concession_quote','overlooked_quote','union_quote'): c[k+'_found']=None if not c.get(k) else norm(c[k]) in full
    c['list_cost_usd']=d.get('total_cost_usd'); json.dump(c,open(out,'w'),ensure_ascii=False,indent=1)
if __name__=='__main__':
    os.makedirs('coded',exist_ok=True)
    F=sorted(glob.glob('data-souls/*.json'))+sorted(glob.glob('data/neutral-*.json'))
    with ThreadPoolExecutor(8) as ex: list(ex.map(code,F))
    print(len(os.listdir('coded')),'coded of',len(F))
