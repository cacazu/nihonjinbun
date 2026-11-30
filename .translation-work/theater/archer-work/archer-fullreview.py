from pathlib import Path
import yaml,sys,hashlib,collections,re,json,difflib,datetime,copy
work=Path(__file__).resolve().parent;repo=work.parents[2];file=work.parent/'drafts/archer/play-making-en-ja.yaml'
def sha(x):return hashlib.sha256(x).hexdigest()
def page(n): return {'source_id':'chapman-hall-london-1912','precision':'page','printed_page':str(n),'pdf_page':n+14,'url':f'https://archive.org/details/cu31924026078448/page/n{n+13}/mode/1up'}
def sigread(path):return json.loads(path.read_bytes())
original=file.read_bytes();b=yaml.safe_load(original);by={s['id']:s for s in b['segments']};refs=b['references'];edits=[];variants=[]
def update_text(s,side,old,new):
 field='source_text' if side=='source' else 'translation_ja'
 v=s[field]
 assert old and old in v,(s['id'],old,v[:80])
 a=v.index(old);z=a+len(old);w=v[:a]+new+v[z:]; ds=len(new)-len(old)
 spans=[ann['span'] for ann in s.get('annotations',[]) if ann.get('side')==side]
 for r in refs:
  f=r['from']
  if f['segment_id']==s['id'] and side+'_span' in f:spans.append(f[side+'_span'])
 for at in s.get('attributions',[]):
  if side+'_span' in at:spans.append(at[side+'_span'])
 def pos(k,atEnd):
  if k<=a:return k
  if k>=z:return k+ds
  for tag,i,j,ni,nj in difflib.SequenceMatcher(None,old,new,autojunk=False).get_opcodes():
   if i<k-a<=j:
    if tag=='equal':return a+ni+k-a-i
    return a+(nj if atEnd else ni)
  raise AssertionError((s['id'],k))
 for sp in spans:
  i,j=sp['start'],sp['end'];assert sp.get('exact',v[i:j])==v[i:j]
  ii,jj=pos(i,False),pos(j,True);assert 0<=ii<jj<=len(w),(s['id'],side,sp,new)
  sp.update(start=ii,end=jj,exact=w[ii:jj])
 s[field]=w;edits.append((s['id'],side,old[:62],new[:62]))
def edit(id,old,new):update_text(by[id],'translation',old,new)
def canonical(id,changes,p,description):
 s=by[id];pl=page(p);pg=next(q.copy() for q in s['source_locations'] if q['source_id']=='pg-10865-2024')
 for a,z in changes:update_text(s,'source',a,z)
 s['source_locations']=[pl]+[q for q in s['source_locations'] if q.get('source_id')!=pl['source_id'] or q.get('pdf_page')!=pl['pdf_page']]
 s['source_variants']=[{'kind':'comparison','text':' / '.join(a for a,z in changes),'source_locations':[pg],'description_ja':description}];variants.append(id)
kanj='〇一二三四五六七八九十'
def kan(n):return kanj[n] if n<=10 else ('十' if n<20 else '二十') + (kanj[n%10] if n%10 else '')
def span(text,lit,at=None):
 i=text.index(lit) if at is None else at
 assert text[i:i+len(lit)]==lit
 return {'start':i,'end':i+len(lit),'exact':lit}
def addref(s,key,sourceterm,jaterm,target,si=None,ji=None):
 k=s['id']+'-x-'+key
 if any(r['id']==k or (r['from']['segment_id']==s['id'] and r['to']['id']==target and r['from'].get('source_span',{}).get('exact')==sourceterm) for r in refs):return
 refs.append({'id':k,'kind':'cross_reference','origin':'source','from':{'segment_id':s['id'],'source_span':span(s['source_text'],sourceterm,si),'translation_span':span(s['translation_ja'],jaterm,ji)},'to':{'type':'segment','id':target},'status':'verified','evidence':s['source_locations'][:1]})
review=sigread(work/'review-parent-c18-23.json')
for id,changes in review['fixes'].items():
 for a,z in changes:edit(id,a,z)
