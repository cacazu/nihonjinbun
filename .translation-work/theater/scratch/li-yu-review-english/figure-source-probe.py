from concurrent.futures import ThreadPoolExecutor
from urllib.request import Request,urlopen
from pathlib import Path
import json
h=json.loads(Path('../li-yu/harvard-full-manifest.json').read_bytes())
c=h['sequences'][0]['canvases']
u=c[406]['images'][0]['resource']['@id']
d=u.split('drs:')[1].split('/')[0]
q=[u.replace('/full/full/','/full/1000,/'),f'https://ids.lib.harvard.edu/ids/view/{d}',f'https://ids.lib.harvard.edu/ids/iiif/{d}/full/1000,/0/default.jpg','https://www.shidianguji.com/zh/book/HY1365/chapter/1kiixg5nd1fz7','https://www.shidianguji.com/zh/book/HY1365/chapter/1klrfjlxyt0y7','https://read.nlc.cn/allSearch/searchDetail?fid=411999028376&indexName=data_892&searchType=all&showType=1']
def get(t):
 i,p=t
 try:
  with urlopen(Request(p,headers={'User-Agent':'Mozilla/5.0','Accept':'*/*'}),timeout=12) as f:
   b=f.read(); ext='jpg' if b.startswith(b'\xff\xd8') else 'html'; Path(f'figure-source-probe-{i}.{ext}').write_bytes(b)
   print(i,f.status,len(b),ext,f.geturl())
 except Exception as e: print(i,p,repr(e))
with ThreadPoolExecutor() as x:list(x.map(get,enumerate(q)))