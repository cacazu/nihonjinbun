import json,pathlib,sys
w=pathlib.Path('.translation-work/theater/baker-work')
base=json.loads((w/'baker-qa-06-07-review-base.json').read_text('utf8'))
a,b=map(int,sys.argv[1:3]); ss=base['segments'][a-1:b]; sd={x['id']:x for x in ss}
changes=[]
for l in sys.stdin:
 l=l.strip()
 if not l: continue
 i,k,o,n,r=l.split('|')
 i='dt-'+i
 k='translation_ja' if k=='ja' else k
 s=sd[i]; assert s[k].count(o)==1,(s[k],o)
 changes.append(dict(id=i,field=k,old=o,new=n,reason_ja=r,codepoint_span_rebase=True))
name=w/f'baker-qa-06-07-{a:04}-{b:04}.json'
name.write_text(json.dumps(dict(base_sha256=base['sha256'],primary_review_positions=[a,b],count=len(ss),first=ss[0]['id'],last=ss[-1]['id'],changes=changes),ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(name,len(ss),len(changes))
