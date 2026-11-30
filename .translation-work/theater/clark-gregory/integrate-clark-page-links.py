from pathlib import Path
from hashlib import sha256
from collections import defaultdict,Counter
import re,sys,copy,json
import yaml
from lxml import html
base=Path(__file__).resolve().parents[1]
root=base/'drafts'/'clark'; work=base/'clark-gregory'; p=next(root.glob('*.yaml'))
ob=p.read_bytes()
assert sha256(ob).hexdigest()=='c44e27cbbb5ee9827df1a55b8253505def58ee95534eb4abafefda20a44a8451'
doc=yaml.safe_load(ob)
sid={s['id']:s for s in doc['segments']}
changes={'index-s053':('遠い国の姫君','遠くの姫君'),'index-s099':('演劇における近代運動','演劇の近代運動'),'index-s177':('今日の演劇','今日の劇場'),'chapter-10-s018':('フォルミオ','ポルミオ'),'index-s024':('セルデン・チェイニー','シェルドン・チェイニー（索引原文は Seldon）'),'index-s014':('ボックス・セット','箱型装置（箱型セット／ボックス・セット）'),'index-s149':('ボックス・セット','箱型装置（箱型セット／ボックス・セット）')}
for i,(a,b) in changes.items():
 s=sid[i]; assert s['translation_ja'].count(a)==1
 s['translation_ja']=s['translation_ja'].replace(a,b)
meta=doc['metadata']['reader_notes_ja']
j=next(i for i,s in enumerate(meta) if '舞台化粧を紹介した記述' in s)
meta[j]+=' 顔立ちから人物像を読み取る記述も当時の舞台上の見方であり、科学的な性格判断ではありません。'
carter_pdf='https://archive.org/download/playsforamateur00clapgoog/playsforamateur00clapgoog.pdf#page=7'
f='carter-drama-league-1915'
next(s for s in doc['sources'] if s['id']==f)['description_ja']='原冊で表紙/刊記（PDF 5、シカゴ1915年）、委員署名（PDF 6、Allen J. Carter / Evanston, Ill.）、小論の原刊3～4頁（PDF 7～8）と付録Iを画像・原文で照合。現行法の解説ではない。'
for s in doc['segments']:
 for loc in s.get('source_locations',[]):
  if loc['source_id']==f:
   loc.update(pdf_page=7,pdf_page_end=8,url=carter_pdf)
doc['provenance']['appendix_contributors']['carter']=carter_pdf
doc['provenance']['proper_names_review_evidence']={'Phormio':'https://ci.nii.ac.jp/ncid/BN00289654'}
primary=doc['sources'][0]['id']
pgurl=doc['sources'][0]['url']
fixed=(work/'clark.html').read_bytes()
assert sha256(fixed).hexdigest()==doc['sources'][0]['sha256']
orig=html.fromstring(fixed.decode('latin1'))
src_sections={'contents','illustrations','index'}
citation_figure={'fp':'figure-frontispiece-image','8':'plate-8','18':'plate-18','22':'plate-22','48':'plate-48','74':'import-figure-ill06','76':'import-figure-ill07','80':'import-figure-ill08','90':'import-figure-ill09','106':'import-figure-ill10'}
figure_ids={f['id'] for f in doc['figures']}
assert set(citation_figure.values())<=figure_ids
by_page=defaultdict(list);through=defaultdict(list)
for a in doc['segments']:
 if a['section_id'] in src_sections or a['kind'] in {'figure_text','note_body','index_entry'} or not a['translation_ja']: continue
 for loc in a['source_locations']:
  if loc['source_id']!=primary:continue
  begin=loc.get('printed_page'); end=loc.get('printed_page_end')
  if begin: by_page[begin].append(a['id'])
  if (begin or '').isdigit() and (end or '').isdigit():
   for n in range(int(begin)+1,int(end)+1):through[str(n)].append(a['id'])
units_by_order={a['id']:i for i,a in enumerate(doc['segments'])}
def segment_for_page(p):
 if p=='139':return 'index-heading'
 # If the printed folio marker is inside an earlier paragraph, use that existing start.
 if through.get(p):return min(through[p]+by_page.get(p,[]),key=units_by_order.__getitem__)
 assert by_page[p],p
 return by_page[p][0]