titles=review['book_titles'].copy();titles.update({h['old']:h['new'] for h in sigread(work/'endmatter-1912/archer-title-harmonizations.json')})
titles.update({'橋を築く人':'橋を架ける男','成り上がりたち':'成り上がり者たち','家を整えて':'整った家庭','紋章の汚点':'紋章のしみ'} if False else {'橋を築く人':'橋を架ける男','成り上がりたち':'成り上がり者たち','家を整えて':'整った家庭'})
for s in b['segments']:
 if not re.match(r'pm-c\d\d',s['id']):continue
 for a,z in titles.items():
  a,z='『'+a+'』','『'+z+'』'
  if a!=z:
   while a in s['translation_ja']: edit(s['id'],a,z)
 for a,z in [('ポーラ・タンクレー','ポーラ・タンカレー')]:
  while a in s['translation_ja']:edit(s['id'],a,z)
canonical('pm-c06-n11-body',[('worth nothing','worth noting')],81,'原刊81頁脚注3の reading を採用。ここには電子版の異読を示す。')
canonical('pm-c09-p018',[('stumblings and tumblings','stumblings and fumblings')],131,'原刊131頁の fumblings（手探り）を採用。電子版では tumblings。')
canonical('pm-c10-n01-body',[('Alexandra Dumas pere, those','Alexander Dumas père, chose'),('Henri III et','Henri III. et'),('The Due de Guise','The Duc de Guise')],137,'原刊137頁脚注1に従う。章内の注番号は電子版。')
canonical('pm-c14-p034',[("Couvrons nous, grands d'Espagnol","Couvrons nous, grands d’Espagne !—")],208,'原刊208頁の引用に従う。PGに語末・句読の異同。')
canonical('pm-c19-p004',[('It shew little art','It shews little art')],254,'原刊254頁のドライデン引用に従い、電子版の脱字と区別。')
canonical('pm-c22-p008',[('a more pedantic term','a mere pedantic term')],288,'原刊288頁実物は mere で、意味を区別する。')
canonical('pm-c23-p012',[('Obscurity and precocity','Obscurity and preciosity')],298,'原刊298頁の preciosity（気取った言い回し）を採用。PGは precocity（早熟）に置き換わっている。')
# Other directly checked original readings from the final independent collation.
rs=by['pm-c23-n02-body']['source_text'];wrong=next(t for t in ['Stratford','Strafford'] if t in rs)
if wrong!='Strafford': canonical('pm-c23-n02-body',[(wrong,'Strafford')],303,'ブラウニング作品名は原刊303頁の Strafford を採る。')
canonical('pm-c23-n06-body',[('Act in, Scene 10','Act iii., Scene 10')],307,'原刊307頁の幕・場の表示に従う。')
s=by['pm-c23-n06-body'];s['translation_ja']+='〔訳注：1889年は本書原刊の記載。この作品のコメディ＝フランセーズ初演は1882年。同座の公演史・シュザンヌ・ライシャンベールの記録を参照。〕'
b['provenance']['editorial_evidence']={'les_corbeaux_first_performance':'https://www.comedie-francaise.fr/artistes/suzanne-reichenberg','london_1912_cornell':'https://archive.org/details/cu31924026078448','archer_biography':'https://www.npg.org.uk/collections/search/portrait/mw146102/William-Archer','copyright_jp':'https://laws.e-gov.go.jp/law/345AC0000000048'}

canonical('pm-c11-n01-body',[('p. 115','p. 137')],150,'自著への頁参照。PGの115頁ではなく、1912年原刊150頁脚注の137頁に従う。')
edit('pm-c11-n01-body','原書115頁','原刊137頁')
canonical('pm-c12-n05-body',[('118, 240','140, 279')],161,'自著への頁参照。PGの118、240頁と原刊161頁脚注2の140、279頁を区別し、ロンドン版に従う。')
edit('pm-c12-n05-body','原書一一八頁、二四〇頁','原刊140頁、279頁')
canonical('pm-c09-n01-body',[('elsewhere dealt with.','elsewhere dealt with. See p. 10.')],121,'初版121頁脚注1に印刷され、電子翻刻から脱落した自著参照 See p. 10. を補う。')
by['pm-c09-n01-body']['translation_ja']+=' 原刊10頁参照。'
paper={int(p['printed_page']):p for p in sigread(work/'endmatter-1912/archer-printed-pages-to-pg.json')['pages']}
for id,p,j,target in [('pm-c09-n01-body',10,'10頁','pm-c01-p009'),('pm-c11-n01-body',137,'137頁',None),('pm-c12-n05-body',140,'140頁',None),('pm-c12-n05-body',279,'279頁',None)]:
 addref(by[id],'page-'+str(p),str(p),j,target or paper[p]['draft_segment_id'])
