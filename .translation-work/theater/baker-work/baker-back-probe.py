from pathlib import Path
from urllib.request import urlopen, Request
from urllib.parse import urlencode
from hashlib import sha256
from lxml import html
import json
root=Path('.')
f=root/'theater-drama-36580.source'
print('TEXT SHA256',sha256(f.read_bytes()).hexdigest())
lines=f.read_bytes().decode('latin1').splitlines()
d=html.fromstring((root/'theater-drama-36580.htm').read_bytes())
for title in ('INDEX OF AUTHORS','INDEX OF QUOTATIONS','INDEX OF SUBJECTS'):
 for s in d.xpath('//*[starts-with(name(),"h") and normalize-space(.)=$q]',q=title):
  print(title,s.attrib,s.getparent().tag,s.getprevious().tag,html.tostring(s.getprevious(),encoding='unicode')[:250])
p=[d.xpath('//*[@id=$p]',p=f'Page_{n}') for n in range(521,532)]
for x in p:
 if x:
  e=x[0]
  print(e.get('id'),html.tostring(e.getparent(),encoding='unicode')[:300])
for lab,st,en in [('authors',21209,21427),('quotations',21428,21820),('subjects',21821,22147)]:
 g=[(i,ln) for i,ln in enumerate(lines[st:en],st+1) if ln.strip()]
 print(lab,'indent',sorted({len(ln)-len(ln.lstrip()) for i,ln in g}),len(g),'total; groups',sum(len(ln)-len(ln.lstrip())==2 for i,ln in g))
q={'q':'title:"dramatic technique" AND creator:"baker" AND year:[1919 TO 1922]','fl[]':['identifier','title','publisher','date','contributor','collection'],'rows':50,'output':'json'}
u='https://archive.org/advancedsearch.php?'+urlencode(q,doseq=True)
try:
 r=json.load(urlopen(Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=15))
 print(json.dumps(r['response'],ensure_ascii=False))
except Exception as e: print(str(e))
