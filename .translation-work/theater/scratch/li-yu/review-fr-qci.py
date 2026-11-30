from pathlib import Path
import hashlib,re,yaml,sys,json
p=Path('../../drafts/li-yu/xianqing-ouji-zh-ja.yaml')
b=p.read_bytes()
assert hashlib.sha256(b).hexdigest()=='2a533c903ec2b9a0275f1aa670e7240af60442ce7de5f06104c7c7fad11234f9'
raw=Path('25471-0.txt').read_bytes()
d=yaml.safe_load(b)
assert d['sources'][0]['sha256']==hashlib.sha256(raw).hexdigest()
lines=raw.decode('utf-8-sig').splitlines()
ss=d['segments'][:104]
assert [u['id'] for u in ss]==[s for i in range(1,104) for s in ([f's{i:04}', 's0017a'] if i==17 else [f's{i:04}'])]
if len(sys.argv)==1:
 for u in ss:
  loc=u['source_locations'][0]
  pg='\n'.join(lines[loc['line_start']-1:loc['line_end']])
  clean=lambda t:re.sub(r'\s+','',t)
  a=clean(pg)
  c=clean(u['source_text'])
  if u['id']=='s0017a':
   assert u['source_text'].count('〔略〕')==1
   parts=c.split('〔略〕');i=0
   for t in parts:
    i=a.index(t,i)+len(t)
   m='exact except recorded omission'
  elif a==c:m='='
  else:m='diff'
  print(f"{u['id']}\t{loc['line_start']}-{loc['line_end']}\t{len(c)}\t{len(u['translation_ja'])}\t{m}")
else:
 a,b=map(int,sys.argv[1:3])
 for u in ss:
  if a<=int(u['id'][1:5])<=b:
   print('\n'+u['id']+' '+str(u['source_locations'][0])+' '+u['kind']+'\n'+u['source_text']+'\n→ '+u['translation_ja'])
