
from pathlib import Path
import copy,hashlib,json,sys,yaml
from yaml import SafeDumper
d=Path(sys.argv[1]); e=d.parent/'li-yu-review-english'; f=Path(sys.argv[2]); do_write='--write' in sys.argv[3:]
h=lambda x: hashlib.sha256(x if isinstance(x,bytes) else x.encode()).hexdigest()
raw=f.read_bytes(); assert h(raw)=='0bb9c02ebdfab040a5ee748ba6e982bd158efff5e18fb66730c694bff71d24f1'
doc=yaml.safe_load(raw); orig=copy.deepcopy(doc)
segments={x['id']:x for x in doc['segments']}; before_ja={k:x['translation_ja'] for k,x in segments.items()}; variants_count=0
def findspan(t,exact):
 assert t.count(exact)==1, (exact,t.count(exact)); p=t.index(exact); return {'start':p,'end':p+len(exact),'exact':exact}
def replace(i,old,new):
 seg=segments[i]; cur=seg['translation_ja']; assert cur.count(old)==1,(i,old,cur.count(old))
 seg['translation_ja']=cur.replace(old,new)
def variant(i,s,n,urls,fr=False):
 global variants_count
 v={'kind':'comparison','text':s,'description_ja':n}
 if fr:
  v['source_locations']=[{'source_id':'cadal-02097225','precision':'work','url':u} for u in urls if 'CADAL02097225' in u]
  if not v['source_locations']: del v['source_locations']
 if any(u not in [a['url'] for a in v.get('source_locations',[])] for u in urls):
  v['description_ja'] += ' 照合：'+'、'.join(u for u in urls if u not in [a['url'] for a in v.get('source_locations',[])])
 segments[i].setdefault('source_variants',[]).append(v); variants_count+=1
def at(path,expected):
 b=path.read_bytes(); assert h(b)==expected; return json.loads(b)
qa=at(d/'review-fr-qci-corrections-s0001-s0103.json','6a875a17707fb78dd5b3d3173981e1989381bc3cfc56e44fedebadedd3858a61')
for ch in qa['changes']:
 i=ch['id']; seg=segments[i]; s=ch['source_exact']; assert s in seg['source_text'],(i,s)
 if ch['kind']=='replace_translation': replace(i,ch['old'],ch['new'])
 elif ch['kind']=='add_comparison_note':
  assert ch['translation_exact'] in seg['translation_ja']
  variant(i,ch['comparison_reading'],ch['reason_ja'],ch.get('evidence_urls',[]),True)
 elif ch['kind']=='cross_reference':
  x={'id':'reference-s0036-s0118','kind':'cross_reference','origin':'source','from':{'segment_id':i,'source_span':findspan(seg['source_text'],s),'translation_span':findspan(seg['translation_ja'],ch['translation_exact'])},'to':{'type':'segment','id':ch['target_segment_id']},'status':'verified'}
  assert x['to']['id'] in segments
  doc.setdefault('references',[]).append(x)
for i,reading,ch in [('s0035','非讎異端／非讎南西廂','PGの「非分」をCADALの「非讎」によって補読し、嫌う意に解した。'),('s0093','此折之一引一詞／不如不作之為愈也','PGの「一折一詞」「不知」はCADAL巻三との異同。日本語訳は比較で得た読みを採る。')]:
 variant(i,reading,ch,['https://www.shidianguji.com/zh/book/CADAL02097225/chapter/'+('1laxxdfg7lanq' if i=='s0035' else '1laxxdhw67lt0')],True)
for name,expected in [('s0104-s0225','c2e4a5261e95ea54bcd203754be29465688e248cad7fd994f3be6da8e8fa4145'),('s0513-s0664','693b0162f1603e47cbacf93a681a4e34a45475eccdb7efb663e232d233cca5e7')]:
 qa=at(e/f'li-yu-review-english-{name}.json',expected)
 for ch in qa['corrections']:
  i=ch['id']; seg=segments[i]
  assert h(seg['source_text'])==ch['source_text_sha256'] and h(before_ja[i])==ch['translation_ja_sha256_at_review'] and ch['source_phrase'] in seg['source_text'],(i,ch)
  replace(i,ch['old_ja'],ch['new_ja'])
extra=json.loads((d/'li-qa-manual.json').read_bytes())
for i,x,y in extra['chang']: replace(i,x,y)
for i,reading,note,url in extra['variants']: variant(i,reading,note,[url])
assert all(x['source_text']==y['source_text'] and x['source_locations']==y['source_locations'] for x,y in zip(doc['segments'],orig['segments'],strict=True))
class D(SafeDumper):
 def ignore_aliases(self,data):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
def rep(d,s):return d.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s else '"')
D.add_representer(str,rep)
data=yaml.dump(doc,Dumper=D,allow_unicode=True,sort_keys=False,width=100000)
assert yaml.safe_load(data)==doc
if do_write:f.write_text(data,encoding='utf8',newline='\n')
print('qa',h(data),sum(s['translation_ja']!=o['translation_ja'] for s,o in zip(doc['segments'],orig['segments'])),variants_count,len(doc.get('references',[])),'write=',do_write)
