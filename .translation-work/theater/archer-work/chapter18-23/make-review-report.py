from pathlib import Path
import hashlib,json,re,sys
import yaml
d=Path(__file__).resolve().parent
p=d/'archer-18-23-integrated-candidate.yaml'
H=lambda b:hashlib.sha256(b).hexdigest()
h=H(p.read_bytes())
assert h=='afb9fd783e01e1d7585fef2fabecbcb321f69b999110f590b8beca539286c4f9'
book=yaml.safe_load(p.read_bytes())
index={r['id']:r for r in book['segments']}
cross=[]
keys={r['id'] for r in book['references']}
def crossref(i,s,j,dst):
    r=index[i]
    assert s in r['source_text'] and r['translation_ja'].count(j)==1 and dst in index
    if not any(ref['kind']=='cross_reference' and ref['from']['segment_id']==i and ref['to'].get('id')==dst for ref in book['references']):
        cross.append(dict(id=i,source_phrase=s,ja_phrase=j,recommended_target=dst))
rawfiles=[d/'qa-front-c01-c03.raw.json',d/'qa-c04-c05.raw.json']
if (d/'qa-c06-c07.raw.json').exists(): rawfiles+=[d/'qa-c06-c07.raw.json']
changes=[]
for f in rawfiles:
    for i,s,old,new,reason in json.loads(f.read_bytes()):
        r=index[i]
        assert s in r['source_text'] and r['translation_ja'].count(old)==1,(i,s,old)
        changes.append(dict(id=i,source_phrase=s,old_ja=old,new_ja=new,reason_ja=reason,source_locations=r['source_locations'],
                            source_hash=H(r['source_text'].encode()),translation_hash=H(r['translation_ja'].encode())))
for i,s,j,dst in (
 ('pm-c04-n09-body','XIII','第13章','pm-c13-number'),
 ('pm-c04-n09-body','XVI','第16章','pm-c16-number'),
 ('pm-c04-n11-body','Chapter XVIII','第18章','pm-c18-number'),
 ('pm-c04-n12-body','Chapter XX','第20章','pm-c20-number'),
 ('pm-toc-b01','BOOK I','第1部','pm-b01-number'),
 ('pm-toc-b02','BOOK II','第2部','pm-b02-number'),
 ('pm-toc-b03','BOOK III','第3部','pm-b03-number')):
    crossref(i,s,j,dst)
if len(rawfiles)==3:
    for i,s,j,dst in json.loads((d/'qa-c06-c07-crossrefs.raw.json').read_bytes()):
        crossref(i,s,j,dst)
rng='front-c01-c07' if len(rawfiles)==3 else 'front-c01-c05'
out=d/f'archer-review-{rng}.json'
out.write_text(json.dumps(dict(base_sha256=h,range=rng,verified_text_changes=changes,recommended_internal_references=cross),ensure_ascii=False,indent=2)+'\n',encoding='utf8',newline='\n')
print(out,H(out.read_bytes()),len(changes),len(cross))
