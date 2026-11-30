
from pathlib import Path
from hashlib import sha256
import json,sys,yaml,subprocess,shutil
w=Path(__file__).resolve().parent
repo=w.parents[2]
assert repo==Path(__file__).resolve().parents[3].resolve()
src=w/'baker-final-ready.yaml'
manifest=json.loads((w/'baker-final-ready-manifest.json').read_text(encoding='utf8'))
data=src.read_bytes();assert sha256(data).hexdigest()==manifest['yaml_sha256']
d=yaml.safe_load(data); assert d['workflow']['stage']=='ready'
assert d['work_id']=='baker-dramatic-technique-1919'
cat=repo/'catalog.yaml'
raw=cat.read_bytes()
before=yaml.safe_load(raw)
assert isinstance(before.get('works'),list)
assets=json.loads((w/'baker-release-assets.json').read_text(encoding='utf8'))
staged_root=w/'release-assets'
file='translations/theatre/baker-dramatic-technique-1919-en-ja.yaml'; target=repo/file
assert not target.exists() and not (repo/'assets'/d['work_id']).exists()
assert all(x.get('work_id')!=d['work_id'] and x.get('file')!=file for x in before['works'])
assert len(assets)==7 and len({x['canonical_path'] for x in assets})==7
for x in assets:
 p=staged_root/x['canonical_path']
 assert sha256(p.read_bytes()).hexdigest()==x['sha256'] and p.stat().st_size==x['bytes']
for a,b in zip(assets,d['assets']):
 assert a['sha256']==b['sha256'] and a['canonical_path']==b['path']
add={'file':file,'title':d['metadata']['title_ja'],'coverage_note':f'1919年初版に基づく全10章のベイカー本文、前付・原注356件、目次11参照、巻末索引503項684参照、版元広告二面と原図7点。{manifest["units"]}単位。第三者著作の限定引用・原語からの独立訳、および局所非転記は各箇所に明示。','source_and_rights':'ボストン公共図書館所蔵1919年初版とProject Gutenberg固定翻刻を照合。比較資料・第三者寄与・画像の条件を個別に記載し、それらを新訳CC0に含めない。','sha256':manifest['yaml_sha256'],'work_id':d['work_id']}
new_entry=yaml.safe_dump([add],allow_unicode=True,sort_keys=False,width=500,default_style='"').rstrip('\n')+'\n'
eol=b'\r\n' if b'\r\n' in raw else b'\n'
lines_raw=raw.splitlines(keepends=True)
seq=next(v for k,v in yaml.compose(raw).value if k.value=='works')
end=seq.end_mark.line
prefix=b''.join(lines_raw[:end]); suffix=b''.join(lines_raw[end:])
assert prefix.endswith(eol)
out=prefix+new_entry.replace('\n',eol.decode()).encode('utf8')+suffix
after=yaml.safe_load(out)
check={k:v for k,v in after.items()}; check['works']=after['works'][:-1]
assert check==before and after['works'][-1]==add and len(after['works'])==len(before['works'])+1
def git(*args):
 return subprocess.check_output(['git','-C',str(repo),*args],stderr=subprocess.STDOUT).decode('utf8').strip()
assert git('branch','--show-current')=='main'
assert subprocess.run(['git','-C',str(repo),'diff','--quiet'],check=False).returncode==0
assert not git('diff','--cached','--name-only')
local=git('rev-parse','HEAD')
remote=git('ls-remote','origin','refs/heads/main').split()[0]
assert local==remote,(local,remote)
retain=['catalog.yaml',file]+[x['canonical_path'] for x in assets]
if '--install' in sys.argv:
 assert cat.read_bytes()==raw
 target.parent.mkdir(parents=True,exist_ok=True)
 target.write_bytes(data)
 for a in assets:
  p=repo/a['canonical_path'];p.parent.mkdir(parents=True,exist_ok=True)
  assert not p.exists();shutil.copyfile(staged_root/a['canonical_path'],p)
 cat.write_bytes(out)
 sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')))
 from translation_yaml import validate_document,load_document
 assert load_document(target)==d
 err=validate_document(d,repo);assert not err,err
 assert sha256(target.read_bytes()).hexdigest()==manifest['yaml_sha256'] and yaml.safe_load(cat.read_bytes())==after
 assert git('diff','--name-only')=='catalog.yaml'
 (w/'baker-release-install-receipt.json').write_text(json.dumps(dict(before=local,expected_paths=retain,work_id=d['work_id'],yaml_file=file,yaml_sha256=manifest['yaml_sha256'],expected_catalog_items=len(after['works'])),ensure_ascii=False,indent=2)+'\n',encoding='utf8')
 print('INSTALL VERIFIED',len(retain),len(after['works']),d['work_id'],manifest['yaml_sha256'],local,flush=True)
else:
 print('DRY RUN',len(retain),len(after['works']),d['work_id'],manifest['yaml_sha256'],local,flush=True)

