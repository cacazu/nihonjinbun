from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from urllib.request import Request,urlopen
from PIL import Image
import hashlib,json,sys
allpages=json.loads(Path('../li-yu/harvard-full-manifest.json').read_bytes())['sequences'][0]['canvases']
r=Path('original-figures-archive-review')
def get(n):
 c=allpages[n-1]; d=c['@id'].split('drs:')[1]
 u=f'https://ids.lib.harvard.edu/ids/iiif/{d}/full/full/0/default.jpg'
 p=r/f'harvard-full-{n:03}.jpg'
 try:
  if not p.exists():
   v=urlopen(Request(u,headers={'User-Agent':'Mozilla/5.0','Accept':'image/jpeg'}),timeout=15).read()
   assert v.startswith(b'\xff\xd8'); p.write_bytes(v)
  with Image.open(p) as im: assert im.size==(c['width'],c['height']), (im.size,c['width'],c['height'])
  print(n,d,len(p.read_bytes()),c['width'],c['height'],hashlib.sha256(p.read_bytes()).hexdigest(),flush=True)
 except Exception as e: print(n,u,repr(e),flush=True)
with ThreadPoolExecutor(6) as ex:list(ex.map(get,map(int,sys.argv[1:])))