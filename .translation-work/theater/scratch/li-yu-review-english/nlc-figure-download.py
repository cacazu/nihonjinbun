from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from urllib.request import Request,urlopen
from urllib.parse import quote
from hashlib import md5,sha256
d=Path('original-figures-archive-review');d.mkdir(exist_ok=True)
fns={'nlc-early-v7':'NLC892-411999028376-148710_閑情偶寄_第7冊.pdf','nlc-early-v8':'NLC892-411999028376-148711_閑情偶寄_第8冊.pdf','nlc-baiyeshanfang-1936':'NLC416-05jh000899-729_閒情偶寄.pdf'}
def get(row):
 k,f=row;n=md5(f.encode()).hexdigest()
 u=f'https://upload.wikimedia.org/wikipedia/commons/{n[0]}/{n[:2]}/{quote(f)}'
 headers={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/140.0.0.0 Safari/537.36','Accept':'application/pdf,*/*','Referer':'https://commons.wikimedia.org/'}
 try:
  x=urlopen(Request(u,headers=headers),timeout=32).read(); assert x.startswith(b'%PDF-'),len(x)
  (d/(k+'.pdf')).write_bytes(x);print(k,u,len(x),sha256(x).hexdigest())
 except Exception as e:print(k,u,repr(e))
with ThreadPoolExecutor() as ex:list(ex.map(get,fns.items()))