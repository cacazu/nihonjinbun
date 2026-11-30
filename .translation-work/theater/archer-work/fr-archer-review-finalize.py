from pathlib import Path
import yaml,json,hashlib,re
v=json.loads(Path('fr-archer-c11-c14-pairs-afb9fd78.json').read_text(encoding='utf8'))
sha=v['yaml_sha256']; units={u['id']:u for u in v['segments']}
def digest(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
pg=Path('theater-drama-10865.source')
assert digest(pg)=='8885b04b447710403dc53e4b6c7accce05b8270e485e14ddab6b1b420e2f66f8'
raw=pg.read_text(encoding='utf8-sig').splitlines() if False else pg.read_text(encoding='utf-8-sig').splitlines()
def norm(txt):
 return re.sub(r'\s+','',txt.replace('_',''))
source_gaps=[]
for id,u in units.items():
 loc=next(x for x in u['source_locations'] if x['source_id']=='pg-10865-2024')
 a,b=loc['line_start'],loc.get('line_end',loc['line_start'])
 if norm('\n'.join(raw[a-1:b]))!=norm(u['source_text']):source_gaps.append(id)
print('PG exact modulo whitespace and emphasis',len(units)-len(source_gaps),'differences',source_gaps)
mp=Path('../drafts/archer/play-making-en-ja.yaml')
liveb=mp.read_bytes(); current=yaml.safe_load(liveb)
live={u['id']:u for u in current['segments']}
assert all((live[id]['source_text'],live[id]['translation_ja'])==(u['source_text'],u['translation_ja']) for id,u in units.items())
items=[]
for i,line in enumerate(Path('fr-review-c11-14-in-progress.tsv').read_text(encoding='utf-8-sig').splitlines(),1):
 if not line.strip(): continue
 cols=line.split('|');id,a,b,reason=cols[:4]
 field=cols[4] if len(cols)>=5 else 'translation_ja'
 pp=int(cols[5]) if len(cols)>=6 and cols[5] else None
 count=int(cols[6]) if len(cols)>=7 and cols[6] else 1
 a,b=a.replace('\\n','\n'),b.replace('\\n','\n')
 if id=='pm-c12-p024': b='あの下手奥の戸（俳優から見て右奥）'
 u=units[id]
 assert u[field].count(a)==count,(i,id,field,a,u[field])
 if pp:
  assert Path(f'paper-check/fr-review-{pp}.jpg').is_file()
 refs=[r['id'] for r in current.get('references',[]) if r.get('from',{}).get('segment_id')==id and r['from'].get('source_span' if field=='source_text' else 'translation_span')]
 notes=[n['id'] for n in current.get('notes',[]) if any(z.get('segment_id')==id and z.get('source_span' if field=='source_text' else 'translation_span') for z in n['body'])]
 anns=[(j,x['kind'],x['span']['exact']) for j,x in enumerate(u.get('annotations',[])) if (field=='source_text')==(x['side']=='source')]
 item=dict(id=id,field=field,before=a,after=b,match_count=count,reason_ja=reason)
 if pp:item.update(printed_page=pp,pdf_page=pp+14,original_url=f'https://archive.org/details/cu31924026078448/page/n{pp+13}/mode/1up',keep_pg_as_variant=True)
 if id=='pm-c12-p024':item.update(evidence_urls=['https://deriv.nls.uk/dcn23/1201/0175/120101757.23.pdf','https://www.musiccenter.org/media/xabhrvnf/theatre-glossary-assessment.pdf'],printed_page=165,pdf_page=179)
 if id=='pm-c14-p034':item['evidence_urls']=['https://fr.wikisource.org/wiki/Hernani_(Hetzel,_1889)/Acte_IV']
 if id in {'pm-c13-p003','pm-c13-p025','pm-c13-p026'} and field=='translation_ja':item['evidence_urls']=['https://fr.wikisource.org/wiki/Utilisateur:Acélan/Augier']
 if refs or anns or notes:item['span_review']=dict(reference_ids=refs,note_ids=notes,annotations=anns,warning_ja='この側のspanは、文字数の差で位置がずれる場合やexactを置換した場合に、文字列を反映して再計算。')
 items.append(item)
rank={k:i for i,k in enumerate(units)}
items.sort(key=lambda z:(rank[z['id']],z['field']))
for id in dict.fromkeys(i['id'] for i in items):
 for field in ('source_text','translation_ja'):
  u=units[id];txt=u[field]
  for item in [r for r in items if r['id']==id and r['field']==field]:
   assert txt.count(item['before'])==item['match_count'],(id,field,'overlap or reorder')
   txt=txt.replace(item['before'],item['after'])
tbl=dict(original_review_sha256='14a3163c1323a0744dc95eff1eae4fceefd1013ddcf7e7770858f5c63fbc9e9a',snapshot_sha256=sha,revalidated_current_sha256=hashlib.sha256(liveb).hexdigest(),range_by_chapter={str(n):sum(u['section_id']==f'pm-c{n}' for u in units.values()) for n in range(11,15)},reviewed_segment_count=len(units),pg_start_line=4453,pg_end_line=6503,pg_sha256=digest(pg),cornell_pdf_sha256=digest('cu31924026078448.pdf'),pg_normalized_discrepancy_candidates=source_gaps,paper_pages_visually_reviewed=[160,163,165,166,173,177,184,208],non_actions_ja=['初版所蔵冊子の書き込みは印刷本文として採らない。','初版p150・161の自己参照2箇所は親担当の訂正と重複しないよう候補に入れていない。','p165の原刊紙面脚注標識は頁内1、PGは章通し6。現在の連動脚注はPGの章通しを使うため、紙面を根拠に番号だけ置換しない。','作品題のうち紙面のLes Trois Maupin（一致）、Hernani抜粋のAlbatéra、Monroy、De Gorも現物確認。Montaiglin、Tékli、André de Maurillac、Favrolles等は原稿の語形に根拠がない一律変更をしない。','異同注記のある提案はPGの読みを維持可能。固有名・フランス語の誤植は紙面側採用を推奨。'],edits=items)
out=Path('review-c11-14.json')
with out.open('x',encoding='utf8',newline='\n') as f:f.write(json.dumps(tbl,ensure_ascii=False,indent=2)+'\n')
print('edits',len(items),'different ids',len(set(i['id'] for i in items)),'new doc',digest(out))
