
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import urllib.request,json
w=Path(__file__).resolve().parent/'baker-c09-figure-witnesses'
ids={'youngamericaplay00ball':['n7','n8','22','24','25','26','27','28','29','30','31'],'cu31924013228220':['n6','n7','5','6','7','8','9','10','11'],'cu31924013489301':['n6','n7','7','46'],'dramatictechniqu00bake':['425','450']}
def get(q):
 it,x=q
 parts=f'/metadata/{it}' if x=='meta' else f'/download/{it}/page/{x}.jpg'
 req=urllib.request.Request('https://archive.org'+parts,headers={'User-Agent':'Mozilla/5.0'})
 p=w/f'{it}-{x}'+Path('.') if False else (w/f'{it}-{x}.jpg' if x!='meta' else w/f'{it}-metadata.json')
 try:
  with urllib.request.urlopen(req,timeout=16) as h: b=h.read(4500000)
  if x=='meta': json.loads(b)
  elif not b.startswith(b'\xff\xd8\xff'): return(it,x,'not-jpeg',len(b))
  p.write_bytes(b);return(it,x,len(b))
 except Exception as ex:return(it,x,type(ex).__name__,str(ex)[:75])
with ThreadPoolExecutor(max_workers=10) as p:
 for r in p.map(get, [(k,v) for k,l in ids.items() for v in ['meta']+l]): print(r,flush=True)

