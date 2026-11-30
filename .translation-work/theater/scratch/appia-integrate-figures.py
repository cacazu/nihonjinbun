from pathlib import Path
import collections, hashlib, json, re, struct, sys, yaml
from importlib.util import spec_from_file_location,module_from_spec
base=Path(__file__).resolve().parent.parent
scratch=base/'scratch'/'appia-figures'
drafts=base/'drafts'
out=drafts/'theatre'/'appia-oeuvre-art-vivant-1921-fr-ja.yaml'
raw=out.read_bytes()
data=yaml.safe_load(raw)
rows=data['segments']
assert len(rows)==284 and not data.get('figures') and data['workflow']['stage']=='translating'
assert hashlib.sha256((base/'french-sources'/'appia.pdf').read_bytes()).hexdigest() == data['sources'][0]['sha256']
handoff=(scratch/'appia-figure-handoff.json').read_bytes()
assert hashlib.sha256(handoff).hexdigest()=='2f534444eb0fec50cd5b61543061c7ccbefe9b7bf2010c6e65303e190d1314cd'
ledger=json.loads(handoff)
by_id={x['id']:x for x in rows}
anchor={123:238,127:242,131:246,135:257,141:260,145:263,153:268,159:272,163:276,167:278,177:281,181:283}
after={137:135,147:145,149:147,155:153,169:167,171:169,173:171}
sec={
 234:('wagner-drawings','drawings'),236:('parsifal-1','wagner-drawings'),239:('parsifal-2','wagner-drawings'),243:('parsifal-3','wagner-drawings'),247:('tristan','wagner-drawings'),258:('rhein','wagner-drawings'),261:('walkuren','wagner-drawings'),264:('promethee','drawings'),269:('echo-narcisse','drawings'),273:('orphee','drawings'),277:('espaces-rythmiques','drawings'),279:('clairiere','drawings'),282:('cypres','drawings'),
}
section='drawings'
for n in range(234,285):
 sid=f'appia-{n:04}'
 if n in sec:
  section,parent=sec[n]
  data['sections'].append(dict(id=section,parent_id=parent,kind='section',heading_segment_ids=[sid],origin='source'))
 elif n==284:
  section='colophon'
  data['sections'].append(dict(id=section,parent_id=None,kind='editorial_group',heading_segment_ids=[],origin='editorial',label_ja='奥付'))
 by_id[sid]['section_id']=section
for n,lab in zip(range(10,20),(9,13,32,39,46,54,78,89,103,107)):
 s=by_id[f'appia-{n:04}']
 t=by_id[f'appia-{(20,30,78,97,109,124,164,178,207,217)[n-10]:04}']
 def span(st):
  m=re.search(r'\d+$',st)
  assert m and m.group()==str(lab)
  return dict(start=m.start(),end=m.end(),exact=m.group())
 data['references'].append(dict(id=f'appia-toc-{n-9:02}',kind='cross_reference',origin='source',status='verified',**{'from':dict(segment_id=s['id'],source_span=span(s['source_text']),translation_span=span(s['translation_ja'])),'to':dict(type='segment',id=t['id'])}))
