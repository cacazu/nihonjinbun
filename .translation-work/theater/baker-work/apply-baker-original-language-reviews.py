
from pathlib import Path
from hashlib import sha256
import re,sys,json
w=Path(__file__).resolve().parent
t=(w/'restore-baker-rights-review.py').read_text(encoding='utf8')
pre=t[:t.index('a8=[]')].replace("52ec3bc4b6f11e79480bb738dce48d17ad0c486d50af9d999792d14b26d67a0c","0812a6b15111aa0f2e8776b04ae00ff917799143705dffe30e2a853281d1b42b")
exec(pre)
from lxml import html
def add_source(i,title,ed,u,lang,note,status='public_domain',h=None):
 assert i not in {r['id'] for r in d['sources']}
 rr=dict(status=status,jurisdiction='日本・米国',note_ja=note)
 if h:rr['evidence_url']=h
 d['sources'].append(dict(id=i,role='comparison',title=title,languages=[lang],url=u,edition=ed,work_rights=rr,transcription_rights=dict(status='unknown')))
def note_marker(i,j):
 z=by[i]; ns=re.findall(r'［(\d+)］',z['translation_ja'])
 nr=[(f, f.get('translation_span',{}).get('exact')) for f in ref_index[i]]
 for r,m in nr:
  if not m:continue
  if m not in j:j+=m
  r['translation_span']=span(j,m)
  r.pop('source_span',None)
 return j
def replace_lang(i,s,j,lang,l,author,evidence):
 z=by[i]; j=re.sub(r'(?<!［)\[(\d+)\]',lambda m:f'［{m[1]}］',j)
 j=note_marker(i,j)
 z.update(source_text=s,source_languages=[lang],source_locations=[l]+z['source_locations'],translation_ja=j)
 z.pop('annotations',None); z.pop('attributions',None); z.pop('source_alignment',None)
 author_spans(z,author,evidence)
 return z
def ednote(target,i,j,u=None):
 z=by[target]; v=dict(id=i,section_id=z['section_id'],kind='paragraph',origin='translator',source_text=None,source_languages=[],source_locations=z['source_locations'],translation_ja='〔編注：'+j+'〕',translation_status='draft')
 d['segments'].insert(next(k for k,x in enumerate(d['segments']) if x['id']==target),v)
 by[i]=v
def check_file(f,hex=None):
 a=(w/f).read_bytes();actual=sha256(a).hexdigest()
 if hex:assert actual==hex
 return json.loads(a.decode('utf8')),actual
du,ds=check_file('baker-c02-dumas-fils-1872-fr-ja.json','950cfb8ab04ebe051da8fdf3a868a8afdeb491d54e9470cccf0932a16ac3c383')
duid=du['source_id']
add_source(duid,du['title'],du['edition'],du['url'],'fr','原作者小デュマ1895年没。1872年パリ刊原劇の日本・米国保護期間は満了。ベイカー採録の無署名英訳とは区別。',h=du['title_image'])
assert len(du['rows'])==30
for v in du['rows']:
 ii=v['id'];assert ii.startswith('dt-c02-dumas-')
 pp=v['page'];u='https://archive.org/details/laprincessegeorg00duma/page/'+v['image_leaf']+'/mode/1up'
 replace_lang(ii,v['source_text'],v['translation_ja'],'fr',dict(source_id=duid,precision='page',printed_page=str(pp),url=u),'アレクサンドル・デュマ・フィス','1872年パリ刊初期原劇。この部分は1919年ベイカー採録の英訳ではなく、同じ範囲の仏語から独立に訳した。')
ednote('dt-c02-dumas-01','dt-c02-dumas-fr-editorial','以下はベイカーが英語で示す範囲を、小デュマ『ラ・プランセス・ジョルジュ』の1872年パリ刊原劇から訳し直した。場所はフランス語でサン＝ラザール通りとあり、ベイカー掲載の英語版とは異なる。')
d['scope']['known_gaps']=[a for a in d['scope']['known_gaps'] if not a['description_ja'].startswith('デュマ・フィスのフランス語原作とは別に')]
for i in ('dt-index-quotations-095','dt-index-quotations-096'):
 x=by[i]['translation_ja']
 for f in ('ジョルジュ公爵夫人','ジョルジュ侯爵夫人','ジョルジュ王妃','ジョルジュ公妃','ジョルジュ妃','ジョルジュ姫'):
  if f in x:editspan(i,'translation_ja',f,'ラ・プランセス・ジョルジュ')
 for z in d['segments']:
  if z['id'] in ('dt-c02-dumas-fr-editorial',):continue
  if 'ジョルジュ公爵夫人' in z['translation_ja']:
   editspan(z['id'],'translation_ja','ジョルジュ公爵夫人','ラ・プランセス・ジョルジュ')
faste,fs=check_file('review-ch05-english.json','594fb9876a409e112027d54527f0bf9b18f09a2a14a898cc7927681028e28b67')
f=faste['rights_review'];ff='ibsen-letter-jonas-lie-1900'
add_source(ff,f['source_title'],'Norwegian original, Jan 15, 1900 letter to Jonas Lie (historical author text)',f['source_url'],'no','ヘンリック・イプセン（1906年没）本人の書簡。1905年のローラヴィク・モリソン英訳と現代訳注は別。',h=f['source_url'])
for v in f['units']:
 assert not v['publish_original_english']
 q1=replace_lang(v['id'],v['source_text_no'],v['translation_ja'],'no',dict(source_id=ff,precision='work',url=f['source_url']),'ヘンリック・イプセン',f['source_note_ja'])
 q1['source_locations'].append(booksrc(v['bpl_printed_page_start']))
