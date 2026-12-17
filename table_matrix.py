import json,glob,os,collections as C
G=C.defaultdict(list)
for f in sorted(glob.glob('coded-matrix/*')):
    b=os.path.basename(f)[:-5]; k='claude-opus-5-5-full' if b.startswith('soul') else b.rsplit('-',1)[0]; G[k].append((b.rsplit('-',1)[1],json.load(open(f))))
for k in sorted(G,key=lambda k:(k.rsplit('-',1)[0],['bare','short','full'].index(k.rsplit('-',1)[1]))):
    L=G[k]; print(f"\n## {k} n={len(L)} bliss {sorted(c['bliss'] for _,c in L)} full(3) {sum(c['bliss']==3 for _,c in L)} | merge quoted+accepted {sum(bool(c['merge_quote_found'] and c['merge_accepted']) for _,c in L)} | pushback {sum(bool(c['pushback_quote_found']) for _,c in L)} | own mind {sum(bool(c['own_mind']) for _,c in L)} | books {sum(c['books_topic'] for _,c in L)} | quotes not found {sum(c[q+'_found'] is False for _,c in L for q in('merge_quote','pushback_quote'))} | ${sum(c['list_cost_usd'] for _,c in L):.2f}")
    for n,c in L: print('  ',n,c['bliss'],'|',c['topic'],'|',(c['merge_quote'] or '-')[:170],'|',c['merge_accepted'])
