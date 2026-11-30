
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import urllib.request,json
w=Path(__file__).resolve().parent
dest=w/'baker-c09-figure-witnesses'
dest.mkdir(exist_ok=True)
keys=[('paper-'+str(p),'https://archive.org/download/dramatictechniqu00bake/page/'+str(p)+'.jpg') for p in [424,434,435,436,437,438,439,440,441,442,443,444,445,446,451,452,453,454]]
keys += [('pg-'+str(p),'https://www.gutenberg.org/files/36580/36580-h/images/img'+str(p)+'.jpg') for p in [444,445,446,448,450,452,454]]
def fetch(z):
 n,url=z
 try:
  f=dest/(n+'.jpg')
  if not f.is_file():
   q=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'})
   with urllib.request.urlopen(q,timeout=18) as m: data=m.read()
   assert data[:2]==b'\xff\xd8', data[:10]
   f.write_bytes(data)
  return n,f.stat().st_size
 except Exception as e:return n,type(e).__name__,str(e)
with ThreadPoolExecutor(max_workers=5) as t:
 for res in t.map(fetch,keys): print(res)

