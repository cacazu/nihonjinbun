from pathlib import Path
from hashlib import sha256
from lxml import html
from bisect import bisect_right
import re,yaml,json
root=Path('.')
loads=lambda name:json.loads((root/name).read_text(encoding='utf-8'))
source=root/'theater-drama-36580.source'
sha=lambda x:sha256(x.read_bytes()).hexdigest()
d=loads('baker-back-base.json')
pg=loads('baker-back-page-lines.json')
wp=root/'ch09-10-validated-candidate.yaml'
y=yaml.safe_load(wp.read_bytes())
seglist=[]
byid={s['id']:s for s in y['segments']}
for s in y['segments']:
 for p in s.get('source_locations',[]):
  if p['source_id']=='pg-36580-2011' and p.get('line_start'):
   seglist.append((p['line_start'],p.get('line_end',p['line_start']),s['id'],s['kind']))
seglist.sort()
words=y['segments']
def map_pg(label):
 pi=pg.get(label)
 out={'page_label':label,'target_scope':'printed_page','first_page_of_range':False,'target_segment_id':None,'print_url':f'https://archive.org/details/dramatictechniqu00bake/page/{label}/mode/1up'}
 if label=='1' and 'dt-c01-p02' in byid:
  out.update(match_line=257,target_segment_id='dt-c01-p02',note_ja='第1頁に始まる劇作技法の定義。')
  return out
 if label=='iii':
  match=[q for q in seglist if q[0]<=105<=q[1] and q[3] not in ('heading','label')]
  out['match_line']=105
  out['print_url']='https://archive.org/details/dramatictechniqu00bake/page/n8/mode/1up'
  if match: out['target_segment_id']=match[0][2]
  return out
 if not pi or not pi.get('match_line'): return out
 line=pi['match_line']
 out['match_line']=line
 out['matched_pg_html_word_offset']=pi['matched_pg_html_word_offset']
 if pi['matched_pg_html_word_offset']>14: return out
 contain=[s for s in seglist if s[0]<=line<=s[1] and s[3]!='footnote_text']
 if contain: out['target_segment_id']=contain[0][2]
 else:
  later=[s for s in seglist if line<s[0]<=line+5 and s[3]!='footnote_text']
  if later: out['target_segment_id']=later[0][2]
 return out
headers={'authors':'著者索引','quotations':'引用索引','subjects':'事項索引'}
d['authors']['rows'][64]['editorial_note_ja']='BPL版・PGともに J. Mushakoji。本文の編注は武者小路実篤と同定し、原著存続権のある引用と訳を非掲載とする。索引は題・名をそのまま同じ原頁へ導く。'
d['authors']['rows'][77]['en_label']='Savage, Henry'
d['authors']['rows'][77]['terminal_page_labels'].insert(0,'iii')
d['quotations']['rows'][182]['en_label']='United States of Playwrights, The'
d['quotations']['rows'][182]['terminal_page_labels'].insert(0,'iii')
d['quotations']['rows'][7]['index_crossref_id']='dt-index-quotations-088'
d['quotations']['rows'][9]['index_crossref_id']='dt-index-quotations-107'
d['quotations']['rows'][180]['editorial_note_ja']='原著と当時の英訳の引用台詞は版の権利注記を参照。索引の作品題と頁は原本どおり。'
d['authors']['rows'][23]['editorial_note_ja']='原刊523頁の索引は「Echegaray, Miguel」とするが、385頁で引用する『偉大なるガレオート』の著者は兄のホセ・エチェガライ（José Echegaray）。原刊表記を維持した。'
d['authors']['rows'][23]['editorial_evidence_url']='https://www.cervantesvirtual.com/obra/el-gran-galeoto--0/'
d['quotations']['rows'][38]['primary_source_text']='Duchess of Malfi, The, 267, 303, 384.'
d['quotations']['rows'][176]['primary_source_text']='Troublesome Raigne of King Iohn, The, Part I, 215.'
d['subjects']['rows'][69]['primary_source_text']='actors aided by voice, gesture in, etc., 351–357, 367–372.'
d['subjects']['rows'][141]['primary_source_text']='and climax, 215–233.'
d['subjects']['rows'][141]['en_label']='and climax'
d['subjects']['rows'][141]['terminal_page_labels']=['215-233']
d['subjects']['rows'][173]['primary_source_text']='no one form, 463–464.'
d['subjects']['rows'][173]['editorial_note_ja']='BPL原刊531頁は463–464。PGの電子翻刻では末頁を誤って164とする。'
d['subjects']['rows'][173]['terminal_page_labels']=['463-464']
onum=re.compile(r'\d+\s*(?:–|-)?\s*(\d+)?')
for kind,data in d.items():
 data['heading_ja']=headers[kind]
 names=(root/f'baker-back-{kind}.ja.txt').read_text(encoding='utf8').splitlines()
 assert len(names)==len(data['rows'])
 for ja,r in zip(names,data['rows']):
  assert ja
  if r['en_label'].endswith('Sc.'):
   scene=r['terminal_page_labels'].pop(0)
   assert int(scene)==int(re.search(r'(?:第)(\d+)場$',ja).group(1)),r
   r['en_label']+=' '+scene
  if r['id']=='dt-index-authors-065': ja='武者小路実篤（原索引：J. Mushakoji）'
  forms={
   'dt-index-quotations-009':'『バーバラ・フリーチー』',
   'dt-index-subjects-010':'『バーバラ・フリーチー』',
   'dt-index-quotations-025':'「喜劇における気質について」コングリーヴ著',
   'dt-index-quotations-081':'『偽筆屋ジム』',
   'dt-index-quotations-094':'『ウィンダミア卿夫人の扇』',
   'dt-index-quotations-106':'『新作劇の小さな物語』',
   'dt-index-quotations-140':'『戯曲の書き方』',
   'dt-index-quotations-143':'『立腹した妻』第4幕',
   'dt-index-quotations-184':'『ヴィットリア・コロンボーナ』第3幕第2場',
  }
  ja=forms.get(r['id'],ja)
  jpage=[page.replace('-','–') for page in r['terminal_page_labels']]
  r['translation_ja']=ja+('　'+ '、'.join(x+'頁' for x in jpage) if jpage else '')
  r['term_ja']=ja
  r['page_references']=[]
  for en,j in zip(r['terminal_page_labels'],jpage):
   ends=en.split('-')
   start=map_pg(ends[0])
   if ends[0]!='iii':
    assert 0<int(ends[0])<=521 and (len(ends)==1 or int(ends[0])<=int(ends[1])<=521),(r['id'],en)
   r['page_references'].append(dict(label_original=en,label_ja=j+'頁',start_target=start,end_target=map_pg(ends[1]) if len(ends)==2 else None))
  if r['id'] in ('dt-index-authors-065','dt-index-quotations-181'):
   omitted=[q for q in seglist if q[0]<=12872<=q[1]]
   if omitted and r['page_references']:
    r['page_references'][0]['start_target']['target_segment_id']=omitted[0][2]
    r['page_references'][0]['start_target']['target_scope']='editorial_note_for_omission'
  if r.get('index_crossref_id'):
   assert r['index_crossref_id'] in {x['id'] for x in data['rows']}
  if not r['page_references'] and not r.get('index_crossref_id') and not r['label_ends_colon_dash'] and not any(x.get('parent_id')==r['id'] for x in data['rows']):
   raise ValueError(r)
 data['source_location']=dict(source_id='pg-36580-2011',precision='line',line_start=data['line_start'],line_end=data['line_start'])
 data['print_url']=f'https://archive.org/details/dramatictechniqu00bake/page/{data["index_page"]}/mode/1up'
 f=root/f'baker-back-{kind}.json'
 f.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 refs=[r for x in data['rows'] for r in x['page_references']]
 print(kind,len(data['rows']),'range and single refs',len(refs),'start mapped (current body snapshot)',sum(r['start_target']['target_segment_id'] is not None for r in refs),sha(f))
