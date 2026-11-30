from collections import Counter
from pathlib import Path
import csv,hashlib,json,re
from lxml import etree

D=Path(__file__).resolve().parent
SI='chapman-hall-london-1912'
source=D.parent/'cu31924026078448.pdf'
xml=D.parent/'cu31924026078448_djvu.xml'
anchor_url='https://archive.org/details/cu31924026078448/page/n{}/mode/1up'
def hashfile(path,alg='sha256'):
 return hashlib.new(alg,path.read_bytes()).hexdigest()
meta=json.loads((D.parent/'cornell-1912-metadata.json').read_bytes())
sizes={x['name']:x for x in meta['files']}
for f in [source,xml]:
 assert f.stat().st_size==int(sizes[f.name]['size']) and hashfile(f,'sha1')==sizes[f.name]['sha1']
assert meta['metadata']['date']=='1912' and meta['metadata']['publisher']=='London : Chapman & Hall'
def loc(page):
 return dict(source_id=SI,precision='page',printed_page=str(page),pdf_page=page+14,url=anchor_url.format(page+13))
def row(seg,section,kind,page,src,ja):
 assert src and ja
 return dict(id=seg,section_id=section,kind=kind,origin='source',source_text=src,source_languages=['en'],
             source_locations=[loc(page)],translation_ja=ja,translation_status='draft')
def split_p(s):
 return s.replace('\\n','\n')
def section(id,kind,label,head,parent=None):
 d=dict(id=id,parent_id=parent,kind=kind,label_ja=label,heading_segment_ids=[head])
 if parent:d['parent_id']=parent
 return d
def span(s,pos,length):
 return dict(start=pos,end=pos+length,exact=s[pos:pos+length])
def literal_span(s,piece):
 i=s.index(piece);assert s.count(piece)==1
 return span(s,i,len(piece))
def number_references(seg,src_offset,ja_offset,refs_src,refs_ja):
 # Match references only, not a Roman-numeral name, dates, footnote labels, or a numeral in a title.
 pattern=re.compile(r'\b\d{1,3}(?:[–-]\d{1,3})?\b')
 numbers=list(pattern.finditer(refs_src)); japanese=list(pattern.finditer(refs_ja))
 assert [x.group().replace('-','–') for x in numbers]==[x.group().replace('-','–') for x in japanese],seg['id']
 out=[]
 for z,j in zip(numbers,japanese):
  n=list(map(int,re.split('[–-]',z.group())))
  assert len(n)<3 and all(1<=p<=312 for p in n), (seg['id'],n)
  assert len(n)==1 or n[0]<=n[-1]
  out.append(dict(page_start=n[0],page_end=n[-1],label=z.group(),
    source_span=span(seg['source_text'],src_offset+z.start(),len(z.group())),
    translation_span=span(seg['translation_ja'],ja_offset+j.start(),len(j.group()))))
 return out

sections=[];segments=[];notes=[];references=[];printed_refs={};index_details={};style_notes={}
bid='pm-bibliography'
bpath=D/'bibliography-original-ja.psv'
author=None; n=0; an=0; fn=None; fn_source=None
for l in bpath.read_text(encoding='utf-8-sig').splitlines():
 ps,k,eng,jpn=l.split('|');p=int(ps); eng,jpn=split_p(eng),split_p(jpn)
 if k=='heading':
  sid='pm-bibliography-heading';s=bid
  sections.append(section(bid,'chapter',jpn,sid))
 elif k=='author':
  an+=1
  s=author=f'pm-bib-author-{an:02d}'
  sid=author+'-heading'
  sections.append(section(author,'section',jpn,sid,bid)); k='heading'
 elif k=='note_body':
  sid='pm-bib-note-1-text';s=bid
 else:
  n+=1
  sid=f'pm-bib-entry-{n:03d}'; s=author or bid
 if 'applies to the three titles above' in eng:
  eng=eng.replace('[New York: Macmillan; applies to the three titles above.]','New York: Macmillan.')
  style_notes[sid]='原版314頁で3作品を右波括弧で括り、同じ刊行地・版元を一回だけ示す。再現では版元行を三作の次に置いた。'
 if eng.startswith('The Awakening.'):
  style_notes[sid]='314頁の版元の原綴は Heineman（nが一つ）。表記を留保し、日本語は通常どおりハイネマン。'
 r=row(sid,s,k,p,eng,jpn);segments.append(r)
 if 'The Faith Healer' in eng:
  fn_source=r
 if k=='note_body':
  fn=r