ednote(f['units'][0]['id'],'dt-c05-ibsen-faste-editorial','ベイカーが英語の『イプセン書簡集』236頁から引用する部分を、1900年1月15日ヨーナス・リー宛のノルウェー語原文から新たに訳した。')
gd,gh=check_file('baker-c08e-ibsen-gosse-original-retranslation.json','c3ad3671fed80f9ffe8f78b65e1ab0fe42bd7b1dfbcc09c28f57c57bf7e850fd')
gdoc=html.fromstring((w/'ibsen-18740115-gosse-uio.htm').read_text(encoding='utf8'))
gs=next(' '.join(x.text_content().split()) for x in gdoc.xpath('//*[contains(concat(" ", normalize-space(@class), " "), " paragraph ")]') if 'De mener at mit skuespil' in ' '.join(x.text_content().split())).replace(' Faksimile','')
p1,p2=gd['source_windows'];assert p1['start'] in gs and p2['end'] in gs
def crop(x):return gs[gs.index(x['start']):gs.index(x['end'])+len(x['end'])]
gtext=crop(p1)+' […] '+crop(p2)+'.'
gg='ibsen-letter-edmund-gosse-1874'
add_source(gg,gd['source_title'],gd['source_witness'],gd['source_url'],'no',gd['rights_scope_note_ja'],h=gd['published_original_example_url'])
g=replace_lang(gd['id'],gtext,gd['translation_ja'],'no',dict(source_id=gg,precision='block',xpath='/html/body/div[2]/div[2]/div/div[9]',url=gd['source_url']),'ヘンリック・イプセン',gd['source_note_ja'])
g['source_locations'].append(booksrc(gd['bpl_printed_page_start']))
ednote(gd['id'],'dt-c08-ibsen-gosse-editorial','ベイカーは1905年英訳『イプセン書簡集』269頁を引用する。以下はノルウェー語で書かれた1874年1月15日ゴス宛書簡から、ベイカーの選んだ箇所を新たに訳した。中略はベイカーが省いた箇所。')
cd,cs9=check_file('review-ch09-c-english.json','6222496ec4f185388704ab21fb0cd72b80ec5b92c40b1e0252393b136a071ea9')
dd=cd['cross_scope_1905_ibsen_translation_rights'];dti='ibsen-letter-dietrichson-1879'
add_source(dti,dd['source_title'],dd['national_library_ms'],dd['source_url'],dd['source_language'],'ノルウェー語原書簡の筆者イプセンは1906年没。1905年の共訳・現代の校注は別。',h=dd['source_url'])
replace_lang(dd['id'],dd['source_text_no'],dd['translation_ja'],dd['source_language'],dict(source_id=dti,precision='work',url=dd['source_url']),'ヘンリック・イプセン',dd['note_ja'])
by[dd['id']]['source_locations'].append(booksrc(dd['bpl_printed_page']))
ednote(dd['id'],'dt-c09-ibsen-dietrichson-editorial','ベイカーが1905年英訳『イプセン書簡集』325頁から引いた箇所を、1879年12月19日ディートリクソン宛のノルウェー語原書簡から訳した。')
for row in cd['edits']:editspan(row['id'],'translation_ja',row['before'],row['after'])
for row in cd['source_diffs']:editspan(row['id'],'source_text',row['pg_exact'],row['bpl_exact'])
for qf in sorted(w.glob('baker-qa-06-07-*.json')):
 if not re.fullmatch(r'baker-qa-06-07-\d\d\d\d-\d\d\d\d\.json',qf.name):continue
 qd,qs=check_file(qf.name);ap0=len(changed)
 for row in qd['changes']:
  f,rowi=row['field'],row['id']
  if f not in ('translation_ja','source_text'):continue
  if 'windermere-table-' in rowi and rowi.endswith('-c2'):continue
  editspan(rowi,f,row['old'],row['new'])
 reviews.append(dict(file=qf.name,sha256=qs,reviewed_units=qd['count'],applied=len(changed)-ap0))
# Preserve coordinated Japanese names for the final two parts of Knoblock's manuscript.
for z in d['segments']:
 if z['id'].startswith('dt-c09-c-') and z['section_id']=='dt-c09':
  i=z['id'];t=z['translation_ja']
  for x,y in (('刑吏長','死刑執行人'),('族長','首長'),('祭司','司祭')):
   for _ in range(t.count(x)):editspan(i,'translation_ja',x,y,0)
  t=z['translation_ja']
  for n,m in reversed(list(enumerate(re.finditer('ハッジ',t)))):
   if t[m.end():m.end()+1]!='ー':editspan(i,'translation_ja','ハッジ','ハッジー',n)
d['provenance']['direct_originals_after_baker_citations']=dict(Dumas=dict(draft_sha256=ds,units=30,source_id=duid),Ibsen_Faste=dict(verification_sha256=fs,units=7,source_id=ff),Ibsen_Gosse=dict(draft_sha256=gh,units=1,source_id=gg),Ibsen_Dietrichson=dict(verification_sha256=cs9,units=1,source_id=dti),reason_ja='ベイカーが読者に示した抜粋範囲を、独立した権利のある1905年英訳や出所不詳英訳を再掲載せず、確定した初期刊本・著者自身の書簡の本文から新訳して掲載。')
d['provenance']['chapter_6_7_independent_review']=dict(packets=reviews,applied=len(changed),conflicts=[dict(id=i,field=f) for i,f,_ in missing])
exec((w/'baker-safety-focused-module.txt').read_text(encoding='utf-8-sig'))
print('changes',len(changed),'remaining mismatches',missing,flush=True)
rt=(w/'restore-baker-rights-review.py').read_text(encoding='utf8')
end=rt[rt.index("assert len({z['id'] for z in d['segments']})"):].replace("baker-rights-restored-candidate.yaml","baker-original-language-candidate.yaml")
exec(end)

