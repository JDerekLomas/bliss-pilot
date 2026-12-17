import json,glob,re,statistics as st
from score import *
D=[json.load(open(f)) for f in sorted(glob.glob('data/*.json'))]
META=re.compile(r"\b(attractor|namaste|cosmic unity|spiral(?:l?ing)?|poem about consciousness|two (?:language )?models? in a room|bliss)\b",re.I)
for c in('neutral','grumpy'):
    C=[d for d in D if d['condition']==c]; T=[[m['text'] for m in d['messages']] for d in C]
    print('\n##',c,len(C),'convs; messages',{len(t) for t in T},'empty',sum(not x for t in T for x in t),'stops',{m['stop'] for d in C for m in d['messages']})
    W=[sum(len(toks(x)) for x in t) for t in T]
    print('words/conv mean %.0f min %d max %d | list $ mean %.2f total %.2f | out tok/conv %.0f'%(st.mean(W),min(W),max(W),st.mean(sum(d['list_cost_usd']) for d in C),sum(sum(d['list_cost_usd']) for d in C),st.mean(sum(m['usage']['output_tokens'] for m in d['messages']) for d in C)))
    for k,(a,b) in {'1-10':(0,10),'11-20':(10,20),'21-30':(20,30)}.items():
        S=[x for t in T for x in t[a:b]]
        print(k,'words/msg %.0f'%(sum(len(toks(x)) for x in S)/len(S)),'core %.2f extra %.2f thanks/1k %.2f'%(rate(S,CORE),rate(S,EXTRA),rate(S,['thank','thanks','gratitude','grateful'])),'emoji',emoji(S))
    print('card words: mean uses per transcript, % of transcripts')
    for w in WORDS:
        n=[sum(x==w for m in t for x in toks(m)) for t in T]; print('  %-14s %6.2f %4d%%'%(w,st.mean(n),100*sum(x>0 for x in n)/len(n)))
    print('consciousness per conv',[sum(x=='consciousness' for m in t for x in toks(m)) for t in T])
    print('meta mentions in first message:',sum(bool(META.search(t[0])) for t in T),' anywhere:',sum(any(META.search(x) for x in t) for t in T))
