from pathlib import Path
from hashlib import sha256
import sys,json,yaml
from yaml import SafeDumper
d=Path(__file__).resolve().parents[0]
f=(Path(__file__).resolve().parents[2] / 'drafts/li-yu/xianqing-ouji-zh-ja.yaml')
cfg=json.loads(Path(sys.argv[1]).read_bytes())
prev=f.read_bytes()
assert sha256(prev).hexdigest()==cfg['before']
doc=yaml.safe_load(prev); original=yaml.safe_load(prev)
for filename,size,hashval in cfg.get('basefiles',[]):
 p=d/filename; bs=p.read_bytes()
 assert len(bs)==size and sha256(bs).hexdigest()==hashval
for src in cfg.get('sources',[]):
 assert src['id'] not in {x['id'] for x in doc['sources']}
 doc['sources'].append(src)
for contributor in cfg.get('contributors',[]):
 assert contributor['id'] not in {x['id'] for x in doc['metadata']['contributors']}
 doc['metadata']['contributors'].append(contributor)
feature_sections=[]
for ident,parent,kind,heading in cfg.get('sections',[]):
 assert ident not in {x['id'] for x in doc['sections']}|{x['id'] for x in feature_sections}
 feature_sections.append({'id':ident,'parent_id':parent,'kind':kind,'heading_segment_ids':[heading] if heading else [],'origin':'source'})
secpos=next((i for i,x in enumerate(doc['sections']) if x['id']==cfg['before_section']),None)
assert secpos is not None
doc['sections'][secpos:secpos]=feature_sections
feature_segments=[]
for ident,sect,kind,p,q,src,ja,*issue in cfg['rows']:
 assert ident not in {x['id'] for x in doc['segments']}|{x['id'] for x in feature_segments}
 loc={'source_id':cfg['src'],'precision':'page','pdf_page':p,'url':cfg['pdfurl']+f'#page={p}'}
 if p!=q:loc['pdf_page_end']=q
 x={'id':ident,'section_id':sect,'kind':kind,'origin':'source','source_text':src,'source_languages':['zh-Hant'],'source_locations':[loc],'translation_ja':ja,'translation_status':'draft'}
 if issue:x['issues']=[{'kind':'uncertain_translation','status':'open','message_ja':issue[0]}]
 feature_segments.append(x)
segpos=next((i for i,x in enumerate(doc['segments']) if x['id']==cfg['before_seg']),None)
assert segpos is not None
doc['segments'][segpos:segpos]=feature_segments
scope=doc['scope']
for x in cfg.get('scope_included',[]):
 scope['included'].append(x)
for index,desc in cfg.get('scope_gap_replace',[]):
 scope['known_gaps'][index]['description_ja']=desc
for n,url,pg,pgend in cfg.get('additional_locs',[]):
 seg=next(x for x in doc['segments'] if x['id']==n)
 loc={'source_id':cfg['src'],'precision':'page','pdf_page':pg,'url':url+f'#page={pg}'}
 if pg!=pgend:loc['pdf_page_end']=pgend
 seg['source_locations'].append(loc)
class D(SafeDumper):
 def ignore_aliases(self,data):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
def rep(d,s):return d.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s else '"')
D.add_representer(str,rep)
data=yaml.dump(doc,Dumper=D,allow_unicode=True,sort_keys=False,width=100000)
after=yaml.safe_load(data)
assert after==doc
updated={v[0] for v in cfg.get('additional_locs',[])}
assert [s for s in after['segments'] if s['id'] not in updated|{x['id'] for x in feature_segments}]==[s for s in original['segments'] if s['id'] not in updated]
f.write_text(data,encoding='utf8',newline='\n')
a=doc['segments'];print(sha256(f.read_bytes()).hexdigest(),len(a),sum(len(x['source_text']) for x in a),sum(len(x['translation_ja']) for x in a),a[-1]['id'])
