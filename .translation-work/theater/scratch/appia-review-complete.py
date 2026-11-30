from pathlib import Path
from datetime import datetime, timezone
from importlib.util import spec_from_file_location, module_from_spec
import sys,hashlib,json,yaml
ws=Path.cwd().parent
p=ws/'drafts'/'theatre'/'appia-oeuvre-art-vivant-1921-fr-ja.yaml'
before=p.read_bytes()
assert hashlib.sha256(before).hexdigest()=='1278b10593b11576c22575670398e50da5b3f91fbf624667177562d2802e1b05'
d=yaml.safe_load(before)
q=Path('appia-review-english/review-fixes-0097-0163.json')
result=json.loads(q.read_text(encoding='utf-8-sig'))
assert result['translation_units']==67 and result['reviewed_ids']==['appia-0097','appia-0163']
assert {n['id'] for n in d['notes']}=={f'appia-note-{i:02}' for i in range(1,9)}
edits=result['fixes']
assert len(edits)==11 and len({x['id'] for x in edits})==10
segments={s['id']:s for s in d['segments']}
for e in edits:
 s=segments[e['id']]
 assert s['translation_ja'].count(e['old'])==1
 s['translation_ja']=s['translation_ja'].replace(e['old'],e['new'])
r=next(r for r in d['references'] if r['id']=='appia-ref-07')
assert r['from']['segment_id']=='appia-0119' and r['to']['id']=='appia-note-07'
s=segments['appia-0119']
prev=r['from']['translation_span']
n=s['translation_ja'].index('*')
assert s['translation_ja'].count('*')==1 and s['source_text'].count('*')==1
r['from']['translation_span']=dict(start=n,end=n+1,exact='*')
for group,total in ((d['segments'][:96],96),(d['segments'][96:163],67),(d['segments'][163:],137)):
 assert len(group)==total and all(s['translation_status']=='draft' and isinstance(s['translation_ja'],str) and s['translation_ja'] for s in group)
 for s in group:s['translation_status']='reviewed'
vpath=(Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts/translation_yaml.py')
spec=spec_from_file_location('translation_yaml',vpath);v=module_from_spec(spec);sys.modules['translation_yaml']=v;spec.loader.exec_module(v)
d['workflow']={'stage':'reviewing','full_review':{'status':'complete','completed_at':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'reviewed_by':'翻訳校正班（原文と日本語を300単位で対照）'}}
d['workflow']['full_review']['content_sha256']=v.content_hash(d)
class D(yaml.SafeDumper):
 def ignore_aliases(self,x):return True
D.add_representer(str,lambda d,s:d.represent_scalar('tag:yaml.org,2002:str',s,style=('|' if '\n' in s else '"')))
content=yaml.dump(d,Dumper=D,sort_keys=False,allow_unicode=True,width=100000)
assert yaml.safe_load(content)==d
assert d['scope']==yaml.safe_load(before)['scope']
tmp=p.with_suffix('.yaml.pending')
assert p.read_bytes()==before
with tmp.open('x',encoding='utf-8',newline='\n') as f:f.write(content)
tmp.replace(p)
print('SHA',hashlib.sha256(p.read_bytes()).hexdigest(),'review-content',d['workflow']['full_review']['content_sha256'],'segments',len(segments),'ja',sum(len(s['translation_ja']) for s in segments.values()),'0119-star',prev,r['from']['translation_span'])