# Reconstruct original exact text and link offsets from the printed numeric tails, excluding Pg markers.
def extract(a):
 buf=[]
 m={}
 def descend(n):
  prefix=''.join(buf)
  if n.tag=='a' and n.get('href','').startswith(('#page','#ill')):
   ident=len(m)
   b='\uFFF0'+str(ident)+'\uFFF1'; e='\uFFF2'+str(ident)+'\uFFF3'
   assert b not in prefix and e not in prefix
   m[ident]=(n.get('href'),n.text_content().strip())
   buf.append(b)
  else: ident=None
  if n.text:buf.append(n.text)
  for child in n:
   descend(child)
   if child.tail:buf.append(child.tail)
  if ident is not None:buf.append(e)
 descend(a)
 text=' '.join(''.join(buf).split())
 spans=[]
 for i,(href,t) in m.items():
  b='\uFFF0'+str(i)+'\uFFF1'; e='\uFFF2'+str(i)+'\uFFF3'
  lo=text.index(b); text=text.replace(b,'',1)
  end=text.index(e,lo); text=text.replace(e,'',1)
  assert text[lo:end]==t,(href,t,text[lo:end])
  spans.append((href,t,lo,end))
 return text,spans
check=Counter()
rows=[]
for s in doc['segments']:
 section=s['section_id']
 if section not in src_sections:continue
 loc=s['source_locations'][0]
 xs=orig.xpath(loc['xpath'])
 assert len(xs)==1
 e=copy.deepcopy(xs[0])
 for marker in e.xpath('.//*[contains(concat(" ", normalize-space(@class), " "), " pagenum ")]'):
  marker.drop_tree()
 source,m=extract(e)
 if not m: continue
 assert source==s['source_text'],(s['id'],source,s['source_text'])
 jp=s['translation_ja']; after=jp.rfind('\u3000')+1
 assert after>0,(s['id'],jp)
 cursor=after
 for num,(frag,l,lo,hi) in enumerate(m,1):
  assert len(orig.xpath('//*[@id=$identifier]',identifier=frag[1:]))==1,(s['id'],frag)
  figure=frag.startswith('#ill')
  printed=frag[4:] if figure else frag[5:]
  if figure:
   to={'type':'figure','id':citation_figure[printed]}
  else:
   to={'type':'segment','id':segment_for_page(printed)}
  term='口絵' if l=='Frontispiece' else l
  found=re.search(r'(?<![0-9])'+re.escape(term)+r'(?![0-9])',jp[cursor:])
  assert found is not None,(s['id'],term,jp[cursor:])
  start=cursor+found.start();end=cursor+found.end()
  cursor=end
  body=dict(id=f'clark-link-{s["id"]}-{num:02d}',kind='figure' if figure else ('index' if section=='index' else 'cross_reference'),origin='source',status='verified',label=term,to=to,evidence=[dict(source_id=primary,precision='block',xpath=loc['xpath'],anchor=frag[1:],url=pgurl+frag)])
  body['from']={'segment_id':s['id'],'source_span':{'start':lo,'end':hi,'exact':l},'translation_span':{'start':start,'end':end,'exact':term}}
  if not figure and printed=='82':
   body['description_ja']='原刊82頁は段落の途中から始まるため、当該段落の開始位置を指す。'
  if s['id'] in {'index-s114','index-s118','index-s152'}:
   body['description_ja']='1923年版電子化の原文表示とリンクを保持。先行1920・1921年冊子の頁数字との差異は書誌で注記。'
  doc['references'].append(body)
  rows.append(dict(id=body['id'],source_href=frag,source_text=l,ja=term,target=to))
  check[section]+=1
assert check=={'contents':14,'illustrations':10,'index':344},check
assert len({r['id'] for r in doc['references']})==len(doc['references'])==412
doc['provenance']['printed_references_review']=dict(raw_anchor_count=dict(check),source='1923年版電子本文の出典リンクを逐語的な頁・図版リンクとして復元。先行冊子と異なる3件は省略・黙訂せず、1923年冊子の読取留保を残す。範囲の始点だけが原典でリンクされる例では表示範囲を保持して始点をリンクする。')
class Dumper(yaml.SafeDumper):
 def ignore_aliases(self,d):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
def scalar(dr,s):return dr.represent_scalar('tag:yaml.org,2002:str', s,style='|' if '\n' in s and not any(l.endswith(' ') for l in s.splitlines()) else '"')
Dumper.add_representer(str,scalar)
rv=yaml.dump(doc,Dumper=Dumper,allow_unicode=True,sort_keys=False,width=168).encode('utf-8')
assert yaml.safe_load(rv)==doc
sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')))
from translation_yaml import validate_document
issues=validate_document(doc,root)
if issues: raise ValueError('\n'.join(issues))
assert p.read_bytes()==ob
t=p.with_suffix('.yaml.new');t.write_bytes(rv);t.replace(p)
(work/'clark-original-link-audit.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print('added',len(rows),dict(check),'refs',len(doc['references']),'fixes',list(changes),'sha',sha256(p.read_bytes()).hexdigest())
