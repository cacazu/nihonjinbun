from pathlib import Path
from hashlib import sha256
import sys,json,yaml
from yaml import SafeDumper
d=Path(__file__).resolve().parents[0]
f=(Path(__file__).resolve().parents[2] / 'drafts/li-yu/xianqing-ouji-zh-ja.yaml')
cfg=json.loads(Path(sys.argv[1]).read_bytes())
prev=f.read_bytes()
assert sha256(prev).hexdigest()==cfg['before']
src=d/'25471-0.txt'
assert sha256(src.read_bytes()).hexdigest()=='17d48cfc04e2a0e1439a9f30421c45b83f44ba4f477af2d433d75bd2e1d8dfe3'
lines=src.read_text(encoding='utf-8-sig').splitlines()
doc=yaml.safe_load(prev); prev_doc=yaml.safe_load(prev)
assert doc['workflow']=={'stage':'translating','full_review':{'status':'not_started'}}
assert doc['segments'][-1]['id']==f"s{cfg['seq']-1:04}"
assert all(not x.strip() for x in lines[max(x['line_end'] for x in doc['segments'][-1]['source_locations']):cfg['from']-1])
for x,parent,kind,num in cfg['sections']:
 doc['sections'].append({'id':x,'parent_id':parent,'kind':kind,'heading_segment_ids':[f's{num:04}'],'origin':'source'})
for i,row in enumerate(cfg['rows'],cfg['seq']):
 a,b,sect,kind,ja,*issue=row
 assert ja and isinstance(ja,str)
 unit={'id':f's{i:04}','section_id':sect,'kind':kind,'origin':'source','source_text':''.join(x.strip() for x in lines[a-1:b]),'source_languages':['zh-Hans'],'source_locations':[{'source_id':'pg-25471','precision':'line','line_start':a,'line_end':b}],'translation_ja':ja,'translation_status':'draft'}
 if str(a) in cfg.get('source_redactions',{}):
  before,after=cfg['source_redactions'][str(a)]
  raw=unit['source_text']; assert raw.count(before)==1 and raw.count(after)==1
  lo=raw.index(before)+len(before); hi=raw.index(after); assert lo<hi
  unit['source_text']=raw[:lo]+'〔略〕'+raw[hi:]

 if str(a) in cfg.get('duplicate_locations',{}):
  u,v=cfg['duplicate_locations'][str(a)]
  dup=''.join(x.strip() for x in lines[u-1:v]); assert dup==unit['source_text']
  unit['source_locations'].append({'source_id':'pg-25471','precision':'line','line_start':u,'line_end':v})
 if issue:unit['issues']=([{'kind':'uncertain_translation','status':'open','message_ja':issue[0]}] if isinstance(issue[0],str) else issue[0])
 doc['segments'].append(unit)
used=[n for a,b,*r in cfg['rows'] for n in range(a,b+1)]
expected=[n for n in range(cfg['from'],cfg['to']+1) if lines[n-1].strip()]
used+= [n for u,v in cfg.get('duplicate_locations',{}).values() for n in range(u,v+1)]
assert used==expected,(used,expected)
doc['sources'].extend(cfg.get('sources',[]))
doc['scope']['included'][0]['description_ja']=cfg['volume']
doc['scope']['known_gaps'][0]['description_ja']=cfg['gap']
doc['scope']['known_gaps'].extend(cfg.get('known_gaps',[]))
class D(SafeDumper):
 def ignore_aliases(self,data):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
def rep(d,s):return d.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s else '"')
D.add_representer(str,rep)
data=yaml.dump(doc,Dumper=D,allow_unicode=True,sort_keys=False,width=100000)
after=yaml.safe_load(data)
assert after['segments'][:len(prev_doc['segments'])]==prev_doc['segments']
assert all(yaml.safe_load(data)[k]==doc[k] for k in doc)
f.write_text(data,encoding='utf8',newline='\n')
a=doc['segments'];print(sha256(f.read_bytes()).hexdigest(),len(a),sum(len(x['source_text']) for x in a),sum(len(x['translation_ja']) for x in a),a[-1]['id'])
