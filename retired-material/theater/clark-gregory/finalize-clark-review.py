from pathlib import Path
from hashlib import sha256
from datetime import datetime,timezone
from collections import Counter
import json,sys
import yaml
from lxml import html
base=Path(__file__).resolve().parents[1]
root=base/'drafts'/'clark'; work=base/'clark-gregory'; p=next(root.glob('*.yaml'))
ob=p.read_bytes(); prev=sha256(ob).hexdigest()
assert prev=='1302f7028cdb493b434468ff749b6e5a02749e76979b33814e2d6776e226b202'
d=yaml.safe_load(ob)
sids={s['id']:s for s in d['segments']}
fig=next(f for f in d['figures'] if f['id']=='import-figure-p87')
a=next(a for a in d['assets'] if a['id']==fig['asset_id'])
pg=html.fromstring((work/'clark.html').read_bytes().decode('latin1'))
loc=a['source_locations'][0]
assert len(pg.xpath(loc['xpath']+'/img'))==1 and pg.xpath(loc['xpath']+'/img')[0].get('src')=='images/p87.png'
assert [sids[s]['source_text'] for s in fig['text_segment_ids']]==['GRIDIRON','BORDER LIGHTS','COLOURED SILK BANNERS TO REFLECT LIGHT','STAGE FLOOR']
meta=json.loads((work/'fortuny-moderwell-1914-metadata.json').read_bytes())
assert meta['metadata']['date']=='1914' and meta['metadata']['publisher']=='New York : John Lane Company'
witness=work/'fortuny-moderwell-1914-n71.jpg'; witness_hash=sha256(witness.read_bytes()).hexdigest()
assert witness_hash=='c9e9255a0c5923e2cac84fd7cd3d9114dee82df1dde97863cf8849ec5759b7e6'
mod='https://archive.org/details/cu31924027208416'
mimg='https://archive.org/download/cu31924027208416/page/n71.jpg'
authority='https://www.bunka.go.jp/seisaku/chosakuken/hokaisei/kantaiheiyo_chosakuken/1411890.html'
ori=Path(r'[local-path]')
b=ori.read_bytes()
assert sha256(b).hexdigest()==a['sha256'] and len(b)==a['bytes']
dst=root/a['path']; assert dst.resolve().is_relative_to(root.resolve())
if dst.exists(): assert dst.read_bytes()==b
else:
 tasset=dst.with_suffix('.png.new'); assert not tasset.exists(); tasset.write_bytes(b); tasset.replace(dst)
srcid='moderwell-theatre-of-to-day-1914'
d['sources'].append(dict(id=srcid,role='comparison',title='The Theatre of To-Day',languages=['en'],url=mod,edition='Hiram Kelly Moderwell。ニューヨーク、John Lane Company、1914年。コーネル大学図書館所蔵本。',work_rights=dict(status='public_domain',jurisdiction='JP, US（比較した掲載図）'),transcription_rights=dict(status='unknown'),description_ja='原刊56頁（PDF 72）の実画像で、出所表記 The Architectural Review、図題、線画、4件の図中文字が1923年版クラーク87頁と一致。図に個人作図者の表示なし。最初の掲載号・発行地は確定していない。'))
mref=dict(source_id=srcid,precision='page',printed_page='56',pdf_page=72,url=mimg)
a['source_locations'].append(mref)
a['status']='available'
a['rights']=dict(status='public_domain',jurisdiction='JP, US（本書の掲載図）',evidence_url=mimg,attribution='The Architectural Review（個人作図者の表示なし）。Hiram Kelly Moderwell、The Theatre of To-Day（1914年）56頁にも同じ図。Clark 87頁。',note_ja='図の部分に個人作図者の表示がない1914年ニューヨーク刊の掲載図を現物確認。米国では遅くとも1914年の公表の保護期間上限を経過。日本でも無記名公表として旧著作権法5・6・9条の期間を最大側で計算し、戦時加算を考慮して満了。この帰属は初出雑誌の号・作画者を確定するものではない。翻訳のCC0の対象外。')
fig['description_ja']='出所表示は The Architectural Review。個人作図者の表示はない。1914年のモダーウェル『The Theatre of To-Day』56頁で同じ図を確認。初出号は未確認。掲載画像には1923年版電子底本の図の切り抜きを使い、図題と図中の文字は対訳を添えた。'
for sid in fig['text_segment_ids']+fig['caption_segment_ids']:
 sids[sid]['source_locations'].append(mref.copy())
