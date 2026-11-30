from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from urllib.request import Request,urlopen
from hashlib import sha256
from lxml import html
import re,json
slug='die-revolution-des-theaters'
host='https://nihonjinbun.com'
url=f'{host}/books/{slug}/'
root=Path('docs/books')/slug
def retrieve(u):
 with urlopen(Request(u,headers={'User-Agent':'Mozilla/5.0','Cache-Control':'no-cache'}),timeout=28) as r:
  assert r.status==200 and r.geturl().startswith(host+'/'),(u,r.status,r.geturl())
  return r.read(),r.headers.get('Content-Type','')
b,typ=retrieve(url)
b_source,n=re.subn(rb'  <script type="module" src="https://static\.cloudflareinsights\.com/beacon\.min\.js/[^"\r\n]+"[^\r\n]*></script>\r?\n</body>',b'  </body>',b.replace(b'\r\n',b'\n'))
assert n in (0,1) and b_source==(root/'index.html').read_bytes().replace(b'\r\n',b'\n')
d=html.fromstring(b)
assert len(d.xpath('//*[@data-yaml-unit]'))==575
assert b'a52cdee23c7d05244cc4815a6000c47da49a3491' in b
assert d.xpath('//link[@rel="canonical"]/@href')==[url]
imgs=[p for p in root.rglob('*') if p.suffix in ('.jpg','.png')]
def image(p):
 blob,kind=retrieve(url+p.relative_to(root).as_posix())
 assert kind.startswith('image/') and sha256(blob).digest()==sha256(p.read_bytes()).digest(),(p,kind)
 return len(blob)
with ThreadPoolExecutor(max_workers=4) as pool:
 sz=sum(pool.map(image,imgs))
assert len(imgs)==18
top,_=retrieve(host+'/')
assert f'/books/{slug}/'.encode() in top
books,_=retrieve(host+'/books/books.json')
assert slug in str(json.loads(books))
print('LIVE HTTP 200: HTML exactly equals local except for Cloudflare beacon:', n, '; 575 units, fixed provenance and canonical. All 17 original images plus cover SHA256 match,',sz,'B; top and books.json include work.')