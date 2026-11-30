from pathlib import Path
from hashlib import sha256
from lxml import html
from collections import Counter
from difflib import SequenceMatcher
import json,re,sys,unicodedata
root=Path('.')
f=root/'theater-drama-36580.source'
b=f.read_bytes()
assert sha256(b).hexdigest()=='c58bf6253b0f390ecf15208ceaf2cb518f0bd04102a8ba7b66db727b5c0907cb'
ss=b.decode('latin1').splitlines()
heads=[('authors',21209,21427,523),('quotations',21428,21820,525),('subjects',21821,22147,529)]
doc=html.fromstring((root/'theater-drama-36580.htm').read_bytes())
def key(t):
 s=unicodedata.normalize('NFKD',t.casefold().replace('æ','ae').replace('œ','oe'))
 return ''.join(c for c in s if c.isalnum())
def edpageurl(n):
 return f'https://archive.org/details/dramatictechniqu00bake/page/{n}/mode/1up'
d={}
for kind,a,z,firstpage in heads:
 heading=ss[a-1]; dochead=doc.xpath('//p[normalize-space(.)=$h]',h=heading)[0]
 plist=dochead.getnext()
 pp=firstpage; hm=[]
 for el in plist.iter():
  mark=el.get('id','')
  if re.fullmatch(r'page\d+',mark):
   pp=int(mark[4:])
  if el.tag=='p':
   if el.xpath('./span[@class="pagenum"]') and not (el.text or '').strip() and not el.xpath('./a[contains(@href, "#page")]'):
    continue
   txt=' '.join(x for x in el.xpath('.//text()[not(ancestor::span[@class="pagenum"])]')).strip()
   if txt:
    hm.append((pp,' '.join(txt.split()),'list1' in str(el.getparent().get('class',''))))
 records=[]; parent=None
 for idx in range(a+1,z+1):
  ln=ss[idx-1].rstrip()
  if not ln.strip(): continue
  ind=len(ln)-len(ln.lstrip())
  assert ind in (2,4),(idx,ln)
  if ind==4 and records and re.search(r'(?:,|(?<!-)-)$',records[-1]['source_text']):
   records[-1]['source_text']+= (' ' if not records[-1]['source_text'].endswith('-') else '')+ln.strip()
   records[-1]['line_end']=idx
  else:
   seq=len(records)+1; rid=f'dt-index-{kind}-{seq:03}'
   child=ind==4
   rs=dict(id=rid,line_start=idx,line_end=idx,source_text=ln.strip(),level=int(child))
   if not child: parent=rid
   elif parent: rs['parent_id']=parent
   records.append(rs)
 sm=SequenceMatcher(None,[key(r['source_text']) for r in records],[key(t) for _,t,_ in hm],autojunk=False)
 last=firstpage
 for tag,a1,z1,a2,z2 in sm.get_opcodes():
  if tag!='equal':
   print(kind,tag,[(r['line_start'],r['source_text']) for r in records[a1:z1]],hm[a2:z2],file=sys.stderr)
  for offset,r in enumerate(records[a1:z1]):
   if z2>a2:
    c=hm[min(a2+offset,z2-1)]
    last=c[0]
   r['index_page']=last
   r['print_url']=edpageurl(last)
 # parse numerical references; do not take years in titles
 for r in records:
  s=r['source_text']
  m=re.search(r'(?<!\d)(\d{1,3}(?:\s*[-–]\s*\d{1,3})?(?:\s*,\s*\d{1,3}(?:\s*[-–]\s*\d{1,3})?)*)\.$',s)
  r['terminal_page_labels']=re.split(r'\s*,\s*',m.group(1)) if m else []
  r['en_label']=s[:m.start()].rstrip().rstrip(',').rstrip() if m else s.removesuffix('.')
  r['label_ends_colon_dash']=r['en_label'].endswith('--')
 d[kind]=dict(section_id=f'dt-index-{kind}-section',heading_id=f'dt-index-{kind}-heading',heading_en=heading,line_start=a,line_end=z,index_page=firstpage,rows=records)
 cov={i for r in records for i in range(r['line_start'],r['line_end']+1)}
 assert cov=={i for i in range(a+1,z+1) if ss[i-1].strip()}
 print(kind,len(records),Counter((r['index_page'],r['level']) for r in records),file=sys.stderr)
if len(sys.argv)>1:
 k=sys.argv[1]
 for n,r in enumerate(d[k]['rows'],1):
  print(f"{n:03} {r['index_page']} {r['level']} {r['en_label']}"+('  <'+','.join(r['terminal_page_labels'])+'>' if r['terminal_page_labels'] else ''))
else:
 Path('baker-back-base.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')