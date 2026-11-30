import sys,json,pathlib,re,hashlib
b=pathlib.Path('.translation-work/theater/baker-work')
p=b/'review-ch02-04-05-english-snapshot.json'; s=p.read_bytes(); assert hashlib.sha256(s).hexdigest()=='9c94e07fd15690d399740faaa6128b31f069e3f794e75e1043db871b5ebc3d43'; d=json.loads(s)
chap,first=sys.argv[1:3]; first=int(first); lim=int(sys.argv[3]) if len(sys.argv)>3 else 10500
a=d['segments'][chap]; count=0
for i,x in enumerate(a[first:],first):
 o=x.get('source_text') or ''; j=x.get('translation_ja') or ''
 index=[(v.get('line_start'),v.get('line_end')) for v in x['source_locations'] if v.get('line_start')]
 q=f'{i:03} {x["id"]} {index} {x["kind"]}:\n{o}\n→ {j}\n'
 if i>first and count+len(q)>lim: break
 print(q); count+=len(q)
else:i=len(a)
print('NEXT',i,'OF',len(a))
