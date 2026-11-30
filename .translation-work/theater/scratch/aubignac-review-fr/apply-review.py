from pathlib import Path
import argparse,collections,datetime,difflib,hashlib,io,json,re,sys,yaml

base=Path(__file__).resolve().parent
root=base.parents[4]
scratch=base.parent
humanism=Path(__file__).resolve().parents[5]
sys.path.insert(0,str(humanism/'book-sources'/'translated-yaml'/'scripts'))
from translation_yaml import content_hash

fixed='ab4015533518a45cd6b5fab2e44c97c55116e2845ba4fe1ddb01c23177b0ec22'
def digest(b): return hashlib.sha256(b).hexdigest()
raw=(base/'ab401553-fixed.yaml').read_bytes()
assert digest(raw)==fixed
w=yaml.safe_load(raw)
units={s['id']:s for s in w['segments']}
assert list(units)==[f'aubignac-{n:04d}' for n in range(1,910)]
notes=w['notes']
refs=w['references']
count=collections.Counter(); changes=[]

class Dumper(yaml.SafeDumper):
 def ignore_aliases(self,x): return True
Dumper.add_representer(str,lambda d,s:d.represent_scalar('tag:yaml.org,2002:str',s,style=('|' if '\n' in s else '"')))

def fix_span(span,old,new,start,end,change):
 a,b=span['start'],span['end']
 assert old[a:b]==span['exact'],(change,span,old[a:b])
 displacement=len(new)-len(old)
 if b<=start: return
 if a>=end:
  a+=displacement; b+=displacement
 elif a<=start and b>=end:
  b+=displacement
 else:
  exact=span['exact']
  nearby=new[max(0,a-25):b+max(0,displacement)+25]
  loc=[m.start()+max(0,a-25) for m in re.finditer(re.escape(exact),nearby)]
  if len(loc)==1: a=loc[0]; b=a+len(exact)
  else:
   print('SPAN CONFLICT',change,span,flush=True)
   raise RuntimeError('manual disambiguation required')
 assert a<b
 span.update(start=a,end=b,exact=new[a:b])

def replace(id,side,old,new,by,expected=1):
 s=units[id]; k={'ja':'translation_ja','fr':'source_text'}[side]; prior=s[k]
 positions=[m.start() for m in re.finditer(re.escape(old),prior)]
 assert len(positions)==expected,(id,by,old,len(positions),prior[:500])
 for start in reversed(positions):
  prior=s[k]; end=start+len(old); assert prior[start:end]==old
  post=prior[:start]+new+prior[end:]
  for a in s.get('annotations',[]):
   if a['side']==('translation' if side=='ja' else 'source'): fix_span(a['span'],prior,post,start,end,id+' annotation')
  for r in refs:
   if r['from']['segment_id']==id:
    field='translation_span' if side=='ja' else 'source_span'
    if field in r['from']: fix_span(r['from'][field],prior,post,start,end,id+' '+r['id'])
  s[k]=post
  changes.append((id,side,old,new,by)); count[by]+=1

j=json.loads((scratch/'aubignac-scan'/'de-aubignac-fixed-review-0001-0240.json').read_text(encoding='utf8')); assert j['source_sha256']==fixed
for e in j['findings']: replace(e['id'],'ja',e['old'],e['proposed'],'独立1–240')
for line in (base/'parent-review-changes.psv').read_text(encoding='utf8').splitlines()[1:]:
 sid,side,old,new=line.split('|'); ident='aubignac-'+sid
 replace(ident,side,old,new,'独立241–578',2 if sid=='0468' else 1)
for p in sorted(base.glob('review-*.json')):
 j=json.loads(p.read_text(encoding='utf8')); assert j['fixed_sha256']==fixed
 for e in j['corrections']:
  v=e['after']
  if e['id']=='aubignac-0792': v='クイントス・カラベルは'
  replace(e['id'],'ja' if e['field']=='translation' else 'fr',e['before'],v,'独立579–909')
j=json.loads((scratch/'aubignac-scan'/'de-aubignac-lyon-review.json').read_text(encoding='utf8'))
for e in j:
 s=units[e['id']]
 assert any(x['source_id']=='lyon-1657' and x.get('url')==e['source_url'] for x in s['source_locations']),(e,s['source_locations'])
 assert e['after'] in s['source_text'],e
 if e.get('translation_after'): assert e['translation_after'] in s['translation_ja'],e
count['校合済のリヨン初版の読みを維持']=len(j)
for s in units.values():
 s['translation_status']='reviewed'
for r in refs:
 s=units[r['from']['segment_id']]
 for fld,k in [('source_span','source_text'),('translation_span','translation_ja')]:
  if fld in r['from']:
   span=r['from'][fld]; assert span['exact']==s[k][span['start']:span['end']]
for s in units.values():
 for a in s.get('annotations',[]):
  span=a['span'];f='source_text' if a['side']=='source' else 'translation_ja'
  assert s[f][span['start']:span['end']]==span['exact']
assert len(notes)==219 and len(refs)==258 and sum(r['kind']=='cross_reference' for r in refs)==39
# The bounded safety omission, its reader-facing translator note, and scope stay byte-for-byte unchanged.
old_units=yaml.safe_load(raw)['segments']
for pos in (797,798):
 assert {k:v for k,v in w['segments'][pos].items() if k!='translation_status'}=={k:v for k,v in old_units[pos].items() if k!='translation_status'}
assert w['scope']==yaml.safe_load(raw)['scope']
now=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds').replace('+00:00','Z')
w['workflow']={'stage':'ready','full_review':{'status':'complete','completed_at':now,'reviewed_by':'日本人文翻訳班（第1–240・第241–578・第579–909の独立照合）','content_sha256':content_hash(w)}}
dest=base/'aubignac-pratique-du-theatre-1657-fr-ja.reviewed.yaml'
output=yaml.dump(w,Dumper=Dumper,allow_unicode=True,sort_keys=False,width=100000).encode()
assert yaml.safe_load(output)==w and content_hash(yaml.safe_load(output))==w['workflow']['full_review']['content_sha256']
if not dest.exists(): dest.write_bytes(output)
else: raise RuntimeError('reviewed output already exists')
(base/'applied-all-review.json').write_text(json.dumps(changes,ensure_ascii=False,indent=1)+'\n',encoding='utf8',newline='\n')
print('ready',dest.name,len(units),sum(len(s['translation_ja']) for s in units.values()),len(notes),len(refs),json.dumps(count,ensure_ascii=False),'YAML-SHA',digest(output),'review-SHA',w['workflow']['full_review']['content_sha256'])