ad=[]
for num,ln in enumerate((root/'baker-back-advertisements.paired.tsv').read_text(encoding='utf-8').splitlines()):
 assert ln.count('\t')==1
 raw,ja=map(lambda x:x.replace('\\n','\n'),ln.split('\t'))
 page=546 if num<10 else 547
 block=num+1 if num<10 else num-9
 sid=f'dt-appendix-publisher-ad-{page}'
 ad.append(dict(id=sid+(f'-{block:02d}' if block>1 else '-heading'),section_id=sid+'-section',section_label_ja='大学の演劇講座向けの書籍' if page==546 else 'リヴァーサイド文学叢書',kind='heading' if block==1 else 'paragraph',source_text=raw,translation_ja=ja,source_id='houghton-mifflin-1919',url=f'https://archive.org/details/dramatictechniqu00bake/page/n{page}/mode/1up',ia_page=f'n{page}',printed_page_label=None,block=block,attribution_ja='出版社ホートン・ミフリン社の巻末広告。著者の本文ではない。'))
assert len(ad)==43
adpath=root/'baker-back-advertisements.json'; adpath.write_text(json.dumps(ad,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('ads',len(ad),sha(adpath))
out={'fixed_pg_36580_sha256':sha(source),'body_mapping_snapshot_yaml_sha256':sha(wp),'index_counts':{k:len(v['rows']) for k,v in d.items()},'index_paper_pages':{'authors':[523,524],'quotations':[525,526,527],'subjects':[529,530,531]},'page_display_ja':'本文頁への参照は原刊の頁を表示し、章・本文の位置が確認できるものだけに読書版へのリンクを付ける。要約や翻訳省略の区間には現存の編注を結ぶか、原刊紙面の出典を保つ。掲載した初版の事項索引には、電子版の転記誤りを訂正した箇所がある。','original_book_tail':[{'url':f'https://archive.org/details/dramatictechniqu00bake/page/n{n}/mode/1up','classification_ja':s} for n,s in [(546,'出版社広告「大学の演劇講座向けの書籍」1面、無丁付。'),(547,'出版社広告「リヴァーサイド文学叢書」1面、無丁付。'),(548,'印刷なし。'),(549,'印刷なし。'),(550,'印刷物ではなくBPL蔵書バーコードのみ。'),(551,'裏表紙クロス。')]],'terminal_note_ja':'BPL刊本に独立の奥付は見当たらない。刊記・印刷所は巻頭の版権頁のものを参照。広告面・無丁付と区別する。528は白、版元広告2面はPGの原著本文の終端後に別収録する。撮影用標準色票や近代の所蔵票は収録しない。','supplemental_sources':{'bpl':'https://archive.org/details/dramatictechniqu00bake','pg_html':'https://www.gutenberg.org/cache/epub/36580/pg36580-images.html','paper_images_local_manifest':'baker-back-bpl-images.json'}}
outpath=root/'baker-back-scope-and-mapping.json';outpath.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8'); print('scope',sha(outpath))
