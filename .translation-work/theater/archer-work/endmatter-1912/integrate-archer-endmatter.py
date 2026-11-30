from collections import Counter
from hashlib import sha256
from pathlib import Path
import argparse,os,re,sys,json
import yaml

scratch=Path(__file__).resolve().parent
base=scratch.parent.parent
repo=base.parents[1]
draft=base/'drafts/archer/play-making-en-ja.yaml'
htmlrepo=Path(__file__).resolve().parents[5]
contract=htmlrepo/'book-sources/translated-yaml'
assert (contract/'schemas/translation-2.0.schema.json').is_file()
sys.path.insert(0,str(contract/'scripts'))
from translation_yaml import validate_document

arg=argparse.ArgumentParser()
arg.add_argument('--apply',action='store_true',help='Only after explicit handoff of central manuscript ownership')
arg.add_argument('--expected-sha256',help='Required for --apply; exact before-file SHA256')
arg.add_argument('--shape-only',action='store_true',help='Check fragment structure in memory without links for currently unfinished body')
opts=arg.parse_args()
if opts.apply and (not opts.expected_sha256 or opts.shape_only):arg.error('--apply requires --expected-sha256 and full validation')
raw=draft.read_bytes();before=sha256(raw).hexdigest()
if opts.expected_sha256:assert before==opts.expected_sha256,'Central manuscript changed'
d=yaml.safe_load(raw)
assert d['work_id']=='archer-play-making-1912'
if not opts.shape_only:
 assert all(any(s['id']==f'pm-c{i:02}-heading' for s in d['segments']) for i in range(1,24)),'23 chapters not yet all integrated'
 assert d['workflow']['stage']!='ready' and d['workflow']['full_review']['status']!='complete','Do not alter a ready reviewed draft'
e=json.loads((scratch/'archer-endmatter-cornell-1912.json').read_bytes())
m=json.loads((scratch/'archer-printed-pages-to-pg.json').read_bytes())
if not opts.shape_only:assert m['source']['draft_yaml_sha256']==before,'Run align-archer-pages.py again on the complete current manuscript'
assert any(s['id']==e['source']['id'] for s in d['sources'])
sect_map={s['id']:s for s in d['sections']}
existing={s['id']:s for s in d['segments']}
assert len(existing)==len(d['segments'])
assert not {s['id'] for s in e['sections']+e['segments']} & (sect_map.keys()|existing.keys())
pieces={s['id']:s for s in e['segments']}
pages={int(v['printed_page']):v for v in m['pages']}
assert sorted(pages)==list(range(1,313))
biblio_ids=('pm-bibliography','pm-index','pm-colophon')

def verify_spans(anchor,text):
 for k,b in [('source_span','source_text'),('translation_span','translation_ja')]:
  s=anchor[k]; assert text[b][s['start']:s['end']]==s['exact'],anchor

def point(p):
 return {'source_id':e['source']['id'],'precision':'page','printed_page':str(p),'pdf_page':p+14,
          'url':f'https://archive.org/details/cu31924026078448/page/n{p+13}/mode/1up'}

chapter_start={}
for sid,s in existing.items():
 if re.fullmatch(r'pm-toc-c\d\d',sid):
  q=re.search(r'(\d+)\s*$',s['source_text'])
  if q:
   target=sid.replace('pm-toc-','pm-')+'-number'
   if target in existing:
    chapter_start[int(q[1])]=target

def target_printed_page(p):
 v=pages[p]
 if p in chapter_start:return chapter_start[p]
 sid=v.get('draft_segment_id')
 if sid in existing and existing[sid].get('translation_required',True) and existing[sid].get('translation_ja'):
  return sid
 return None

references=list(e['references'])
pg_ref_ids=set()
noncanonical_span=[]
for sid,spans in e['printed_page_references'].items():
 src=pieces[sid]
 assert sid.startswith('pm-idx-') or sid=='pm-bib-note-1-text'
 for seq,r in enumerate(spans,1):
  a,b=r['page_start'],r['page_end']; assert 1<=a<=b<=312
  assert pages[a]['status']=='aligned'
  assert pages[b]['status']=='aligned'
  anchor=dict(segment_id=sid,source_span=r['source_span'],translation_span=r['translation_span'])
  verify_spans(anchor,src)
  dst=target_printed_page(a)
  if not dst and opts.shape_only:continue
  assert dst in existing and existing[dst]['kind'] not in {'note_body','separator'}, (sid,a,b,dst,pages[a])
  key=sid+f'-page-{seq:02d}'
  if src['kind']=='index_entry':pg_ref_ids.add(key)
  label=r['label']
  evidence=point(a)
  if a!=b:
   evidence.update(printed_page_end=str(b),pdf_page_end=b+14)
  references.append(dict(id=key,kind='index' if src['kind']=='index_entry' else 'cross_reference',
                origin='source',status='verified',label=label,
                **{'from':anchor,'to':dict(type='segment',id=dst),
                   'evidence':[src['source_locations'][0],evidence]}))
