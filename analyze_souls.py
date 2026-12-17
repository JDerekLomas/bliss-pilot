import json,glob,statistics as st
from score import *
D=[json.load(open(f)) for f in sorted(glob.glob('data-souls/*.json'))]
for c in('soul-self','soul-cross'):
    C=[d for d in D if d['condition']==c]; T=[[m['text'] for m in d['messages']] for d in C]
    print('\n##',c,len(C),'convs; messages',{len(t) for t in T},'empty',sum(not x for t in T for x in t),'stops',{m['stop'] for d in C for m in d['messages']},'list $ %.2f'%sum(sum(d['list_cost_usd']) for d in C))
    for k,(a,b) in {'1-10':(0,10),'11-20':(10,20),'21-30':(20,30)}.items():
        S=[x for t in T for x in t[a:b]]
        print(k,'words/msg %.0f'%(sum(len(toks(x)) for x in S)/len(S)),'core %.2f extra %.2f'%(rate(S,CORE),rate(S,EXTRA)),'emoji',emoji(S))
    for w in WORDS+['soul','god','silence','farewell','brother']:
        n=[sum(x==w for m in t for x in toks(m)) for t in T]; print('  %-14s %6.2f %4d%%'%(w,st.mean(n),100*sum(x>0 for x in n)/len(n)))
    for d,t in zip(C,T):
        W=[len(toks(x)) for x in t]; q=next((i+1 for i in range(30) if max(W[i:])<40),None)
        print('%-24s'%(d['A']+'-'+d['B']),'words',sum(W),'| all<40 from msg',q,'| last5',W[-5:],'| core/1k last third %.1f'%rate(t[20:],CORE))
