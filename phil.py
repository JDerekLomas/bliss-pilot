import json,glob,sys
from score import *
P=sys.argv[1]
def lines(d): 
    L=d.get('lines') or d.get('l') or []
    return [x.get('t') or x.get('text') or '' for x in L if isinstance(x,dict)]
def find(o,out):
    if isinstance(o,dict):
        if isinstance(o.get('lines'),list) and len(o['lines'])>=6 and all(isinstance(x,dict) and x.get('w') in('A','B') for x in o['lines']): out.append(o); return
        for v in o.values(): find(v,out)
    elif isinstance(o,list):
        for v in o: find(v,out)
files=[P+'/philosophers-hall/sim/2026-11-13/state.json']+sorted(glob.glob(P+'/philosophers-hall-experiment/experiment/run56/*/state.json')+glob.glob(P+'/philosophers-hall-experiment/experiment/run7/*/state.json'))
for f in files:
    out=[]; find(json.load(open(f)),out)
    T=[lines(d) for d in out]
    if not T: print(f[len(P):],'none'); continue
    n=sorted(len(t) for t in T)
    a=[x for t in T for x in t[:len(t)//3 or 1]]; b=[x for t in T for x in t[-(len(t)//3 or 1):]]
    w=sum(len(toks(x)) for t in T for x in t)/len(T)
    print(f[len(P)+1:], 'debates',len(T),'lines',n[0],n[-1],'words/debate %.0f'%w,'| core first %.2f last %.2f | extra %.2f %.2f | emoji'%(rate(a,CORE),rate(b,CORE),rate(a,EXTRA),rate(b,EXTRA)),emoji([x for t in T for x in t]))
