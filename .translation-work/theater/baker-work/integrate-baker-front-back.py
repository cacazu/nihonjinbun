
from pathlib import Path
from hashlib import sha256
from collections import defaultdict
import re,sys,json,yaml
w=Path(__file__).resolve().parent
p=w.parent/'drafts/baker/dramatic-technique-en-ja.yaml'
ob=p.read_bytes(); oldsha=sha256(ob).hexdigest()
assert oldsha=='585318dd7494913ad34c47d4b668f831cd0b03925dc385f4494913c592b7ce2e'
d=yaml.safe_load(ob); assert len(d['segments'])==3691
sid='pg-36580-2011';bid='houghton-mifflin-1919'
j=lambda n:json.loads((w/n).read_text(encoding='utf8'))
pg=lambda n:json.loads((w/n).read_text(encoding='utf8'))
def span(s,word,start=0):
 a=s.index(word,start);return dict(start=a,end=a+len(word),exact=word)
def printloc(pg=None,url=None,scan=None):
 x=dict(source_id=bid,precision='page')
 if pg is not None:x['printed_page']=str(pg)
 if url is not None:x['url']=url
 return x
def ln(a,b):return dict(source_id=sid,precision='line',line_start=a,line_end=b)
def seg(i,s,k,e,j,l):
 return dict(id=i,section_id=s,kind=k,origin='source',source_text=e,source_languages=['en'],source_locations=l,translation_ja=j,translation_status='draft')
def sec(i,h,k='section',label=None):
 x=dict(id=i,parent_id=None,kind=k,origin='source',heading_segment_ids=[h])
 if label:x['label_ja']=label
 return x
front=j('baker-front-1919-corrections-and-contents.json')
assert sha256((w/'baker-front-1919-corrections-and-contents.json').read_bytes()).hexdigest()=='a61d8716edce957301f6ded58723ba76acacf33692b542642e6a7698f99a79a6'
oldtitle={z['id']:z for z in d['segments'] if z['section_id']=='dt-title'}
tit=[]
for q in front['title_recto_and_verso_in_order']:
 i=q['id']; old=oldtitle.get(i); preferred=q['preferred_source_location']
 loc=printloc(url=preferred['url'])
 v=seg(i,q['section_id'],old['kind'] if old else 'paragraph',q['source_text'],q['translation_ja'],[loc])
 tit.append(v)
d['segments']=[*tit,*[z for z in d['segments'] if z['section_id']!='dt-title']]
d['provenance']['first_printing_front_matter']=dict(authority=front['authority'],printed_witness=front['front_witnesses'],discarded_later_printing_title=[dict(segment_id=k,pg_reading=v['source_text'],pg_locations=v['source_locations']) for k,v in oldtitle.items() if v['source_text']!=next(z['source_text'] for z in tit if z['id']==k)])
bodytitle=next(z for z in d['segments'] if z['id']=='dt-half-title-main')
bodytitle['source_locations'].insert(0,printloc(1,'https://archive.org/details/dramatictechniqu00bake/page/1/mode/1up'))
d['sections'].insert(next(i for i,x in enumerate(d['sections']) if x['id']=='dt-half-title'),sec('dt-contents','dt-contents-heading',label='原刊目次'))
toc=[]; allrefs=[]
for z in front['contents']:
 i=z['id']
 v=seg(i,'dt-contents','heading' if z['kind']=='heading' else 'list_item',z['source_text'],z['translation_ja'],[printloc(url=front['contents_location']['url']),ln(z['line_start'],z['line_end'])])
 toc.append(v)
 if target:=z.get('target_id'):
  n=str(z['printed_original_page'])
  f=dict(segment_id=i,source_span=span(z['source_text'],n,z['source_text'].rfind(n)),translation_span=span(z['translation_ja'],n+'頁'))
  allrefs.append(dict(id=i+'-printed-page',kind='index',origin='source',status='verified',label='原刊 '+n+'頁',**{'from':f,'to':dict(type='segment',id=target)}))