def sourceappend(id,citation,ja,jav,pg,description):
 s=by[id];s.setdefault('source_variants',[]).append(dict(kind='comparison',text=citation,description_ja=description,source_locations=[page(pg)]))
def extref(id,src,ja,target):
 s=by[id]
 # Roman numerals should not be matched as the start of a longer Roman numeral.
 if re.fullmatch(r'[IVXL]+',src): si=next(m.start() for m in re.finditer(r'\b'+src+r'\b',s['source_text']))
 else:si=s['source_text'].index(src)
 for r in refs:
  f=r['from'];v=f.get('source_span',{})
  if f['segment_id']==id and (r['to'].get('id')==target and v.get('start',-1)<=si<v.get('end',-1) or v.get('start',-1)<=si<v.get('end',-1)):return
 addref(s,'ch-'+target.replace('pm-',''),src,ja,target,si)
def fix_edits(reviewid,items):
 for id,a,z in items:
  if any(a==t for t in ['『一副の眼鏡』','『キャンディダ』','『陽気なクエックス卿』']):continue  # retain titles actually adopted in final book / endmatter
  if a in by[id]['translation_ja']:
   if id=='pm-c16-p006': z='物事を捉える知力や人物を描き出す力では、二人の作家は比較にならない。'  # English does not name the superior writer in this particular sentence.
   edit(id,a,z)
  elif z not in by[id]['translation_ja']:raise AssertionError((reviewid,id,a))
fr=sigread(work/'chapter18-23/archer-review-front-c01-c07.json')
fix_edits('front05',[(i['id'],i['old_ja'],i['new_ja']) for i in fr['verified_text_changes']])
for i in fr['recommended_internal_references']:extref(i['id'],i['source_phrase'],i['ja_phrase'],i['recommended_target'])
f15=sigread(work/'review-c15-17.json')
fix_edits('15-17',[(v['id'],v['before'],v['after']) for v in f15['edits']])
for q in f15['cross_reference_recommendations']:
 extref(q['from_segment_id'],q['source_exact'],q['translation_exact'],q['to_segment_id'])

f08=sigread(work/'review-c08-10.json')
for v in f08['issues']:
 id,a,z=v['id'],v['from'],v['to']
 if id=='pm-c09-n01-body' or (id=='pm-c10-n01-body' and v['key']=='source_text'):continue
 if v['key']=='source_text':canonical(id,[(a,z)],int(v['paper']['printed_page']),v['reason'])
 else:fix_edits('8-10',[(id,a,z)])
for q in f08['add_reference_candidates']:
 if q['segment_id']=='pm-c09-n01-body':continue
 extref(q['segment_id'],q['source_exact'],q['translation_exact'],q['to']['id'])
for s in b['segments']:
 if not re.match('pm-c[0-9]{2}',s['id']):continue
 for a,z in [('『陽気なクエックス卿』','『陽気なクウェックス卿』'),('『陽気なクエクス卿』','『陽気なクウェックス卿』'),('『王位を狙う者たち』','『王位を争う者たち』')]:
  while a in s['translation_ja']:edit(s['id'],a,z)

f11=sigread(work/'review-c11-14.json')
group=collections.defaultdict(list)
for v in f11['edits']:
 if v['field']=='translation_ja':fix_edits('11-14',[(v['id'],v['before'],v['after'])])
 elif v['id']!='pm-c14-p034':group[(v['id'],int(v['printed_page']))].append(v)
for (id,pn),g in group.items():
 canonical(id,[(v['before'],v['after']) for v in g],pn,' '.join(v['reason_ja'] for v in g))
if by['pm-c14-p032']['translation_ja'].count('*')==5:edit('pm-c14-p032',by['pm-c14-p032']['translation_ja'],'*       *       *')