assert fn and fn_source
notes.append(dict(id='pm-bib-note-1',origin='author',form='footnote',label='1',body=[dict(segment_id=fn['id'])]))
references.append(dict(id='pm-bib-note-1-ref',kind='note',origin='source',status='verified',
 from_=dict(segment_id=fn_source['id'],source_span=literal_span(fn_source['source_text'],'¹'),translation_span=literal_span(fn_source['translation_ja'],'［1］')),
 to=dict(type='note',id='pm-bib-note-1')))
references[-1]['from']=references[-1].pop('from_')
printed_refs[fn['id']]=[dict(page_start=291,page_end=291,label='291',
 source_span=literal_span(fn['source_text'],'291'),translation_span=literal_span(fn['translation_ja'],'291'))]
bib_n=len(segments); letters=[]; idx=0; suspense_id=None; tension_id=None
iph='pm-index-heading'; ii='pm-index'
sections.append(section(ii,'chapter','索引',iph))
segments.append(row(iph,ii,'heading',317,'INDEX','索引'))

def combine_index(eng, refs, ja):
 parts=ja.split('｜')
 groups=refs.split('; ')
 source_sep=' ' if eng.endswith((',”','!')) else ', '
 source=eng+source_sep+refs
 # Keep the printed order of subreferences, even where it is not ascending.
 if eng=='Time':
  items=[groups[0].rsplit(', ',2)[-2:], [groups[1].rsplit(', ',1)[-1]]]
  return source,parts[0]+'：'+parts[1]+' '+ '、'.join(items[0])+'；'+parts[2]+' '+items[1][0]
 if len(parts)>1:
  assert len(groups)==len(parts)
  joint=[parts[0]+' '+groups[0]]
  for g,j in zip(groups[1:],parts[1:]):
   new_number=g.rsplit(', ',1)[1]
   joint.append(j+' '+new_number)
  return source,'；'.join(joint)
 if eng=='Suspense':
  return source,'先が気になる状態 34、39（「緊張」も参照）'
 return source,ja+' '+refs.replace(', ','、')
for file in ['index-317-318-original-ja.psv','index-319-320-original-ja.psv','index-321-322-original-ja.psv']:
 for l in (D/file).read_text(encoding='utf-8-sig').splitlines():
  ps,b,eng,refs,ja=l.split('|');p=int(ps)
  if eng=='Björ(n)son':eng='Björnson'
  if eng=='Pillars of Society':refs=refs.replace('58,','53,',1)
  if eng=='“Well-made play,” The':refs=refs.replace('40,','49,',1)
  if b not in letters:
   letters.append(b); sh='pm-index-'+b.lower()
   sections.append(section(sh,'section',b,sh+'-heading',ii))
   segments.append(row(sh+'-heading',sh,'heading',p,b,b))
  assert b==letters[-1]
  idx+=1; sid=f'pm-idx-{idx:03d}'
  t,j=combine_index(eng,refs,ja)
  item=row(sid,'pm-index-'+b.lower(),'index_entry',p,t,j)
  segments.append(item)
  off=len(t)-len(refs)
  printed_refs[sid]=number_references(item,off,0,refs,j)
  index_details[sid]=dict(original_label=eng,source_page_reference_string=refs,sort_letter=b)
  if eng=='Suspense':suspense_id=sid
  if eng=='Tension':tension_id=sid
  if eng in {'Pillars of Society','Mrs. Willoughby’s Kiss','“Well-made play,” The','Wisdom of the Wise, The'}:
   new={'Pillars of Society':'冒頭頁53の活字の上に書入れ。本文PDF67（原刊53）で実例を確認。',
        'Mrs. Willoughby’s Kiss':'Kissと220の第一字は書入れでかすれる。本文PDF234（原刊220）とPG本文の作品名で照合。',
        '“Well-made play,” The':'49の末尾活字がかすれる。本文PDF63（原刊49）で該当語確認。',
        'Wisdom of the Wise, The':'299の活字の一部がかすれる。本文PDF313（原刊299）に作品名あり。'}
   style_notes[sid]=new[eng]
  if eng=='“Curtains,”':
   style_notes[sid]='原刊318頁の印刷順は250, 233。参照頁を整列しない。'
