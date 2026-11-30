from pathlib import Path
import hashlib,json,subprocess,sys,yaml
r=Path.cwd()
w=r/'.translation-work/theater'
src=w/'drafts/freytag'
cand=w/'scratch/freytag/freytag-ready.yaml'
catalog=r/'catalog.yaml'
target=r/'translations/freytag/freytag-technique-of-drama-de-ja.yaml'
raw=cand.read_bytes()
h=hashlib.sha256(raw).hexdigest()
assert h=='7b9c94acfc2c83224baa5e9eb807e2e0110f8755263632f1cad25c84c858f987'
data=yaml.safe_load(raw)
ct=catalog.read_bytes()
old=yaml.safe_load(ct)
assert data['workflow']['stage']=='ready'
assert all(d['work_id']!=data['work_id'] for d in old['works'])
nl='\r\n' if b'\r\n' in ct else '\n'
rec={'file':target.relative_to(r).as_posix(),'title':data['metadata']['title_ja'],'coverage_note':'1863年初版の標題紙・献辞、序論、全6章、原刊巻末目次と印刷奥付を収録。全667単位、原注24件、訳注13件、原刊の構成図4点を含む。','source_and_rights':'S・ヒルツェル社、ライプツィヒ、1863年初版（チューリヒ中央図書館蔵、e-rara）。著者原文と原刊図版はパブリックドメイン。原刊画像の出典・利用条件は各図版に明示。日本語新訳と独自の訳注はCC0 1.0。','work_id':data['work_id'],'sha256':h}
marker='"in_progress_not_included":'
assert ct.count(marker.encode())==1
new=ct.decode('utf8').replace(marker,yaml.safe_dump([rec],allow_unicode=True,default_style='"',width=999999,sort_keys=False).replace('\n',nl)+marker,1)
doc=yaml.safe_load(new)
assert doc=={**old,'works':[*old['works'],rec]}
aset=[]
for a in data['assets']:
    assert a['status']=='available'
    p=Path(a['path']); assert not p.is_absolute() and '..' not in p.parts
    b=(src/p).read_bytes()
    assert a['sha256']==hashlib.sha256(b).hexdigest() and a['bytes']==len(b)
    aset.append((r/p,b))
assert len(aset)==4 and all(p.is_relative_to(r.resolve()) and not p.exists() for p,_ in aset)
assert not target.exists() and target.is_relative_to(r.resolve())
for p,v in aset+[(target,raw)]:
    p.parent.mkdir(exist_ok=True,parents=True)
    with p.open('xb') as fh:fh.write(v)
validator=(Path(__file__).resolve().parents[5] / 'book-sources/translated-yaml/scripts/translation_yaml.py')
subprocess.run([sys.executable,str(validator),'--root',str(r),str(target)],check=True)
assert catalog.read_bytes()==ct, 'Catalog changed concurrently'
catalog.write_bytes(new.encode('utf8'))
assert yaml.safe_load(catalog.read_bytes())['works'][-1]==rec
print(json.dumps({'record':rec,'previous_records':len(old['works']),'total_records':len(doc['works']),'assets':[p.relative_to(r).as_posix() for p,_ in aset]},ensure_ascii=False))
