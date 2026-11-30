from pathlib import Path
from PIL import Image,ImageDraw
import json
d=Path('original-figures-archive-review/publication-candidates')
data=json.loads((d/'li-harvard-publication-candidates.json').read_bytes())['assets']
W,H=400,297
for k in range(0,len(data),4):
 c=data[k:k+4]
 out=Image.new('RGB',(2*W,H*len(c)),'white');pen=ImageDraw.Draw(out)
 for i,a in enumerate(c):
  cm=a['cadal_comparison']
  f=d/a['file']
  with Image.open(f) as im:
   im.thumbnail((W-12,H-29));out.paste(im,((W-im.width)//2,i*H+10))
  pen.text((14,i*H+H-17),f"{a['id']} Harvard seq {a['sequence']}",fill='black')
  for j,page in enumerate(cm['pdf_pages']):
   n=f'li-v{cm["physical_volume"]}-fig-{page:03}.png' if cm['physical_volume']==5 else f'li-v6-fig-{page:02}.png'
   with Image.open(Path('../li-yu')/n) as im:
    im.thumbnail(((W-16)//len(cm['pdf_pages']),H-29));out.paste(im,(W+6+j*W//len(cm['pdf_pages']),i*H+10))
  pen.text((W+14,i*H+H-17),f"CADAL physical vol {cm['physical_volume']} pdf pp. {cm['pdf_pages']}",fill='black')
 out.save(d/f'comparison-{k:02}.jpg',quality=94)