assert suspense_id and tension_id
susp=next(s for s in segments if s['id']==suspense_id)
references.append({'id':'pm-index-ref-suspense-tension','kind':'cross_reference','origin':'source','status':'verified',
  'from':dict(segment_id=suspense_id,source_span=literal_span(susp['source_text'],'Tension'),translation_span=literal_span(susp['translation_ja'],'緊張')),
  'to':dict(type='segment',id=tension_id)})
sections.append(section('pm-colophon','chapter','刊記','pm-colophon-the-end'))
segments.append(row('pm-colophon-the-end','pm-colophon','heading',322,'THE END','終わり'))
segments.append(row('pm-colophon-print','pm-colophon','paragraph',322,
 'PRINTED BY WILLIAM CLOWES AND SONS, LIMITED, LONDON AND BECCLES.',
 '印刷：ウィリアム・クロウズ・アンド・サンズ有限会社（ロンドンおよびベクルズ）。'))
def check(d):
 assert len({s['id'] for s in d['segments']})==len(d['segments'])
 assert len({s['id'] for s in d['sections']})==len(d['sections'])
 assert not ({s['id'] for s in d['segments']} & {s['id'] for s in d['sections']})
 lookup={s['id']:s for s in d['segments']}
 for sid,refs in d['printed_page_references'].items():
  seg=lookup[sid]
  for ref in refs:
   for key,body in [('source_span','source_text'),('translation_span','translation_ja')]:
    x=ref[key];assert seg[body][x['start']:x['end']]==x['exact']
 assert set(s['source_locations'][0]['pdf_page'] for s in d['segments'])==set(range(327,337))
work=dict(source=dict(id=SI,title='Play-Making: A Manual of Craftsmanship',edition='London: Chapman & Hall, 1912 (Cornell University Library)',
      url='https://archive.org/details/cu31924026078448',pdf_sha256=hashfile(source),djvu_xml_sha256=hashfile(xml),
      note_ja='実物のノンブル313–322／PDF327–336面を目視。DJVU_XMLは照合用OCRで、現物の印刷本文の方を優先。柱・ノンブル・個体への書入れ・丁付記号Yは本文として数えない。改行に伴うハイフンを語中に残さず、曲引用符・ダッシュ・括弧と大見出しの大小字をデジタル表記に整えた。版や綴りの原刊差を統一しない。'),
      sections=sections,segments=segments,notes=notes,references=references,printed_page_references=printed_refs,index_items=index_details,layout_and_reading_notes=style_notes)
check(work)
path=D/'archer-endmatter-cornell-1912.json'
path.write_text(json.dumps(work,ensure_ascii=False,indent=2)+'\n',encoding='utf8',newline='\n')
with open(D/'archer-endmatter-cornell-1912.csv','w',newline='',encoding='utf-8-sig') as f:
 out=csv.writer(f)
 out.writerow(['id','section_id','kind','printed_page','pdf_page','source_text','translation_ja','reference_pages'])
 for s in segments:
  l=s['source_locations'][0];out.writerow([s['id'],s['section_id'],s['kind'],l['printed_page'],l['pdf_page'],s['source_text'],s['translation_ja'],
                         '; '.join(r['label'] for r in printed_refs.get(s['id'],[]))])
print(path.name,hashfile(path),path.stat().st_size)
print('Bibliography',bib_n,'authors',an,'entries',n,'index',idx,'index headings',len(letters),'index refs',sum(map(len,printed_refs.values()))-1,
      'all',len(segments),'by printed page',Counter(s['source_locations'][0]['printed_page'] for s in segments))