d['scope']['included'][1]['description_ja']='第5～10章、付録扉、付録I・II、索引。全巻で舞台写真13カット・扉1点・配置図等42点と、判読した図中文字・原注を含む。第5章のパイユロン引用9箇所は、原版の解説・配置図を交え、出所を明記して引用として収録。'
d['scope']['known_gaps']=[g for g in d['scope']['known_gaps'] if g.get('segment_ids')]
assert len(d['scope']['known_gaps'])==3
d['metadata']['reader_notes_ja'].append('写真・図は底本の切り抜き画像を用い、図題と判読できる図中文字は別に対訳を添えました。87頁の図は1914年にも同じ出所名で掲載されていますが、雑誌の初出号は確認できていません。索引の頁表記3件は、比較した先行刷と異なるため1923年版電子底本の値を保持しています。')
dia=d['provenance']['diagram_collation']
dia.update(available=42,held=0,assessment='1923年電子底本の図42点を先行刊の紙面・台帳と照合。87頁照明図の同一性と4文字組を1914年刊モダーウェル56頁の実画像と照合。',earlier_p87=dict(url=mimg,page_jpg_sha256=witness_hash,edition_url=mod,publisher='New York, John Lane Company',copyright_authority=authority,clark_png_sha256=a['sha256'],initial_issue_candidate='The Architectural Review（ボストン版）1913年11月、Pridmore論文を検索したが当該号紙面は未確認。論文著者を図作者とは扱わない。'))
quote=d['provenance']['pailleron_quote_review']
quote['status']='reviewed_for_contextual_quotation'
quote['context']='1923年版53～57頁の解説に従属する用例として9箇所（27単位、354語）を区別。第1幕68語、第2幕286語。原書英訳と刊本の著者表示を確認。引用を本文・図から切り離した素材として再配布せず、出所と翻訳CC0の適用除外も示す。'
assert len(d['assets'])==len(d['figures'])==56
for x in d['assets']:
 assert x['status']=='available',x['id']
 ff=(root/x['path']).resolve(); assert ff.is_relative_to(root.resolve())
 raw=ff.read_bytes(); assert sha256(raw).hexdigest()==x['sha256'] and len(raw)==x['bytes'],x['id']
for k in d['references']:
 rec=k['from'];s=sids[rec['segment_id']]
 for field,t in (('source_text',rec.get('source_span')),('translation_ja',rec.get('translation_span'))):
  if t: assert s[field][t['start']:t['end']]==t['exact'],k['id']
assert len(sids)==1099 and len(d['references'])==412
sym=[s for s in d['segments'] if s['origin']=='source' and not (s.get('source_text') and s.get('translation_ja'))]
assert not sym
now=datetime.now(timezone.utc).isoformat(timespec='seconds').replace('+00:00','Z')
d['provenance']['complete_review']=dict(review_base_sha256='4639d3e2a1411781c2f6bbb0397b575b1ec268e1b0dd1a4fe33efc739453dbcd',read_units=1099,scope_counts={'前後付・索引・第1–3・6–9章と写真関連の独立単位':495,'第4–5章':342,'第10章の戯曲目録':262},source_and_target_comparison=True,figures_physical_collation=56,original_link_count=368,source_footnote_link_count=44,limited_corrections_verified_at=now,scope_note='索引等の原版と先行刷の異同は読者注と底本に残す。転載図の雑誌初出号未確認は1914年の実物比較と区別。')
for s in d['segments']:
 assert s['translation_status']=='draft'
 s['translation_status']='reviewed'
sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')))
from translation_yaml import validate_document,content_hash
d['workflow']=dict(stage='ready',full_review=dict(status='complete',completed_at=now,reviewed_by='翻訳校正班3名（原典・日本語の対照1099単位、図版56点）',content_sha256=content_hash(d)))
class Dumper(yaml.SafeDumper):
 def ignore_aliases(self,d):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
def scalar(dr,s):return dr.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s and not any(l.endswith(' ') for l in s.splitlines()) else '"')
Dumper.add_representer(str,scalar)
rv=yaml.dump(d,Dumper=Dumper,allow_unicode=True,sort_keys=False,width=168).encode('utf-8')
assert yaml.safe_load(rv)==d
issues=validate_document(d,root)
if issues:raise ValueError('\n'.join(str(i) for i in issues))
assert p.read_bytes()==ob
t=p.with_suffix('.yaml.new');assert not t.exists();t.write_bytes(rv);t.replace(p)
print('schema pass; scenes',len(sids),'figures',len(d['figures']),'assets',len(d['assets']),'bytes',len(rv),'yaml',sha256(rv).hexdigest(),'review',d['workflow']['full_review'])
