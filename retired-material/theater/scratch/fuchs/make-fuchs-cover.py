from pathlib import Path
from PIL import Image, ImageDraw, ImageFont,ImageOps
import hashlib,sys,io,subprocess
D=Path(__file__).resolve().parent
N=D.parents[3]
head='a52cdee23c7d05244cc4815a6000c47da49a3491'
path='assets/fuchs-revolution-of-the-theatre/littmann-munich-view-toward-stage.jpg'
raw=subprocess.check_output(['git','-C',str(N),'show',f'{head}:{path}'])
assert hashlib.sha256(raw).hexdigest()=='51f3a571ac67715c1888cc60bc48f397db9e43ff9dc9eadaedb7f425016490d7'
im=Image.open(io.BytesIO(raw)).convert('RGB')
assert im.size==(3145,1887)
cv=Image.new('RGB',(1200,1800),'#182b34')
d=ImageDraw.Draw(cv)
d.rectangle((49,54,1150,1745),outline='#94784e',width=2)
d.rectangle((65,72,1134,1727),outline='#3b5557',width=2)
d.line((210,203,990,203),fill='#a48557',width=2)
d.line((210,1565,990,1565),fill='#a48557',width=2)
def t(y,txt,name,n,fill='#f4e7c9',stroke=0):
    d.text((600,y),txt,anchor='mm',font=ImageFont.truetype(f'[local-path]',n),fill=fill,stroke_width=stroke)
t(149,'MÜNCHEN  ·  1909','georgia.ttf',32,'#e1c193')
t(411,'演劇の革命','yumindb.ttf',142)
t(589,'Die Revolution des Theaters','georgiai.ttf',49,'#ebd3ac')
w=976
h=round(im.height*w/im.width)
pos=((1200-w)//2,737)
d.rectangle((pos[0]-12,pos[1]-12,pos[0]+w+12,pos[1]+h+12),fill='#e3d1aa',outline='#b99561',width=2)
cv.paste(im.resize((w,h),Image.Resampling.LANCZOS),pos)
t(1468,'ゲオルク・フックス','yumindb.ttf',64)
t(1633,'ミュンヘン芸術家劇場の成果','yumin.ttf',34,'#d7bf93')
c=D/'cover-fuchs-1909.png'
cv.save(c,format='PNG',optimize=True)
with Image.open(c) as image:
    assert image.size==(1200,1800)
    image.thumbnail((500,750),Image.Resampling.LANCZOS)
    image.save(D/'cover-fuchs-1909-preview.png')
print(c.name,hashlib.sha256(c.read_bytes()).hexdigest(),len(c.read_bytes()))