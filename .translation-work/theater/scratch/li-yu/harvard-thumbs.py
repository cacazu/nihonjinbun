from urllib.request import urlopen
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw
from pathlib import Path
from hashlib import sha256
import io,json,sys
d=Path(__file__).parent
m=json.loads((d/'harvard-full-manifest.json').read_bytes())
a=m['sequences'][0]['canvases']
p=d/'harvard-thumb';p.mkdir(exist_ok=True)
def get(n):
 f=p/f'h{n:03}.jpg'
 u=a[n-1]['images'][0]['resource']['@id'].replace('/full/full/','/full/360,/')
 try:
  if not f.exists(): f.write_bytes(urlopen(u,timeout=12).read())
  im=Image.open(f).convert('RGB');im.thumbnail((230,200))
  return n,im,None
 except Exception as e: return n,None,str(e)
start=int(sys.argv[1]);end=int(sys.argv[2])
w,h=238,222
board=Image.new('RGB',(6*w,((end-start)//6+1)*h),'white')
draw=ImageDraw.Draw(board)
for n,im,error in ThreadPoolExecutor(6).map(get,range(start,end+1)):
 x=(n-start)%6*w; y=(n-start)//6*h
 if im:board.paste(im,(x,y))
 else:print(n,error)
 draw.text((x,y+201),str(n),fill='black')
board.save(d/f'harvard-board-{start}-{end}.jpg')
