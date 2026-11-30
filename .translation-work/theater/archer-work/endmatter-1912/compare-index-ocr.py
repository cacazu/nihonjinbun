from pathlib import Path
from hashlib import sha256
from collections import defaultdict,Counter
from lxml import etree
import re,json,difflib,unicodedata
p=Path.cwd(); data=json.loads((p/'archer-endmatter-cornell-1912.json').read_bytes())
doc=etree.parse(str(p.parent/'cu31924026078448_djvu.xml'))
objects=doc.xpath('//OBJECT')
def fold(s):
 return re.sub('[^a-z ]+','', ''.join(c for c in unicodedata.normalize('NFKD',s.casefold()) if not unicodedata.combining(c))).strip()
def score(a,b):
 return difflib.SequenceMatcher(None,a,b,autojunk=False).ratio()

diff=[]
for pn in range(317,323):
 entries=[s for s in data['segments'] if s['kind']=='index_entry' and int(s['source_locations'][0]['printed_page'])==pn]
 page=objects[pn+13]
 rows=[[],[]]
 for ln in page.xpath('.//LINE'):
  words=ln.xpath('WORD')
  if not words:continue
  co=[list(map(int,w.get('coords').split(',')[:3])) for w in words]
  first=max(co[0][0],co[min(1,len(co)-1)][0]-70)
  bottom=co[0][1]
  col=int(first>=650)
  s=' '.join(w.text for w in words if w.text)
  m=re.fullmatch(r'(?:[A-Z]|[0-9]{3}|INDEX|INDEX(?: [0-9]{3})?|[0-9]{3} INDEX|THE END)',s.strip())
  if m or re.match(r'PRINTED BY ',s) or not s.strip():continue
  rows[col].append((bottom,s))
 allrows=[(col,y,s) for col,rr in enumerate(rows) for y,s in sorted(rr)]
 pos=-1; matches=[]
 for e in entries:
  label=data['index_items'][e['id']]['original_label']
  a=fold(label)
  best=[]
  for i in range(max(0,pos+1),min(len(allrows),pos+8)):
   t=allrows[i][2]
   trial=[fold(t),fold(t+', '+allrows[i+1][2]) if i+1<len(allrows) else '']
   v=max(score(a,c[:len(a)]) for c in trial)
   if v>.97:
    best=[(v,i)];break
   best.append((v,i))
  if not best:
   print('Missing',pn,e['id'],label,pos)
   continue
  v,i=max(best)
  if v<.6:
   print('Low confidence',pn,e['id'],label,v,i,allrows[i][2])
  matches.append((i,e,v))
  pos=i
 for j,(start,e,v) in enumerate(matches):
  end=matches[j+1][0] if j+1<len(matches) else len(allrows)
  t=' '.join(s for col,y,s in allrows[start:end])
  nums=list(map(int,re.findall(r'\b[0-9]{1,3}\b',t)))
  expected=[p for part in data['printed_page_references'][e['id']] for p in map(int,re.split('[–-]',part['label']))]
  if nums!=expected:
    diff.append((pn,e['id'],data['index_items'][e['id']]['original_label'],expected,nums,t))
 print(pn,'rows',len(allrows),'localized_entries',len(matches),'expected',len(entries))
print('disagreements',len(diff))
(p/'archer-index-ocr-review-diff.txt').write_text('\n'.join(str(x) for x in diff)+'\n',encoding='utf8')
for x in diff: print(x)
