from pathlib import Path
import hashlib, sys, yaml
root=Path(__file__).resolve().parent.parent
path=root/'drafts'/'theatre'/'aubignac-pratique-du-theatre-1657-fr-ja.yaml'
infile,next_text,count=sys.argv[1:4]
count=int(count)
chapter=sys.argv[4] if len(sys.argv)>4 else 'book1-ch1'
before=path.read_bytes()
d=yaml.safe_load(before)
assert len(d['segments'])==count and d['workflow']['stage']=='translating'
assert hashlib.sha256((root/'french-sources'/'aubignac.pdf').read_bytes()).hexdigest()==d['sources'][0]['sha256']
def folio(n):
 if n <= 140: return n+3
 if n <= 168: return n+5
 if 171 <= n <= 348: return n+3
 raise ValueError(f'Check printed page {n} against the actual scan before adding it.')
bat=[]
notes=d.setdefault('notes',[])
refs=d.setdefault('references',[])
for item in (root/'scratch'/infile).read_text(encoding='utf-8-sig').splitlines():
 if not item.strip():continue
 pg,kind,fr,ja=item.split('|',3)
 if pg.startswith('c'):
  page,*end=map(int,pg[1:].split('-'))
  loc=dict(source_id='amsterdam-1715',precision='page',printed_page=str(page),url=f'https://archive.org/details/lapratiqueduth01aubi/page/n{page+13}/mode/1up')
  if end:loc.update(printed_page_end=str(end[0]))
 else:
  page,*end=map(int,pg.split('-'))
  loc=dict(source_id='print',precision='page',pdf_page=folio(page),printed_page=str(page))
  if end:loc.update(pdf_page_end=folio(end[0]),printed_page_end=str(end[0]))
 sid=f'aubignac-{count+len(bat)+1:04}'
 lang='la' if kind=='note_body' and not fr.startswith(('Pour le','Monsieur','M. du Ryer.')) else 'fr'
 unit_section=chapter
 if kind=='part_heading':
  kind='heading'
  unit_section=chapter.split('-')[0]
  assert not bat and unit_section not in {s['id'] for s in d['sections']}
  d['sections'].append(dict(id=unit_section,parent_id=None,kind='part',heading_segment_ids=[sid],origin='source'))
 seg=dict(id=sid,section_id=unit_section,kind=kind,origin='source',source_text=fr.replace('~','\n'),source_languages=(['grc','la'] if fr.startswith('ἰδίως') else [lang]),source_locations=[loc],translation_ja=ja.replace('~','\n'),translation_status='draft')
 if sid=='aubignac-0016':
  seg['source_variants']=[dict(kind='diplomatic',text='necessaires',source_locations=[loc],description_ja='原刊4頁の当該語には上から濃い筆跡が重なっている。字形と文脈から印刷文字を採録した。')]
 if sid=='aubignac-0018':
  a=fr.index('Que la Felicité');b=fr.index('Toutes ces veritez')-1
  seg['annotations']=[dict(side='source',kind='emphasis',span=dict(start=a,end=b,exact=fr[a:b]))]
 if 'pour rendre leurs ministeres plus considerables.' in fr:
  seg['source_variants']=[dict(kind='diplomatic',text='pour rendre leurs ministeres plus considerables.',source_locations=[loc],description_ja='原刊9頁、底本冊子ではこの印刷語句に後筆の抹消線がある。原印刷の本文を翻刻・翻訳に残した。')]
 if kind=='note_body':
  prev=next(x for x in reversed(bat) if x['kind']!='note_body')
  assert prev['kind']=='paragraph'
  num=len(notes)+1
  nid=f'aubignac-note-{num:02}'
  from_ref=dict(segment_id=prev['id'])
  mark='a' if fr.startswith('Xiphil.') else None
  if mark:
   a=prev['source_text'].index('Magistrats')+len('Magistrats')
   prev['source_text']=prev['source_text'][:a]+'ᵃ'+prev['source_text'][a:]
   b=prev['translation_ja'].index('政務官に任せる')+len('政務官')
   prev['translation_ja']=prev['translation_ja'][:b]+'ᵃ'+prev['translation_ja'][b:]
   from_ref.update(source_span=dict(start=a,end=a+1,exact='ᵃ'),translation_span=dict(start=b,end=b+1,exact='ᵃ'))
  notes.append(dict(id=nid,origin='author',label=mark or '欄外',form='marginal',body=[dict(segment_id=sid)],source_locations=[loc]))
  refs.append(dict(id=f'aubignac-ref-{num:02}',origin='source',kind='note',status='verified',**{'from':from_ref,'to':dict(type='note',id=nid)}))
 bat.append(seg)
assert bat
if chapter not in {s['id'] for s in d['sections']}:
 h=next(u for u in bat if u['section_id']==chapter)
 assert h['kind']=='heading'
 part=chapter.split('-')[0]
 assert part in {s['id'] for s in d['sections']}
 d['sections'].append(dict(id=chapter,parent_id=part,kind='chapter',heading_segment_ids=[h['id']],origin='source'))
d['segments'].extend(bat)
d['scope']['known_gaps']=[dict(source_id='print',description_ja=f'初稿は {bat[-1]["id"]} まで。次の対訳ID aubignac-{len(d["segments"])+1:04} から未訳。{next_text}')]
class D(yaml.SafeDumper):
 def ignore_aliases(self,x):return True
D.add_representer(str,lambda d,s:d.represent_scalar('tag:yaml.org,2002:str',s,style=('|' if '\n' in s else '"')))
b=yaml.dump(d,Dumper=D,sort_keys=False,allow_unicode=True,width=100000)
assert yaml.safe_load(b)==d and d['segments'][:count]==yaml.safe_load(before)['segments']
q=path.with_suffix('.yaml.pending');assert path.read_bytes()==before
with q.open('x',encoding='utf-8',newline='\n') as f:f.write(b)
q.replace(path)
print(bat[0]['id'],bat[-1]['id'],len(bat),'total',len(d['segments']),sum(len(s['translation_ja']) for s in d['segments']),'notes',len(notes),hashlib.sha256(path.read_bytes()).hexdigest())