# Remaining explicitly numbered references are within this book unless the phrase identifies a different work.
romans=['','I','II','III','IV','V','VI','VII','VIII','IX','X','XI','XII','XIII','XIV','XV','XVI','XVII','XVIII','XIX','XX','XXI','XXII','XXIII']
for s in b['segments']:
 if not re.match(r'pm-c[0-9]{2}',s['id']) or s['kind'] not in ('paragraph','note_body'): continue
 for m in re.finditer(r'\bChapter(?:s)?\s+([IVXL]+)\b(?:\s+and\s+([IVXL]+)\b)?',s['source_text']):
  for g in (1,2):
   if not m[g] or m[g]=='I':continue
   num=romans.index(m[g]);target=f'pm-c{num:02}-number'
   for lit in (f'第{num}章',f'第{kan(num)}章'):
    if lit in s['translation_ja']:
     if not any(r['from']['segment_id']==s['id'] and r['from'].get('source_span',{}).get('start',10**7)<=m.start(g)<r['from'].get('source_span',{}).get('end',-1) for r in refs):
      addref(s,'chapter-'+str(num),m[g],lit,target,m.start(g))
     break
# Identify the independent mechanical source trace without confusing it with verbatim print typography.
paper_sha='95122bfa13e26ae67c2c2eea4e505ddd983ce2cec3270371ffd85b6deece781c';pg_sha='8885b04b447710403dc53e4b6c7accce05b8270e485e14ddab6b1b420e2f66f8'
assert sha((work/'cu31924026078448.pdf').read_bytes())==paper_sha
pgraw=(work/'theater-drama-10865.source').read_bytes();assert sha(pgraw)==pg_sha
b['sources'][0]['sha256']=paper_sha
b['sources'][0]['description_ja']='1912年ロンドン刊。前付・巻末の直接転記・対訳、本文・原注の対校および原刊頁参照の底本。PDFはコーネル大学図書館所蔵本のスキャン。'
b['sources'][0]['work_rights']['evidence_url']='https://www.npg.org.uk/collections/search/portrait/mw146102/William-Archer'
b['sources'][1]['transcription_rights'].update(license_id='LicenseRef-Project-Gutenberg',license_url='https://www.gutenberg.org/policy/license.html')
rights='CC0 1.0はアーチャー自身の文章の日本語新訳・本版独自の訳注に適用し、先行戯曲・詩・劇評などの引用原文とその訳、底本画像、第三者の資料に及ぶ権利を主張しない。'
b['metadata']['translation_rights'].update(note_ja=rights,attribution='日本人文（AIによる新訳）')
tr=next(c for c in b['metadata']['contributors'] if c['roles']==['translator'])
tr.update(name_ja='日本人文（AIによる新訳）',name_original=None);tr.pop('url',None)
b['sources'][1]['description_ja']='電子本文の固定転記。折返し・強調・注番号を整理し、巻末寄せの原注を本文マーカーと接続。ロンドン版でない本文内頁数と明らかな転記・句読の異同は原刊を優先し、差は記す。'
b['scope']['included']=[{'source_id':b['sources'][0]['id'],'description_ja':'ロンドン1912年刊の略扉、標題紙、献辞、著者前書き、目次、全5部23章と原注、書誌案内（313–316頁）、索引（317–322頁・513項）、原刊の印刷者表示を収録。索引では原刊の参照順と数値を保つ。'},{'source_id':b['sources'][1]['id'],'description_ja':'本文の固定電子翻刻の非空行を収録範囲で対応づけ、初版を参照して校合。章内の注番号は原刊の頁ごとの番号と異なる。電子翻刻の技術的な星印は原刊本文の段間・注の区切りと区別し、原典の句・例示に含まれる星印は保持する。'}]
b['scope']['known_gaps']=[]
b['provenance']['editorial_evidence'].update({'henri_lavedan':'https://www.academie-francaise.fr/les-immortels/henri-lavedan','george_bernard_shaw':'https://www.npg.org.uk/collections/search/person/mp04075/george-bernard-shaw','arthur_pinero':'https://www.npg.org.uk/collections/search/person/mp03569/sir-arthur-wing-pinero','edward_sheldon':'https://ead-pdfs.library.yale.edu/3794.pdf'})
b['provenance']['citation_policy_ja']='戯曲・劇評などの短い例はアーチャーの批評本文と直結した範囲で、原刊に記された作品名・発言者を伴って示す。現代の訳文・後代の解説を転用せず、別個の素材として再掲しない。日本法の引用、翻訳、出所明示（32条、47条の6、48条）と著作物ごとの保護期間を区別した。'
b['provenance']['reading_order_note_ja']='前付は1912年ロンドン版の略扉、標題紙、献辞、著者前書き、原刊目次の順。Dover版用序・Boston版の組版は採用しない。本文の基礎にしたPG転記は初版の複製ではないため、復元した原刊の字句や自己参照は紙面の根拠を個別に記す。小山内薫『戯曲作法』（1918年）は梗概で、本書の対訳底本ではない。'
# Exact line coverage and the full structural / references checks after correction.
lines=pgraw.decode('utf-8-sig').splitlines();counts=collections.Counter()
for s in b['segments']:
 assert s['source_text'].strip() and s['translation_ja'].strip(),s['id']
 for l in s.get('source_locations',[]):
  if l.get('source_id')=='pg-10865-2024' and 'line_start' in l:
   counts.update(i for i in range(l['line_start'],l.get('line_end',l['line_start'])+1) if lines[i-1].strip() and 105<=i<=9543)
