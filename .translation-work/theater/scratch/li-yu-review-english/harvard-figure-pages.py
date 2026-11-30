from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from urllib.request import Request,urlopen
from PIL import Image,ImageDraw
from hashlib import sha256
import json,sys,io
harvard=json.loads(Path('../li-yu/harvard-full-manifest.json').read_bytes())
pages=harvard['sequences'][0]['canvases']
lo,hi=map(int,sys.argv[1:3]); width=int(sys.argv[3])
base=Path('original-figures-archive-review'); base.mkdir(exist_ok=True)
def get(n):
 c=pages[n-1]; d=c['@id'].split('drs:')[1]; u=f'https://ids.lib.harvard.edu/ids/iiif/{d}/full/{width},/0/default.jpg'
 f=base/f'harvard-{n:03}-w{width}.jpg'
 try:
  if not f.exists():
   b=urlopen(Request(u,headers={'User-Agent':'Mozilla/5.0','Accept':'image/jpeg'}),timeout=16).read()
   assert b.startswith(b'\xff\xd8'); f.write_bytes(b)
  return n,f,u,sha256(f.read_bytes()).hexdigest()
 except Exception as e:return n,None,u,repr(e)
if width<1000: 
 W=180; H=286
 for start in range(lo,hi+1,24):
  end=min(hi,start+23)
  board=Image.new('RGB',(6*W,((end-start)//6+1)*H),'white'); draw=ImageDraw.Draw(board)
  with ThreadPoolExecutor(6) as ex:
   for n,f,url,out in ex.map(get,range(start,end+1)):
    x=(n-start)%6*W;y=(n-start)//6*H
    if f:
     with Image.open(f) as im:
      im.thumbnail((W-2,H-21));board.paste(im,(x,y))
    else: print(n,url,out)
    draw.text((x+2,y+H-16),str(n),fill='black')
  board.save(base/f'harvard-board-{start}-{end}.jpg',quality=90)
else:
 with ThreadPoolExecutor(6) as ex:
  for n,f,url,out in ex.map(get,range(lo,hi+1)):print(n,f,url,out)