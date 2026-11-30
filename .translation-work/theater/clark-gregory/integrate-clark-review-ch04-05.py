from pathlib import Path
from hashlib import sha256
from collections import defaultdict
from datetime import datetime,timezone
import copy, json, re, sys
import yaml
from lxml import html
base=Path(__file__).resolve().parents[1]
root=base/'drafts'/'clark'; work=base/'clark-gregory'; p=next(root.glob('*.yaml'))
ob=p.read_bytes()
assert sha256(ob).hexdigest()=='4639d3e2a1411781c2f6bbb0397b575b1ec268e1b0dd1a4fe33efc739453dbcd'
d=yaml.safe_load(ob); initial=copy.deepcopy(d)
sids={s['id']:s for s in d['segments']}
before={s['id']:s for s in initial['segments']}
edits=defaultdict(list); cited=defaultdict(list)
for item in d['references']:
 cited[item['from']['segment_id']].append(item['from'])
def edit(i,a,b,field='translation_ja'):
 s=sids[i]; old=s[field]
 assert old.count(a)==1,(i,a,old)
 start=old.index(a); end=start+len(a); delta=len(b)-len(a)
 span_field='translation_span' if field=='translation_ja' else 'source_span'
 for anchor in cited[i]:
  if span_field not in anchor:continue
  t=anchor[span_field]
  if t['start']>=end:
   t['start']+=delta;t['end']+=delta
  elif t['end']>start:
   raise RuntimeError((i,field,a,t))
 s[field]=old[:start]+b+old[end:]; edits[i].append(field)
edit('chapter-04-earnest-p015','君の家庭生活には、さほど興味はないようだよ、レイン。','君の家庭生活には、あいにくさほど興味はないね、レイン。')
edit('chapter-04-never-can-tell-p001','やけに大きな巻き上げ装置','やけに大きなクランク')
edit('chapter-05-quote-p021','（装置は第一幕と同じ。','（装置は第一幕と同じ。）')
edit('chapter-05-quote-p023',sids['chapter-05-quote-p023']['translation_ja'],'サン＝レオー　さて、お間違えのないように！　こうした伝説は、異国情緒があまりに不可解なため、どれほど奥深く見えようとも、名高いわが父が一八三四年に書きましたように、ウパニシャッドに集成された、あるいはヴェーダを編んだヴィヤーサの十八のプラーナにすら見られる、バラモンの伝承の超越的な観念と比べれば、素朴で原始的な想像の産物にすぎません。')
edit('chapter-05-quote-p029','さて次は……','さて、それでは……')
edit('chapter-05-p037','何のためにするのか自分ではっきり分かり、そうしたいという気持ちがなければ、何もしないことだ。','なぜそうするのかが自分ではっきり分かり、その理由を自分でも実感できるのでなければ、何もしないことだ。')
edit('chapter-05-p039','DがEに半生を','DがEにこれまでの人生を')
edit('chapter-05-p039','心を動かされたE','情に厚いE')
for leaf in ('p54','p56','p57'):
 edit(f'import-figure-{leaf}-text-02','ルーシー','リュシー')
for s in d['segments']:
 for token in ('月の昇るころ','月が昇るころ'):
  if token in s.get('translation_ja',''):edit(s['id'],token,'月の出')
for f in d['figures']:
 if '月の昇るころ' in f.get('alt_ja',''):f['alt_ja']=f['alt_ja'].replace('月の昇るころ','月の出')
 if f['id'] in ['import-figure-'+n for n in ('p54','p56','p57')]: f['alt_ja']=f['alt_ja'].replace('ルーシー','リュシー')
edit('chapter-07-p012','その前には、はるか遠くにあるように見えるごく低い砂丘を置き、ヤシの木も遠くにあるように小さく見せる。','低い砂丘がはるか遠くに見え、ヤシの木も遠くに小さく見える。')
edit('chapter-09-s006','この骨抜き鳥','この去勢鶏め')
edit('chapter-09-s033','暖炉は実際に使える作りにする。つまり木の枠を作っておく。','暖炉は書割で済ませず、木枠を組んだ立体の大道具にする。')
edit('chapter-10-s015','アリストファネス','アリストパネス')
edit('chapter-10-s017','『双子』','『メナエクムス兄弟』')
for i in ('039','123','124'):edit('chapter-10-s'+i,'Four Plays 作：Emile Augier','Four Plays by Emile Augier')
edit('chapter-10-s055','Three Comedies 作：Ludvig Holberg','Three Comedies by Ludvig Holberg')
edit('chapter-10-s241','ギルバート・カーマン','ギルバート・カナン（底本では Carman）')
d['provenance']['proper_names_review_evidence']['Gilbert Cannan']='https://www.gutenberg.org/files/36984/36984-h/36984-h.htm'
dom=html.fromstring((work/'clark.html').read_bytes().decode('latin1'))
words={
 '001':('Slowlyandquietly.','Slowly and quietly.'),
 '005':('Slight increaseofspeed andtension.','Slight increase of speed and tension.'),
 '009':('Slowlyrisingtensionand speed.','Slowly rising tension and speed.'),
 '021':('Momentarypause.','Momentary pause.'),
 '024':('Diminuendo.Tense,but quiet.','Diminuendo. Tense, but quiet.'),
 '026':('Slight increaseagain.','Slight increase again.'),
 '029':('Quicklyincreasingrise.\nQuickly.','Quickly increasing rise.\nQuickly.'),
 '039':('Momentof suspense.','Moment of suspense.'),
 '045':('High tensionafter theclimax, andpreparatory toanother climaxlater on.','High tension after the climax, and preparatory to another climax later on.'),
}
for n,(old,new) in words.items():
 i='chapter-05-table-cell-'+n; s=sids[i]
 nodes=dom.xpath(s['source_locations'][0]['xpath'])
 assert len(nodes)==1,(i,s['source_locations'])
 node=nodes[0]
 assert re.sub(r'\s','',node.text_content())==re.sub(r'\s','',new),(i,new,node.text_content())
 edit(i,old,new,'source_text')
for i,anchors in cited.items():
 for item in anchors:
  for span,field in (('source_span','source_text'),('translation_span','translation_ja')):
   if span in item:
    t=item[span]
    assert sids[i][field][t['start']:t['end']]==t['exact'],(i,span,t)
class Dumper(yaml.SafeDumper):
 def ignore_aliases(self,d):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
def scalar(dr,s):return dr.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s and not any(l.endswith(' ') for l in s.splitlines()) else '"')
Dumper.add_representer(str,scalar)
rv=yaml.dump(d,Dumper=Dumper,allow_unicode=True,sort_keys=False,width=168).encode('utf-8')
assert yaml.safe_load(rv)==d
assert len(d['segments'])==1099 and len(d['references'])==412
assert [x['id'] for x in d['segments']]==[x['id'] for x in initial['segments']]
sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')))
from translation_yaml import validate_document
issues=validate_document(d,root)
if issues: raise ValueError('\n'.join(str(i) for i in issues))
assert p.read_bytes()==ob
t=p.with_suffix('.yaml.new');t.write_bytes(rv);t.replace(p)
audit={'previous':sha256(ob).hexdigest(),'current':sha256(rv).hexdigest(),'reviewed_ch4_5_segments':342,'changed':{i:{f:{'before':before[i][f],'after':sids[i][f]} for f in fs} for i,fs in edits.items()},'verified_references':412,'encoding':'UTF-8','when_utc':datetime.now(timezone.utc).isoformat()}
(work/'clark-reviewed-changes-1.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print('updated',len(edits),'segments;',len(d['references']),'references;',sha256(p.read_bytes()).hexdigest())
