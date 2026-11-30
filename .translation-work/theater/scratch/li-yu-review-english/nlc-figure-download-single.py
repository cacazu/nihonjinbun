from pathlib import Path
from urllib.request import Request,urlopen
from hashlib import sha256
u='https://upload.wikimedia.org/wikipedia/commons/9/9f/NLC892-411999028376-148710_%E9%96%91%E6%83%85%E5%81%B6%E5%AF%84_%E7%AC%AC7%E5%86%8A.pdf'
h={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/140.0.0.0 Safari/537.36','Accept':'application/pdf,*/*','Referer':'https://commons.wikimedia.org/'}
with urlopen(Request(u,headers=h), timeout=32) as f:
 b=f.read(); assert len(b)==18439393 and b.startswith(b'%PDF-'),(len(b),f.status)
 p=Path('original-figures-archive-review/nlc-early-v7.pdf'); p.write_bytes(b)
 print(f.status,len(b),sha256(b).hexdigest())