expected_pages='123 127 131 135 137 141 145 147 149 153 155 159 163 167 169 171 173 177 181'
assert [r['pdf_page'] for r in ledger['files']]==list(map(int,expected_pages.split()))
rights_url=ledger['rights']['commons_same_scan_mark']
fig_sec={}
data['figures']=[]
data['assets']=[]
artifacts=[]
for img in ledger['files']:
 page=img['pdf_page']
 assert img['id']==f'appia-plate-p{page}' and img['archive_access_index']==page-1
 assert img['printed_page'] is None and img['rights_status']=='public_domain'
 img_loc=dict(source_id='print',precision='page',pdf_page=page,url=img['source_url'])
 if page in anchor:
  member=by_id[f'appia-{anchor[page]:04}']
  assert member['source_locations'][0]['pdf_page']==img['preceding_commentary']['pdf_page']
  normalize=lambda x: ''.join(c for c in x.casefold() if c.isalnum())
  assert normalize(member['source_text']).endswith(normalize(' '.join(img['preceding_commentary']['last_words_fr'].split()[-5:]))), (page,member['source_text'],img['preceding_commentary']['last_words_fr'])
  ptype,target,secid='segment',member['id'],member['section_id']
 else:
  assert page in after
  ptype,target,secid='figure',f'appia-plate-p{after[page]}',fig_sec[after[page]]
 fig_sec[page]=secid
 captions=[]
 for panel in img['images']:
  fr=[panel[k] for k in ['caption_left_or_single_fr','caption_right_fr'] if panel[k]]
  if not fr:
   assert panel['caption_ja'] is None
   continue
  stext='\n'.join(fr)
  stext=stext.replace('IIIme','IIIᵐᵉ').replace('IIme','IIᵐᵉ').replace('Ier','Iᵉʳ')
  sid=f'appia-{len(rows)+1:04}'
  captions.append(sid)
  ja=panel['caption_ja']
  if page in (137,149):ja=ja.replace('終幕。','幕切れ。')
  rows.append(dict(id=sid,section_id=secid,kind='figure_text',origin='source',source_text=stext,source_languages=['fr'],source_locations=[img_loc|{'asset_id':img['asset_id']}],translation_ja=ja,translation_status='draft'))
 path=f'assets/{data["work_id"]}/{img["filename"]}'
 p=drafts/path
 b=(scratch/img['filename']).read_bytes()
 assert len(b)==img['size_bytes'] and hashlib.sha256(b).hexdigest()==img['sha256'] and struct.unpack('>II',b[16:24])==(img['width'],img['height'])
 assert not p.exists()
 artifacts.append((p,b))
 a=dict(id=img['asset_id'],status='available',path=path,media_type='image/png',rights=dict(status='public_domain',evidence_url=rights_url,attribution=img['credit'],jurisdiction='JP / CH / US',note_ja='1921年原刊のアッピアによる図。採用するのはトロント大学図書館所蔵の同じ一次版の印刷図版を写した機械的複製。別版写真は使わない。'),source_locations=[img_loc],sha256=img['sha256'],bytes=img['size_bytes'],width=img['width'],height=img['height'])
 if img['rotation_clockwise']:a['processing']=[dict(kind='rotate',description_ja=f'原刊の図の向きに合わせ、時計回りに{img["rotation_clockwise"]}度回転。切り抜きなし。')]
 data['assets'].append(a)
 f=dict(id=img['id'],asset_id=a['id'],caption_ja=None,alt_ja=img['alt_ja'],placement=dict(anchor_type=ptype,anchor_id=target,position='after'),required=True)
 if captions:f['caption_segment_ids']=captions
 if page==147:f['description_ja']='原刊1頁に収まる上下2図。図中文字は上段、下段の順。'
 if page==171:f['description_ja']='右下のごく淡い図中書き込みは判読できないため、画像には残し、翻刻は控えた。'
 data['figures'].append(f)
data['scope']['included'][0]['description_ja']='1921年刊本の前付、序文、第1〜8節、第9節の総論・図版・図の解説・判読できるキャプション、末尾の原刊奥付を対象とする。'
data['scope']['known_gaps']=[dict(source_id='print',figure_ids=['appia-plate-p171'],description_ja='PDF171頁の図中、右下のごく淡い手書き状の跡は画像上に残し、内容・筆者が確定できないため対訳単位にはしない。')]
data['workflow']['stage']='reviewing'
class D(yaml.SafeDumper):
 def ignore_aliases(self,data):return True
D.add_representer(str,lambda d,s:d.represent_scalar('tag:yaml.org,2002:str',s,style=('|' if '\n' in s else '"')))
payload=yaml.dump(data,Dumper=D,sort_keys=False,allow_unicode=True,width=100000)
assert yaml.safe_load(payload)['segments'][:233]==yaml.safe_load(raw)['segments'][:233]
assert [x['id'] for x in rows]==[f'appia-{n:04}' for n in range(1,len(rows)+1)]
for p,b in artifacts:
 p.parent.mkdir(exist_ok=True,parents=True)
 with p.open('xb') as fp:fp.write(b)
 assert p.read_bytes()==b
assert out.read_bytes()==raw
tmp=out.with_suffix('.yaml.pending')
with tmp.open('x',encoding='utf-8',newline='\n') as f:f.write(payload)
p=(Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts/translation_yaml.py')
spec=spec_from_file_location('translation_yaml',p);v=module_from_spec(spec);sys.modules['translation_yaml']=v;spec.loader.exec_module(v)
if hasattr(v,'validate_semantics'):
 print('validate_semantics available')
tmp.replace(out)
print('SHA',hashlib.sha256(out.read_bytes()).hexdigest())
print('TOTAL',len(rows),sum(len(x['translation_ja']) for x in rows),len(data['sections']),len(data['notes']),len(data['references']),len(data['figures']),len(data['assets']),sum(x['bytes'] for x in data['assets']))
print('CAPTIONS',[(f['id'],f.get('caption_segment_ids')) for f in data['figures']])