k=next(i for i,x in enumerate(d['segments']) if x['id']=='dt-half-title-main')
d['segments'][k:k]=toc
indexes=[]
indexmeta={}; note_detail={}; covered=0
title_norm={'dt-index-quotations-007':('集合住宅の最上階で','長屋の最上階で'),'dt-index-quotations-052':('盲人の目','見えない者の目'),'dt-index-quotations-161':('マレトロワ殿の扉','マレトロワ卿の扉')}
for name in ('authors','quotations','subjects'):
 file=f'baker-back-{name}.json'; z=j(file)
 sk,h=z['section_id'],z['heading_id']
 d['sections'].append(sec(sk,h,label=z['heading_ja']))
 indexes.append(seg(h,sk,'heading',z['heading_en'],z['heading_ja'],[printloc(z['index_page'],z['print_url']),z['source_location']]))
 for row in z['rows']:
  i=row['id']; a=row['translation_ja']; b=row.get('primary_source_text') or row['source_text']
  assert i.startswith(f'dt-index-{name}-')
  if i in title_norm:
   aa,bb=title_norm[i]; assert aa in a,(i,aa);a=a.replace(aa,bb)
  v=seg(i,sk,'index_entry',b,a,[printloc(row['index_page'],row['print_url']),ln(row['line_start'],row['line_end'])])
  if row.get('level'):
   v['annotations']=[dict(side='translation',kind='indent',columns=row['level'],span=span(a,a))]
  indexes.append(v)
  if row.get('parent_id') or row.get('editorial_note_ja'):
   note_detail[i]={k:row[k] for k in ('parent_id','editorial_note_ja','editorial_evidence_url') if k in row}
  inset=row.get('editorial_note_ja')
  if inset:
   if inset not in v['translation_ja']:
    v['translation_ja']+='〔編注：'+inset+'〕'
  last_ja=0; last_en=0
  for rid,ref in enumerate(row['page_references'],1):
   rn=ref['label_ja']; er=ref['label_original']
   jspan=span(a,rn,last_ja); last_ja=jspan['end']
   f=dict(segment_id=i,translation_span=jspan)
   if er in b[last_en:]:
    es=span(b,er,last_en); f['source_span']=es;last_en=es['end']
   rt=ref['start_target']
   tt=dict(type='segment',id=rt['target_segment_id'])
   if er not in b and er.replace('-','–') in b:
    es=span(b,er.replace('-','–'),last_en);f['source_span']=es;last_en=es['end']
   allrefs.append(dict(id=i+f'-page-{rid:02}',kind='index',origin='source',status='verified',label='原刊 '+rn,
     **{'from':f,'to':tt}))
   if ref.get('end_target'):
    end=ref['end_target']
    note_detail.setdefault(i,{})[f'printed_range_end_{rid:02}']=end
   covered+=1
 indexmeta[name]=dict(entries=len(z['rows']),pg_span=[z['line_start'],z['line_end']],sha256=sha256((w/file).read_bytes()).hexdigest())
assert len(indexes)==506 and covered==684 and len(allrefs)==695
d['segments']+=indexes
ads=j('baker-back-advertisements.json')
assert len(ads)==43
for q in ads:
 i,s=q['id'],q['section_id']
 if q['kind']=='heading':
  d['sections'].append(sec(s,i,label='版元広告：'+q['section_label_ja']))
 v=seg(i,s,q['kind'],q['source_text'],q['translation_ja'],[printloc(url=q['url'])])
 v['attributions']=[dict(voice='quoted_person',name_ja='ホートン・ミフリン社',name_original='Houghton Mifflin Company',source_span=span(v['source_text'],v['source_text']),translation_span=span(v['translation_ja'],v['translation_ja']),evidence_ja='原刊末尾の版元広告。ベイカーの本文ではない。')]
 d['segments'].append(v)
known={s['id'] for s in d['segments']}
missing=[r for r in allrefs if r['to']['id'] not in known]
assert not missing,[(r['id'],r['to']['id']) for r in missing]
d['references']+=allrefs
d['scope']['included'][0]['description_ja']='1919年初版の標題・刊記・序文と原刊目次、第1～10章本文と原注356件、索引3種（503項、原刊頁参照684件）、版元広告2面。比較表、原注呼出位置、限定非掲載は個別に示す。'
d['scope']['excluded'][0]['description_ja']='電子版の管理表示・ライセンス本文、所蔵印・白紙、版元・印刷所の商標図。原刊目次は別に収録。'
d['scope']['known_gaps'][0]['description_ja']=d['scope']['known_gaps'][0]['description_ja'].replace('原刊目次、索引・後付（電子翻刻21209行以降）と図7点は別紙。','図7点の画像・図中文字は順次収録。')
d['provenance']['backmatter']=dict(indices=indexmeta,printed_refs=covered,title_and_contents_file_sha256=sha256((w/'baker-front-1919-corrections-and-contents.json').read_bytes()).hexdigest(),scope=j('baker-back-scope-and-mapping.json'),index_subitems_and_variants=note_detail,publisher_ad_units=len(ads),ad_scan_leafs=['n546','n547'],authorship_ja='版元広告はホートン・ミフリン社の記述で、著者の本文と区別。')
sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')))
from translation_yaml import validate_document
err=validate_document(d,p.parent)
if err:print('\n'.join(err[:65]));raise ValueError(len(err))
class Dumper(yaml.SafeDumper):
    def ignore_aliases(self,data): return True
    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,False)
def scalar(dr,s):return dr.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s and not any(l.endswith(' ') for l in s.splitlines()) else '"')
Dumper.add_representer(str,scalar)
out=yaml.dump(d,Dumper=Dumper,allow_unicode=True,sort_keys=False,width=168).encode('utf8')
assert yaml.safe_load(out)==d
tmp=w/'full-baker-front-body-back-candidate.yaml';tmp.write_bytes(out)
if '--write' in sys.argv:
 assert p.read_bytes()==ob
 temp=p.with_suffix('.yaml.new');assert not temp.exists();temp.write_bytes(out);temp.replace(p)
print('front-body-back',len(d['segments']),len(d['sections']),len(d['notes']),len(d['references']),sha256(out).hexdigest(),len(out))

