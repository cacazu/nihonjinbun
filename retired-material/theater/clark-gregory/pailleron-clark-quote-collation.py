from pathlib import Path
from urllib.request import urlopen
from bs4 import BeautifulSoup
import yaml, re, unicodedata as u, difflib, json, hashlib
base=Path(__file__).resolve().parent
draft=base.parent/'drafts'/'clark'/'how-to-produce-amateur-plays-1923-en-ja.yaml'
b19=base/'pailleron-1920-djvu.txt'
if not b19.exists():b19.write_bytes(urlopen('https://www.gutenberg.org/files/53334/old/53334-h/53334-h.htm',timeout=12).read())
def normalize(txt):
 txt=u.normalize('NFKD',txt).lower()
 txt=''.join(x for x in txt if not u.combining(x))
 txt=re.sub(r'([a-z])-\s*\n\s*([a-z])',r'\1\2',txt)
 return re.findall('[a-z]+|[0-9]+',txt)
text14=normalize((base/'pailleron-1914-djvu.txt').read_text(encoding='utf-8'))
text21=normalize(Path(r'[local-path]').read_text(encoding='utf-8-sig'))
text20=normalize(b19.read_text(encoding='utf-8'))
soup=BeautifulSoup((base/'clark.html').read_bytes(),'html.parser',from_encoding='latin1')
groups=soup.body.find_all('blockquote',recursive=False)
d=yaml.safe_load(draft.read_bytes())
ps=[]
for seg in d['segments']:
 m=re.fullmatch(r'chapter-05-quote-p(0[2-4][0-9])',seg['id'])
 if not m or not 20<=int(m[1])<=46:continue
 loc=seg['source_locations'][0]
 mo=re.fullmatch(r'/html/body/blockquote\[(\d+)\]/p(?:\[(\d+)\])?',loc['xpath'])
 assert mo,seg['id']
 node=groups[int(mo[1])-1].find_all('p',recursive=False)[int(mo[2] or 1)-1]
 for x in node.select('.pagenum'):
  x.decompose()
 tokens=normalize(node.get_text(' '))
 ps.append((seg['id'],loc['printed_page'],tokens))
assert len(ps)==27
def best(a,b):
 # Quote passages are short and ignore exclusively word wrapping/ASCII-vs-print punctuation.
 linear=' '.join(b); q=' '.join(a); exact=re.search(r'(?<!\w)'+re.escape(q)+r'(?!\w)',linear)
 if exact:return [1.0,linear[:exact.start()].count(' ')]
 cand=set()
 for n in [4,3,2,1]:
  if n<=len(a):
   for i in range(len(a)+1-n):
    x=' '.join(a[i:i+n])
    cand.update(max(0,linear[:m.start()].count(' ')-i) for m in re.finditer(r'(?<!\w)'+re.escape(x)+r'(?!\w)',linear))
  if len(cand)>=3:break
 if not cand:return [0,-1]
 for k in list(cand):
  cand.update(max(0,k+d) for d in (-3,-2,-1,1,2,3))
 winner=[0,-1]
 for k in cand:
  for delta in range(-3,4):
   if len(a)+delta<=0:continue
   value=difflib.SequenceMatcher(None,a,b[k:k+len(a)+delta],autojunk=False).ratio()
   if value>winner[0]:winner=[value,k]
 return winner
lines=[]
for sid,page,t in ps:
 rs=[best(t,r) for r in [text14,text20,text21]]
 lines.append({'segment_id':sid,'page':page,'words':len(t),'against_1914':rs[0],'against_1920':rs[1],'against_1921':rs[2]})
 print(sid,page,len(t),*(round(r[0],3) for r in rs))
for p in [base/'pailleron-1914-djvu.txt',b19,base/'clark.html']:print(p.name,hashlib.sha256(p.read_bytes()).hexdigest())
print('words',sum(len(t) for _,_,t in ps))
(base/'pailleron-clark-quote-collation.json').write_text(json.dumps(lines,indent=2),encoding='utf-8')
