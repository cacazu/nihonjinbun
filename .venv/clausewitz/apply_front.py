from pathlib import Path
import yaml,json
p=Path('translations/clausewitz/vom-kriege-de-ja.yaml');d=yaml.safe_load(p.read_text(encoding='utf-8'))
t=json.loads(Path('.venv/clausewitz/translations-front.json').read_text(encoding='utf-8-sig'))
found=set()
for s in d['segments']:
 if s['id'] in t:s['translation_ja']=t[s['id']];s['translation_status']='draft';found.add(s['id'])
 if s['id']=='front-02-s0010':s['attributions']=[{'voice':'editor','contributor_id':'marie'}]
 if s['id']=='front-03-s0006':s['attributions']=[{'voice':'quoted_person','name_original':'Georg Christoph Lichtenberg','name_ja':'ゲオルク・クリストフ・リヒテンベルク'}]
 if s['id']=='front-03-s0008':s['kind']='note_body'
assert set(t)==found,(set(t)-found)
d['provenance']['progress']={'translated_through':'front-03-s0008','next_segment_id':'b01-s0001'}
class D(yaml.CSafeDumper):
 def ignore_aliases(self,x):return True
def st(d,v):return d.represent_scalar('tag:yaml.org,2002:str',v,style='|' if '\n' in v else '"')
D.add_representer(str,st);p.write_bytes(yaml.dump(d,Dumper=D,allow_unicode=True,sort_keys=False,width=100000).encode())
print('saved',len(found),'draft translations')
