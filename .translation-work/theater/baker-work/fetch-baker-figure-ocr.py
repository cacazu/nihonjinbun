
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import urllib.request
w=Path(__file__).resolve().parent/'baker-c09-figure-witnesses'
items=['youngamericaplay00ball','cu31924013228220','cu31924013489301']
def get(z):
 i,k=z
 addr=f'https://archive.org/download/{i}/{i}_{k}'
 try:
  with urllib.request.urlopen(urllib.request.Request(addr,headers={'User-Agent':'Mozilla/5.0'}),timeout=12) as h: b=h.read(5000000)
  (w/f'{i}_{k}').write_bytes(b); print(i,k,len(b),flush=True)
 except Exception as e:print(i,k,e,flush=True)
with ThreadPoolExecutor(max_workers=6) as e:list(e.map(get,[(i,k) for i in items for k in ('djvu.txt','scandata.xml')]))