assert {k for k,v in counts.items() if v!=1}==set() and set(counts)=={i for i in range(105,9544) if lines[i-1].strip()}
# Front matter / two part III leaves independently compared.
assert by['pm-b03-number']['source_text']=='BOOK III' and by['pm-b03-heading']['source_text']=='THE MIDDLE' and '中盤' in by['pm-b03-heading']['translation_ja']
assert len(b['segments'])==1378 and len(b['notes'])==117 and len(b['sections'])==96
all_ids=[v['id'] for k in ('segments','sections','references','notes') for v in b[k]];assert len(set(all_ids))==len(all_ids)
noteids={v['id'] for v in b['notes']}; secids={v['id'] for v in b['sections']}
for r in refs:
 f=r['from'];s=by[f['segment_id']]
 for key,st in [('source_span','source_text'),('translation_span','translation_ja')]:
  if key in f:
   sp=f[key];assert s[st][sp['start']:sp['end']]==sp['exact'],r
 dest=r['to'];assert dest['id'] in (noteids if dest['type']=='note' else (secids if dest['type']=='section' else by)),r
assert all(any(r['to']=={'type':'note','id':n['id']} for r in refs) for n in b['notes'])
idx=[v for v in b['segments'] if v['kind']=='index_entry'];assert len(idx)==513
ixrefs=[r for r in refs if r['from']['segment_id'].startswith('pm-idx-') and r['from'].get('source_span',{}).get('exact','')[:1].isdigit()]
assert len(ixrefs)==1263,(len(ixrefs),[x['id'] for x in ixrefs[:4]])
from datetime import datetime,timezone
sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')));from translation_yaml import content_hash,validate_document
for s in b['segments']:s['translation_status']='reviewed'
b['provenance']['review_coverage']={'chapters':23,'parts':5,'nonblank_pg_body_lines':len(counts),'bibliographical_and_index_units':628,'index_entries':513,'index_printed_references':len(ixrefs),'primary_footnotes':len(noteids),'source_wording_or_number_corrections':variants}
b['workflow']={'stage':'ready','full_review':{'status':'complete','completed_at':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'reviewed_by':'翻訳・校正担当。前付・各部・全23章の原文対訳を分担再読し、原注117件、初版巻末628単位および頁参照1,263件を紙面・固定原文と突合。','content_sha256':content_hash(b)}}
issues=validate_document(b)
assert not issues,issues[:8]
class D(yaml.SafeDumper):
 def ignore_aliases(self,data):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
def strrep(d,s):
 return d.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s and not any(l.endswith(' ') for l in s.splitlines()) else None)
D.add_representer(str,strrep)
rv=yaml.dump(b,Dumper=D,allow_unicode=True,sort_keys=False,width=8000).encode()
assert yaml.safe_load(rv)==b
print('CHECK',len(b['segments']),len(b['sections']),len(b['notes']),len(refs),len(counts),len(ixrefs),'edits',len(edits),'bytes',len(rv),sha(rv),flush=True)
if '--apply' in sys.argv:
 assert '--all-reviews' in sys.argv and original==file.read_bytes()
 tmp=file.with_suffix('.yaml.reviewing');assert not tmp.exists();tmp.write_bytes(rv);tmp.replace(file)
