from pathlib import Path
import re,json,sys
import yaml
from difflib import SequenceMatcher
from lxml import html
from gregory_more import multiline
doc=yaml.safe_load(Path('../drafts/gregory/our-irish-theatre-1913-en-ja.yaml').read_bytes())
pg={int(k):v for k,v in json.loads(Path('gregory-1913-plates/same-edition-print-pages-ocr.json').read_bytes()).items()}
review=['chapter-07','section-binding','appendix-02','appendix-03','appendix-04','appendix-05']
d=[x for x in doc['segments'] if x['section_id'] in review]
source=Path('gregory.html').read_bytes(); m=html.fromstring(source); main,=m.xpath('//section[@id="main"]')
nodes=[x for x in main if isinstance(x.tag,str)]
header=r'^(?:\d+ Our Irish Theatre|"The Playboy".*?\d+|Appendix .{1,4}\s+\d+|The Binding\s+\d+)\b'
def tokenize(t):
 t=t.replace('’',"'").replace('‘',"'").replace('æ','ae').replace('Æ','Ae')
 t=re.sub(r'(?<=\w)[-¬]\s*[\r\n]+\s*(?=\w)','',t)
 t=re.sub(r'(?<=\w)-\s+(?=\w)','',t)
 return re.findall(r"[^\W_]+(?:'[^\W_]+)*",t.lower())
actual=[]
for x in d:
 l=x['source_locations'][0]
 xpa=l.get('xpath')
 if xpa:
  n,=m.xpath(xpa)
  v=multiline(n,blank=x['kind']=='verse')
  assert x['source_text']==v,(x['id'],x['source_text'],v)
 if not x['source_text']: continue
 en=x['source_text']; u=int(l['printed_page']); v=int(l.get('printed_page_end',u))
 p='\n'.join(re.sub(header,'',pg[z],flags=re.I) for z in range(u+22,v+23))
 a=tokenize(en);b=tokenize(p)
 if not a:continue
 matcher=SequenceMatcher(None,a,b,autojunk=False); first,last=next((h for h in matcher.get_matching_blocks() if h.size),None),None
 score=sum(q.size for q in matcher.get_matching_blocks())/len(a)
 edits=[]
 for tag,i,j,k,e in matcher.get_opcodes():
  if tag=='equal' or (tag=='insert' and i in (0,len(a))):continue
  edits.append(dict(type=tag,x=' '.join(a[i:j]),y=' '.join(b[k:e]),lo=i,hi=j))
 actual.append(dict(id=x['id'],page=u,pdf_page=u+22,page_end=v,source_tokens=len(a),score=score,edits=edits))
out=Path('gregory-1913-plates/ocr-same-edition-review-7-appendices-2-5.json')
out.write_text(json.dumps(actual,ensure_ascii=False,indent=2),encoding='utf-8')
print('segments',len(d),'ocr comparisons',len(actual),'below .90',len([x for x in actual if x['score']<.9]))
for x in actual:
 e=[f"{p['x']}->{p['y']}" for p in x['edits'] if p['x'] and len(p['y'])<180]
 if x['source_tokens']>=15 and (x['score']<=.91 or e and any(re.search(r"\d|not|never|no |miss|mans|years|since",t) for t in e)):
  print(x['id'],x['page'],x['page_end'],round(x['score'],2),'|'.join(e))
