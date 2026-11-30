from pathlib import Path
import yaml,json,sys
p=Path('translations/clausewitz/vom-kriege-de-ja.yaml');d=yaml.load(p.read_text(encoding='utf-8'),Loader=yaml.CSafeLoader)
t=json.loads(Path(sys.argv[1]).read_text(encoding='utf-8-sig'));ss={s['id']:s for s in d['segments']};assert set(t)<=ss.keys(),set(t)-ss.keys()
for uid,txt in t.items():ss[uid].update(translation_ja=txt,translation_status='draft')
last=max(i for i,s in enumerate(d['segments']) if s['id'] in t)
d['provenance']['progress']={'translated_through':d['segments'][last]['id'],'next_segment_id':d['segments'][last+1]['id'] if last+1<len(d['segments']) else None}
class D(yaml.CSafeDumper):
 def ignore_aliases(self,x):return True
def st(d,v):return d.represent_scalar('tag:yaml.org,2002:str',v,style='|' if '\n' in v else '"')
D.add_representer(str,st);p.write_bytes(yaml.dump(d,Dumper=D,allow_unicode=True,sort_keys=False,width=100000).encode());print('saved',len(t),'translations')
