from pathlib import Path
from bs4 import BeautifulSoup
import copy,re,yaml
p=Path('translations/clausewitz/vom-kriege-de-ja.yaml');d=yaml.load(p.read_text(encoding='utf-8'),Loader=yaml.CSafeLoader);recovered=[]
for src in d['sources']:
 if not src['id'].startswith('ba-'):continue
 fn=src['url'].rsplit('/',1)[-1];soup=BeautifulSoup((Path('.venv/clausewitz')/fn).read_bytes(),'html.parser');allnodes=soup.select_one('.contentus').find_all(True);positions={id(n):i for i,n in enumerate(allnodes)};byxpath={};npaths={}
 for n in allnodes:
  parts=[];v=n
  while v is not None and v.name!='[document]':parts.append(f'{v.name}[{1+len(v.find_previous_siblings(v.name))}]');v=v.parent
  xp='/'+'/'.join(reversed(parts));byxpath[xp]=n;npaths[id(n)]=xp
 existing={id(byxpath[l['xpath']]):x for x in d['segments'] for l in x['source_locations'] if l['source_id']==src['id'] and l.get('xpath') in byxpath}
 local=0
 for n in allnodes:
  if n.name not in ['h3','h4','h5'] or id(n) in existing:continue
  cp=copy.copy(n)
  for sub in cp.find_all(['h1','h2','h3','h4','h5','p']):sub.decompose()
  txt=re.sub(r'\s+',' ',cp.get_text()).strip()
  if not txt:continue
  local+=1;uid=src['id']+f'-recovered-{local:03d}';following=sorted((positions[z],x) for z,x in existing.items() if positions[z]>positions[id(n)])
  target=following[0][1] if following else None
  if target:section=target['section_id']
  else:section=sorted((positions[z],x) for z,x in existing.items() if positions[z]<positions[id(n)])[-1][1]['section_id']
  # Find the preceding canonical block to retain chapter membership when the next block begins a chapter.
  prior=sorted((positions[z],x) for z,x in existing.items() if positions[z]<positions[id(n)])
  if prior:section=prior[-1][1]['section_id']
  seg={'id':uid,'section_id':section,'kind':'paragraph' if n.name=='h3' else 'heading','origin':'source','source_text':txt,'source_languages':['de'],'source_locations':[{'source_id':src['id'],'precision':'block','url':src['url'],'xpath':npaths[id(n)]}],'translation_ja':None,'translation_status':'pending','attributions':[{'voice':'author','contributor_id':'clausewitz'}]}
  idx=next(i for i,x in enumerate(d['segments']) if x['id']==target['id']) if target else len(d['segments']);d['segments'].insert(idx,seg);recovered.append(seg)
d['provenance']['source_recovery_ja']='電子底本のh3/h4閉じタグ誤りで、入れ子と解釈された親要素に残る本文10単位を回復。既存の原文・固定IDを保ち、新規IDで原著順に挿入。親要素の原文は子のブロック要素の本文を除いて取得する。'
class D(yaml.CSafeDumper):
 def ignore_aliases(self,x):return True
def st(d,v):return d.represent_scalar('tag:yaml.org,2002:str',v,style='|' if '\n' in v else '"')
D.add_representer(str,st);p.write_bytes(yaml.dump(d,Dumper=D,allow_unicode=True,sort_keys=False,width=100000).encode())
for x in recovered:print(x['id'],x['section_id'],x['source_text'])
