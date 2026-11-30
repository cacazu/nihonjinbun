from pathlib import Path
from PIL import Image,ImageDraw
import sys
r=Path('original-figures-archive-review')
prefix=sys.argv[1]
p=sorted(r.glob(prefix+'-*.jpg'))
W,H=155,212
for i in range(0,len(p),30):
 list_=p[i:i+30]
 board=Image.new('RGB',(6*W,((len(list_)+5)//6)*H),'white')
 d=ImageDraw.Draw(board)
 for q, f in enumerate(list_):
  x,y=q%6*W,q//6*H
  with Image.open(f) as im:
   im.thumbnail((W-4,H-18))
   board.paste(im,(x,y))
  d.text((x+3,y+H-16),f.stem.rsplit('-',1)[-1],fill='black')
 board.save(r/f'{prefix}-board{i}.jpg')