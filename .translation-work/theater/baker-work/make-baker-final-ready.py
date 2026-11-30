
from pathlib import Path
from datetime import datetime,timezone
from hashlib import sha256
from collections import Counter
import json,sys,re,yaml
w=Path(__file__).resolve().parent
p=w.parent/'drafts/baker/dramatic-technique-en-ja.yaml'
ob=p.read_bytes()
expected='731c39859c34d8d7931bf0121bd9123386b9c3b622c03fafa17fc0b001dd5be8'
assert sha256(ob).hexdigest()==expected
d=yaml.safe_load(ob);by={z['id']:z for z in d['segments']}
assert len(by)==len(d['segments'])==4423
assert Counter(z['kind'] for z in d['references'])=={'index':695,'note':361}
assert Counter(z['kind'] for z in d['groups'])['table']==39
assert len(d['notes'])==356 and len(d['assets'])==len(d['figures'])==7
f3=json.loads((w/'baker-back-figures-05-07.json').read_text(encoding='utf8'))['items']
for z in f3:
 target=next(e for e in d['provenance']['chapter_9_figure_sources'] if e['figure_id']==z['figure_id'])
 target['prior_publication']=z.get('related_play_edition')
leg=next(z for z in f3 if z['number']==6)
vv=by[leg['figure_id']+'-legend']; e=[];j=[]
for n,z in enumerate(leg['legend']):
 en=z['en']; ja=z['ja']; pp=z['position_ja']; c=z['count']
 if z.get('reading_status')=='uncertain':
  e.append('[partly legible mark]');j.append('〔右手前の小文字は一部判読できないため補わない。〕');continue
 if en=='STEP' and c==2:
  e.extend(['STEP.','STEP']);j.extend(['段〔長椅子区画の奥寄り〕','段〔長椅子区画の手前寄り〕']);continue
 if en=='DOOR' and any(x=='DOOR' for x in e): en='DOOR.'
 e.append(en); j.append(ja+(f'（図中{c}か所）' if c>1 else '')+f'〔{pp}〕')
vv['source_text']='\n'.join(e);vv['translation_ja']='\n'.join(j);vv['translation_status']='partial'
vv['issues']=[dict(kind='unreadable',status='resolved',message_ja='原刊443頁の舞台図、右下の小さな印字1箇所。図像は省略せず、読めない字は補わない。')]
# Actual post-review gaps, including the explicitly guarded cells from earlier chapters.
sid='pg-36580-2011'
for x in d['scope']['known_gaps']:
 if x.get('segment_ids')==['dt-c09b-02-016']:
  x['description_ja']='ヘンダーソン『ヨーロッパの劇作家たち』は、ベイカーの構成案についての説明に要る短句だけ出所を明示して翻訳引用。前置き・批評と原注11は全訳。'
 if '第9章第6図の右下に小文字1点' in x['description_ja']:
  x['segment_ids']=[vv['id'],'dt-c06-hale-act3-04','dt-c07-profligate-printed-01','dt-c07-king-john-r03-c1','dt-c07-king-john-r03-c2']
d['scope']['known_gaps'] += [
 dict(source_id=sid,segment_ids=['dt-c08b-03-014','dt-c08c-07-003'],description_ja='第8章の左右稿の負傷動作および無言の演技例。筋を変えず、実行が可能な具体的な武器動作のつながりだけ両言語で要約。'),
 dict(source_id=sid,segment_ids=[z['id'] for z in d['segments'] if 'dt-c06-windermere-table-' in z['id'] and z['id'].endswith('-c2')],description_ja='第6章『ウィンダミア卿夫人の扇』のアングリン上演版。左のワイルド原作、著者の比較説明および原注を保ち、変更を理解するのに必要な短い台詞・ト書きのみ区別して掲載。')
]
partial={z['id'] for z in d['segments'] if z['translation_status']=='partial' or z['origin']=='source' and z['source_text'] is None}
covered={i for x in d['scope']['known_gaps'] for i in x.get('segment_ids',[])}
rest=sorted(partial-covered)
assert not rest,rest
assert all(z['translation_status'] in ('draft','partial') and z['translation_ja'] for z in d['segments'])
assert not [z['id'] for z in d['segments'] if any(i['status']=='open' for i in z.get('issues',[]))]
for z in d['segments']:
 if z['translation_status']=='draft':z['translation_status']='reviewed'
