from pathlib import Path
from urllib.request import Request,urlopen
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from urllib.parse import quote
d=Path('original-figures-archive-review')
u3='https://upload.wikimedia.org/wikipedia/commons/'
u=[
('nlc-early-v5.pdf',u3+'3/3e/'+quote('NLC892-411999028376-148659_閑情偶寄_第5冊.pdf')),
('nlc-jiajuyan-jushi.pdf',u3+'3/32/'+quote('NLC416-09jh002515-23741_一家言居室器玩部.pdf')),
('harvard-jiayan-20.pdf',u3+'c/c2/'+quote('Harvard_drs_51726705_笠翁一家言全集_v.20_笠翁偶集_卷四.pdf'))
]
def get(a):
 n,url=a; f=d/n
 try:
  p=urlopen(Request(url,headers={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/140.0.0.0 Safari/537.36','Accept':'application/pdf,*/*','Referer':'https://commons.wikimedia.org/'}),timeout=32)
  b=p.read();assert b.startswith(b'%PDF-');f.write_bytes(b);print(n,p.status,len(b),sha256(b).hexdigest())
 except Exception as e:print(n,repr(e))
with ThreadPoolExecutor(3) as ex:list(ex.map(get,u))