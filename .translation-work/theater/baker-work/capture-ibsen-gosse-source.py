
from urllib.request import urlopen,Request
from pathlib import Path
from lxml import html
u='https://ibsen.uio.no/BREV_1871-1879ht%7CB18740115EGo.html'
w=Path(__file__).resolve().parent
p=w/'ibsen-18740115-gosse-uio.htm'
with urlopen(Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=18) as r:b=r.read()
p.write_bytes(b)
a=html.fromstring(b.decode('utf8'))
for t in a.xpath('//*[contains(text(),"De mener at mit") or contains(text(),"I det hele taget") or contains(text(),"gudernes tungemål")]'):
 print(a.getroottree().getpath(t),t.tag,t.get('class'),' '.join(t.text_content().split())[:600])

