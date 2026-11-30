
from pathlib import Path
from hashlib import sha256
from collections import defaultdict
import re,sys,json,yaml
w=Path(__file__).resolve().parent
p=w.parent/'drafts/baker/dramatic-technique-en-ja.yaml'
ob=p.read_bytes()
assert sha256(ob).hexdigest()=='54c2a2fd348d6c5ecd020ac5de65e5e7637ae08098db766c7d33aa7a63b4ab12'
d=yaml.safe_load(ob)
by={z['id']:z for z in d['segments']}; refs=defaultdict(list); group_refs=defaultdict(list)
for r in d['references']: refs[r['from']['segment_id']].append(r['from'])
for v in d.get('groups',[]):
 for m in v['members']: group_refs[m['segment_id']].append(m)
def save_replace(i,field,a,b,new):
 z=by[i]; old=z[field]
 assert 0<=a<b<=len(old)
 side='source' if field=='source_text' else 'translation'
 rkey=side+'_span'; rnew=old[:a]+new+old[b:]; delta=len(new)-(b-a)
 def update(span):
  a0,b0=span['start'],span['end']
  assert old[a0:b0]==span['exact'],(i,field,a0,b0)
  if a0>=b: a1=a0+delta
  elif a0>=a and b0<=b and old[a0:b0] in new: a1=a+new.index(old[a0:b0])
  else: a1=min(a0,a) if a0>=a else a0
  if b0>=b: b1=b0+delta
  elif a0>=a and b0<=b and old[a0:b0] in new: b1=a1+(b0-a0)
  elif b0<=a: b1=b0
  else: b1=a+len(new)
  if b1<=a1: return False
  span.update(start=a1,end=b1,exact=rnew[a1:b1]); return True
 for k in ('attributions','source_alignment','issues'):
  for q in z.get(k,[]):
   if rkey in q: assert update(q[rkey])
 for q in z.get('annotations',[]):
  if q['side']==side: assert update(q['span'])
 for q in refs[i]+group_refs[i]:
  if rkey in q: assert update(q[rkey])
 z[field]=rnew
def word_replace(i,f,s,v):
 z=by[i]; t=z[f]; assert t.count(s)==(2 if i=='dt-c03-p10' else 1),(i,f,t.count(s))
 for a in reversed([m.start() for m in re.finditer(re.escape(s),t)]):save_replace(i,f,a,a+len(s),v)
q=json.loads((w/'baker-qa-front-01-03.json').read_text(encoding='utf8'))
for z in q['replacements']:
 word_replace(z['id'],z['field'],z['find'],z['replace'])
# The linked introductory retelling and second-act example both retain the narrative.
f='dt-c03-fitch-02'; g='dt-c03-p13'
assert len(by[f]['source_text'])==1170 and len(by[f]['translation_ja'])==432
save_replace(f,'source_text',629,1170," [Editorial synopsis: A Confederate deserter accompanying Barbara’s brother intends to shoot the captain. Barbara hears Trumbull’s voice outside; she shoots the deserter to protect her lover. Tactical stage details have been omitted.]")
save_replace(f,'translation_ja',229,432,"〔編注：南軍側の兄に伴う脱走兵が大尉を撃とうとする。窓の外から大尉の興奮した声が聞こえ、バーバラは恋人を守るために脱走兵を撃つ。具体的な加害の動作は省略した。〕")
# Local offsets may move when the independent QA packet adjusts earlier text.
src=by[g]['source_text']; aa=src.index(' Barbara, who has remained,'); bb=src.index(' Her lover is wounded',aa)
save_replace(g,'source_text',aa,bb,' Barbara, who has remained, sees a Confederate sharpshooter about to fire on her lover as he passes with his regiment. She shoots the Confederate. [Editorial synopsis of the shooting detail.]')
ja=by[g]['translation_ja']; aa=ja.index('そこに残ったバーバラは'); bb=ja.index('恋人は負傷',aa)
save_replace(g,'translation_ja',aa,bb,'そこに残ったバーバラは、連隊とともに通りかかる恋人を南軍の狙撃兵が撃とうとしているのを見て、その南軍兵を撃つ。〔発砲の具体動作は要約した。〕')
for i in (f,g):
 by[i]['translation_status']='partial'
 by[i].setdefault('issues',[]).append(dict(kind='source_untranscribed',status='resolved',message_ja='劇中の出来事と両軍・登場人物の関係は保持し、発砲の具体方法を述べる範囲だけ両言語で要約した。'))
d['scope']['known_gaps'].append(dict(source_id='pg-36580-2011',segment_ids=[g,f],description_ja='第3章『バーバラ・フリーチー』の物語要約と第2幕の筋立て例。劇中の動機・因果・結果は訳し、発砲に至る具体的動作だけ日英で要約を明記した。'))
if '第1～7章の限定非転記は' in d['scope']['known_gaps'][0]['description_ja']:
 d['scope']['known_gaps'][0]['description_ja']=d['scope']['known_gaps'][0]['description_ja'].replace('第1～7章の限定非転記は','第1～7章の限定非転記は『バーバラ・フリーチー』の短い発砲描写2箇所、')
# A printed word corrected by the independent BPL witness is not a silent Gutenberg correction.
paper_by_id={'dt-c01-note-2-text':'9','dt-c03-note-16-text':'56'}
for i,pg in paper_by_id.items():
 loc=dict(source_id='houghton-mifflin-1919',precision='page',printed_page=pg,url=f'https://archive.org/details/dramatictechniqu00bake/page/{pg}/mode/1up')
 z=by[i];z['source_locations']=[loc]+[x for x in z['source_locations'] if x.get('url')!=loc['url']]
 for n in d['notes']:
  if any(x['segment_id']==i for x in n['body']): n['source_locations']=z['source_locations']
d['provenance']['chapter_01_03_independent_qa']=dict(reviewed_units=140,printed_witness=q['primary'],input_packet_sha256=sha256((w/'baker-qa-front-01-03.json').read_bytes()).hexdigest(),explicit_edits=len(q['replacements']),fitch_summary_segment_ids=[g,f],nested_punctuation_separate_review=True)
sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')))
from translation_yaml import validate_document
err=validate_document(d,p.parent)
if err: print('\n'.join(err[:50]));raise ValueError(len(err))
class Dumper(yaml.SafeDumper):
 def ignore_aliases(self,d):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
def scalar(dr,s):return dr.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s and not any(l.endswith(' ') for l in s.splitlines()) else '"')
Dumper.add_representer(str,scalar)
out=yaml.dump(d,Dumper=Dumper,allow_unicode=True,sort_keys=False,width=168).encode('utf8')
assert yaml.safe_load(out)==d
if '--write' in sys.argv:
 assert p.read_bytes()==ob
 tmp=p.with_suffix('.yaml.new');assert not tmp.exists();tmp.write_bytes(out);tmp.replace(p)
print('corrected 17 explicit + 2 localized summaries',sha256(out).hexdigest(),len(d['segments']),len(d['notes']))