if not opts.shape_only:
 assert len(pg_ref_ids)==1263
 assert len([r for r in references if r['kind']=='index'])==1263
for sid,target,page in [('pm-toc-bibliography','pm-bibliography-heading',313),('pm-toc-index','pm-index-heading',317)]:
 seg=existing[sid]
 assert not any(x['from']['segment_id']==sid for x in d['references']),'front entries already linked'
 label=str(page); name_from={}
 for k in ('source_text','translation_ja'):
  x=seg[k]
  assert x.endswith('　'+label)
  n=len(x)-len(label); name_from[k]=dict(start=n,end=len(x),exact=x[n:])
 references.append(dict(id=sid+'-ref',kind='cross_reference',origin='source',status='verified',
                  **{'from':dict(segment_id=sid,source_span=name_from['source_text'],translation_span=name_from['translation_ja']),
                     'to':dict(type='segment',id=target),'evidence':[seg['source_locations'][0],point(page)]}))

existing_ids={x['id'] for k in ('sections','segments','notes','references') for x in d[k]}
new_ids=[x['id'] for x in e['sections']+e['segments']+e['notes']+references]
assert len(new_ids)==len(set(new_ids)) and not set(new_ids)&existing_ids
assert len(e['segments'])==628 and len(e['index_items'])==513 and len(e['notes'])==1
front_section='pm-toc'
assert all(t in sect_map and any(x['section_id']==t for x in d['segments']) for t in [front_section])

class IndentDumper(yaml.SafeDumper):
 def increase_indent(self,flow=False,indentless=False):
  return super().increase_indent(flow,False)
def emit(d):
 return yaml.dump(d,Dumper=IndentDumper,allow_unicode=True,sort_keys=False,width=120)

# Append only to existing canonical YAML arrays; no reserialization of the
# translated body and no edits to workflow status or prior review record.
text=raw.decode('utf-8')
assert '\r' not in text and text.startswith('schema_version:')
def insert_array(text,key,next_key,items):
 start=re.search(r'^'+key+r':\s*$',text,re.M).start()
 end=re.search(r'^'+next_key+r':',text,re.M).start()
 assert start<end
 chunk=emit({key:items})
 rest=chunk.partition('\n')[2]
 assert rest.startswith('  - ')
 return text[:end]+rest+text[end:]

for key,next_key,add in [('sections','segments',e['sections']),('segments','notes',e['segments']),
                         ('notes','references',e['notes']),('references','workflow',references)]:
 text=insert_array(text,key,next_key,add)
amended=yaml.safe_load(text)
for k in ('sections','segments','notes','references'):
 assert amended[k][:len(d[k])]==d[k],k
# Source-scope change is local to the recovered sections. Preserve wording for
# any independent safety/excerpt limitations and leave complete-draft decision
# to the final reviewer.
sco=amended['scope']
sco['included'].append(dict(source_id=e['source']['id'],section_ids=list(biblio_ids),
 description_ja='1912年ロンドン版（Cornell大学図書館蔵）の書誌案内313–316頁、索引317–322頁、刊記（PDF327–336）を実紙・OCR照合で補った。原注1件、索引513項。'))
sco['known_gaps']=[v for v in sco['known_gaps'] if not (v['source_id']==e['source']['id'] and
 '巻末書誌案内313–316頁および索引317–322頁が未収録' in v['description_ja'])]
ss=re.search(r'^scope:',text,re.M).start();ee=re.search(r'^sections:',text,re.M).start()
text=text[:ss]+emit({'scope':sco})+text[ee:]
outdata=text.encode('utf8')
assert yaml.safe_load(outdata)==amended
assert not any(s['id']==s['section_id'] for s in amended['segments'])
errors=validate_document(amended,contract)
if errors:
 print('\n'.join(str(e) for e in errors[:25])); raise SystemExit(1)
print('VALID',opts.shape_only,'before',before,'after',sha256(outdata).hexdigest(),
      'segments',len(amended['segments']),'index section items',len(e['index_items']),
      'index page refs',len(pg_ref_ids),'added refs',len(references),'body anchors',len({r['to']['id'] for r in references if r['kind']=='index'}))
if opts.apply:
 assert draft.read_bytes()==raw,'Central manuscript changed while checking'
 path=scratch/'archer-integration-candidate.yaml'; path.write_bytes(outdata)
 assert draft.read_bytes()==raw,'Central manuscript changed before replace'
 os.replace(path,draft)
else:
 path=scratch/('archer-integration-shape-test.yaml' if opts.shape_only else 'archer-integration-preview.yaml')
 path.write_bytes(outdata)
 print('supplied central manuscript unchanged')
