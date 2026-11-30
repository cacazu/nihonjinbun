from pathlib import Path
from hashlib import sha256
import json,os,sys,re,unicodedata
import yaml
base=Path(__file__).resolve().parents[1]
root=base/'drafts'/'clark'
p=next(root.glob('*.yaml'))
data=yaml.safe_load(p.read_bytes())
before=sha256(p.read_bytes()).hexdigest()
assert before=='67e512d56399819365dcf4732bff242b5a499186772cf2d414de773c0a7cfd2e'
raw=Path(r'[local-path]')
record=json.loads((raw/'inventory-reviewed-42.json').read_text(encoding='utf-8'))
assert len(record)==42
assets={a['id']:a for a in data['assets']}
fg={Path(assets[f['asset_id']]['path']).name:f for f in data['figures']}
sg={s['id']:s for s in data['segments']}
kept=[]
unresolved=[]
jpqa='https://www.bunka.go.jp/seisaku/chosakuken/hokaisei/kantaiheiyo_chosakuken/1411890.html'
uscirc='https://www.copyright.gov/circs/circ15a.pdf'
def normal(t): return re.sub(r'[.\s]', '',unicodedata.normalize('NFKC',t.lower()))
def dest_binary(f,b):
 dst=root/f
 dst.parent.mkdir(parents=True,exist_ok=True)
 if dst.exists(): assert dst.read_bytes()==b
 else: dst.write_bytes(b)
 assert hashlib and dst.read_bytes()==b
# 'hashlib' is not used; image dimensions and decoded bytes are independently checked by the shared validator.
def save_data(name,b):
 dst=root/name
 dst.parent.mkdir(parents=True,exist_ok=True)
 if dst.exists(): assert dst.read_bytes()==b
 else: dst.write_bytes(b)
 assert dst.read_bytes()==b
for v in record:
 name=v['filename']; f=fg[name]; a=assets[f['asset_id']]
 assert a['status']=='planned'
 bases=v['rights'].pop('basis_sources',[])
 issue_by_name={
  'p46.png': '『嘘つきたち』第4幕の図。1909年サミュエル・フレンチ特別版の原刊124頁（見開きで該当図に照合）。扉の劇著作権者は劇作家ヘンリー・アーサー・ジョーンズ。図に個別署名なし。別人の権利と無名公表による満了を確認中。',
  'p49a.png': '『嘘つきたち』第3幕の図。1909年サミュエル・フレンチ特別版の原刊78頁（見開きで該当図に照合）。扉の劇著作権者は劇作家ヘンリー・アーサー・ジョーンズ。図に個別署名なし。別人の権利と無名公表による満了を確認中。',
  'p87.png': '「The Architectural Review」転載。先行ボストン刷87頁でも同図、誌名以外の作画者・掲載号・発行地表示なし。原掲載と日本での権利を確認中。',
  'p90.png': 'アイリッシュ・プレイヤーズによるグレゴリー『月の昇るころ』の上演を示した図。先行ボストン刷90頁・1923年電子版とも図に署名なし。本文は大まかな配置を示す略図と述べる。執筆時のクラーク側の作図か上演資料転用かを追加確認中。',
  'p101.png': '『遠くの姫君』の上演用見取り図。先行ボストン刷101頁にも同図、図に署名なし。台本どおりの写実装置とは別のこの略式配置をクラークは実際に利用された例とする。上演資料や作図者を追加確認中。'}
 rec={k:v['rights'][k] for k in ('status','jurisdiction','attribution','evidence_url','note_ja') if k in v['rights']}
 if name in issue_by_name:
  a['rights']={'status':'unknown','jurisdiction':'JP','evidence_url':rec['evidence_url'],'attribution':rec.get('attribution','Barrett H. Clark, How to Produce Amateur Plays'),'note_ja':issue_by_name[name]}
  unresolved.append(f['id'])
  continue
 assert v['use_recommendation'] in ['include','include_with_attribution']
 actual={normal(sg[k]['source_text']) for k in f.get('text_segment_ids',[])}
 inventory={normal(t['source_text']) for t in v['figure_labels']}
 assert actual==inventory,(name,actual,inventory)
 c=v['comparison']; loc=a['source_locations'][0]
 assert loc['printed_page']==v['print_page']
 a['source_locations'].append(dict(source_id='clark-1921-scan',precision='page',printed_page=v['print_page'],pdf_page=c['pdf_page_1_based'],url=c['evidence_url']))
 b=(raw/name).read_bytes()
 assert v['sha256']==sha256(b).hexdigest() and len(b)==v['byte_count']
 save_data(a['path'],b)
 a.update(status='available',bytes=len(b),sha256=v['sha256'],width=v['width_px'],height=v['height_px'],rights=rec)
 if not f['alt_ja']:
  desc=(
  '人物の位置と移動を示す舞台平面図。' if name in ['p49b.png','p50.png','p51a.png','p51b.png','p52.png','p53.png','p54.png','p56.png','p57.png'] else
  '舞台を上から見た配置図。' if v['volume_chapter'] in {'IV','V'} else
  'クラークの舞台装置の説明に添えられた図。')
  if f.get('text_segment_ids'):
   desc+='図中に「'+'」「'.join(sg[x]['translation_ja'] for x in f['text_segment_ids'][:3])+'」など。'
  f['alt_ja']=desc
 kept.append(a['id'])
assert len(kept)==37 and len(unresolved)==5
data['scope']['known_gaps'].append(dict(source_id='pg-39973-1923',figure_ids=unresolved,description_ja='第4・5・8・9章の図5件は再配布条件を確認中。原刊の位置と判読した図中文字を保持。'))
data['provenance']['diagram_collation']=dict(available=37,held=5,source_url='https://archive.org/details/howtoproduceamat00clarrich',original_pg=data['sources'][0]['url'],assessment='1921年刷との目視照合台帳と対応。図中文字の一定の略記・句点差は既存訳の読みを維持。')
class Dumper(yaml.SafeDumper):
 def ignore_aliases(self,d):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
def scalar(dr,s):return dr.represent_scalar('tag:yaml.org,2002:str', s,style='|' if '\n' in s and not any(l.endswith(' ') for l in s.splitlines()) else '"')
Dumper.add_representer(str,scalar)
raw_yaml=yaml.dump(data,Dumper=Dumper,allow_unicode=True,sort_keys=False,width=168).encode('utf-8')
assert yaml.safe_load(raw_yaml)==data
sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')))
from translation_yaml import validate_document
err=validate_document(data,root)
if err:
 print('\n'.join(err));raise SystemExit(2)
assert sha256(p.read_bytes()).hexdigest()==before
t=p.with_suffix('.yaml.new');t.write_bytes(raw_yaml);t.replace(p)
print('Saved',p.name,'SHA256',sha256(p.read_bytes()).hexdigest(),'available',len(kept),'held',len(unresolved),'figures',len(fg),'units',len(sg))