for r in d['references']:
 assert r['status']=='verified'
# Jurisdiction and bibliographic role are distinct; do not make unresolved third-party versions CC0.
all_sources={z['id']:z for z in d['sources']}
assert d['metadata']['translation_rights']['license_id']=='CC0-1.0'
all_sources['henderson-european-dramatists-1913']['edition']='Archibald Henderson, Cincinnati: Stewart & Kidd Company, first U.S. publication 1913, pp. 175–176; the London issue is separate.'
for k in ('dt-c06-haup-lonely-01','dt-c05-ibsen-faste-01','dt-c08-e-02-050','dt-c09-a-01-005','dt-c06-good-hope-01','dt-c07-brieux-child-01','dt-c02-dumas-01','dt-c08a-04-001'):
 assert by[k]['source_languages'] in (['fr'],['de'],['no'],['nl'],['ru'])
assert by['dt-c08a-02-002']['source_text'] is None and '36件' in by['dt-c08a-02-002']['translation_ja']
assert len([x for x in d['segments'] if x['kind']=='index_entry'])==503
assert len([x for x in d['segments'] if x['section_id'].startswith('dt-appendix-publisher-ad')])==43
assert len([x for x in d['sections'] if x['kind']=='chapter'])==10
sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')))
from translation_yaml import validate_document,content_hash,load_document
t=datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace('+00:00','Z')
d['workflow']=dict(stage='ready',full_review=dict(status='complete',completed_at=t,reviewed_by='ChatGPT（4系統の対訳担当から分離した章別の対照担当・原刊画像・索引別担当と統合担当による変更箇所再対照）',content_sha256=content_hash(d)))
d['provenance']['final_review_scope']=dict(edition='BPL 1919 first edition (paper) + fixed Project Gutenberg witness(s), while select quoted historical originals have independent sources/language',content_authors_and_checkers='All I–X chapter portions and all original notes; distinct draft/reviewers where applicable. Front, 503 grouped index rows, advertised copy, images and localized substitutions checked separately.',translation_review_coverage=['前付・第1・3章・第8章B/D/E','第2・4・5章・第9章C','第6・7章','第8章Aと原注72','第8章C・第10章・第9章B','第9章A・索引3種・広告','図1～4、図5～7・変更範囲の再対照'],source_candidate_sha256=expected,refs=1056,original_notes=356,diagrams=7,tables=39,qualified_segments=len(partial),reader_materials_ja='この版はベイカー自身の論述全10章の訳です。第三者の引用、共訳や版の著作権、不鮮明の一字、再現可能な危害手順について局所の限定を示します。')
err=validate_document(d,w/'release-assets')
if err:print('\n'.join(err[:70]));raise ValueError(len(err))
class Dumper(yaml.SafeDumper):
 def ignore_aliases(self,data):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
def scalar(dr,s):return dr.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s and not any(l.endswith(' ') for l in s.splitlines()) else '"')
Dumper.add_representer(str,scalar)
raw=yaml.dump(d,Dumper=Dumper,allow_unicode=True,sort_keys=False,width=168).encode('utf8')
file=w/'baker-final-ready.yaml';file.write_bytes(raw)
assert load_document(file)==d
stats=dict(yaml_sha256=sha256(raw).hexdigest(),canonical_content_sha256=d['workflow']['full_review']['content_sha256'],reviewed_at=t,scoped_units=len(partial),units=len(d['segments']),footnotes=len(d['notes']),table_groups=39,figures=7,reference_counts={'toc':11,'indexes':684,'footnote_calls':361},archive_edition='Boston Public Library 1919 first edition',source_artifact=str(file))
(w/'baker-final-ready-manifest.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(json.dumps(stats,ensure_ascii=False),flush=True)

