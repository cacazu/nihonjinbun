from pathlib import Path
import importlib.util
import hashlib
import yaml
import json
import os
import sys
import copy

D = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('fuchs_edit',D/'continue-1909.py')
helper = importlib.util.module_from_spec(spec)
spec.loader.exec_module(helper)
WORK, FILE = helper.WORK, helper.FILE
PARENT = next(D.glob('parent-plates-*.json'))
SHA = hashlib.sha256
assert SHA(PARENT.read_bytes()).hexdigest() == '367f218c3a067733eccac646d146bc44b7ce05b8b4f75dbb5ff231b423a0b0f0'
batch=json.loads(PARENT.read_bytes())
assert len(batch)==14
config=json.loads((D/sys.argv[1]).read_bytes())
prev=FILE.read_bytes()
assert SHA(prev).hexdigest()==config['base']
book=helper.load_document(FILE)
assert not helper.validate_document(book,WORK)
old=copy.deepcopy(book)
for plate in batch:
    leaf=plate['leaf']; key=str(leaf)
    if key not in config['placements']: continue
    anchor, position=config['placements'][key]
    units=book['segments']
    at=next(i for i,s in enumerate(units) if s['id']==anchor)
    assert position in ('before','after')
    s=copy.deepcopy(plate['caption_segment'])
    assert s['source_locations'][0]['pdf_page']==leaf, leaf
    s['section_id']=units[at]['section_id']
    # Apply the book's established terms without changing the supplied source lettering.
    s['translation_ja']=s['translation_ja'].replace('芸術家劇場','芸術劇場')
    x=copy.deepcopy(plate['asset'])
    local=(WORK/x['path']).resolve()
    assert local.is_relative_to(WORK)
    data=local.read_bytes()
    assert len(data)==x['bytes'] and SHA(data).hexdigest()==x['sha256']
    g=copy.deepcopy(plate['figure'])
    book['assets'].append(x); book['figures'].append(g)
    inserted=[s]
    if plate.get('editorial_note_ja','').strip():
        ident=f'plate-{leaf}-editorial'
        inserted.append(dict(id=ident,section_id=s['section_id'],kind='paragraph',origin='translator',
                       source_text=None,source_languages=[],source_locations=s['source_locations'],
                       translation_ja='〔図版注〕'+plate['editorial_note_ja'],translation_status='draft'))
    at+=position=='after'
    units[at:at]=inserted
assert book['figures'][:len(old['figures'])]==old['figures']
assert book['assets'][:len(old['assets'])]==old['assets']
ids={s['id'] for s in old['segments']}
assert [s for s in book['segments'] if s['id'] in ids]==old['segments']
assert all(old[k]==book[k] for k in old.keys()-{'segments','assets','figures','scope'})
book['scope']['included'][0]['description_ja']=config['scope']
book['scope']['known_gaps'][0]['description_ja']=config['gaps']
ids=[x['id'] for k in ('sections','segments','notes','references','assets','figures') for x in book[k]]
assert len(ids)==len(set(ids))
out=yaml.dump(helper.quote(book),Dumper=helper.Dumper,allow_unicode=True,width=100000,sort_keys=False,line_break='\n').encode('utf-8')
candidate=D/(config['name']+'-candidate.yaml')
candidate.write_bytes(out)
assert helper.load_document(candidate)==book
errors=helper.validate_document(book,WORK)
assert not errors,errors
print('VALID',SHA(out).hexdigest(),len(book['segments']),len(book['notes']),len(book['figures']),book['segments'][-1]['id'])
if '--write' in sys.argv:
    assert FILE.read_bytes()==prev
    t=D/(config['name']+'-write.tmp')
    assert not t.exists()
    t.write_bytes(out); os.replace(t,FILE)
    assert FILE.read_bytes()==out
