from pathlib import Path
from hashlib import sha256
import json,sys,subprocess,copy
import yaml
repo=Path(__file__).resolve().parents[3]; work=repo/'.translation-work/theater/clark-gregory'; draft=repo/'.translation-work/theater/drafts/clark'
yp=draft/'how-to-produce-amateur-plays-1923-en-ja.yaml'
raw=yp.read_bytes(); expect='9756413fbb70caed1a1f27f5deb32164a8f3941c694b7587a8d5834a843adcd1'; assert sha256(raw).hexdigest()==expect
doc=yaml.safe_load(raw)
assert doc['workflow']['stage']=='ready'
dest=repo/'translations/clark'; assert dest.is_dir() and not any(dest.iterdir()),'Unexpected target state'
def git(*argv):
 return subprocess.run(['git','-C',str(repo),*argv],check=True,capture_output=True).stdout
assert git('branch','--show-current').strip()==b'main'
assert not git('diff','--name-only') and not git('diff','--cached','--name-only')
cat=repo/'catalog.yaml'; old=cat.read_bytes(); currhead=git('show','HEAD:catalog.yaml'); assert old.replace(b'\r\n',b'\n')==currhead.replace(b'\r\n',b'\n')
cold=yaml.safe_load(old); work_id=doc['work_id']
record={'file': (dest/yp.name).relative_to(repo).as_posix(),'title':doc['metadata']['title_ja'],'coverage_note':'1923年改訂版の前付・全10章・付録2編・索引を収録（校正済み1099単位、図版56点、原刊の頁・図版参照368件）。索引の頁表記3件は先行刷との差を注記し、底本を保持。','source_and_rights':'Project Gutenberg第39973号の1923年改訂版を底本とし、先行刊と出所資料で照合。照明図87頁は1914年刊で同図確認、初出誌号未確定。クラーク本文の日本語訳・独自訳注はCC0 1.0。原典図版・第5章のパイユロン原文引用とその邦訳には適用しない。','work_id':work_id,'sha256':expect}
assert not any(x['work_id']==work_id or x['file']==record['file'] for x in cold['works'])
line=b'\r\n' if b'\r\n' in old else b'\n'
marker=b'"in_progress_not_included":'
assert old.count(marker)==1
extraline=lambda name,v:json.dumps(name,ensure_ascii=False)+': '+json.dumps(v,ensure_ascii=False)
block=b''.join((('- ' if i==0 else '  ')+extraline(k,v)).encode('utf-8')+line for i,(k,v) in enumerate(record.items()))
new=old.replace(marker,block+marker,1); cnew=yaml.safe_load(new)
assert [x for x in cnew['works'] if x['work_id']!=work_id]==cold['works']
assert {k:v for k,v in cnew.items() if k!='works'}=={k:v for k,v in cold.items() if k!='works'}
assert cnew['works'][-1]==record and len(cnew['works'])==len(cold['works'])+1
files={yp.name:raw}
for a in doc['assets']:
 ap=Path(a['path']); assert not ap.is_absolute() and ap.parts[0]=='assets' and (draft/ap).resolve().is_relative_to(draft.resolve())
 b=(draft/ap).read_bytes(); assert sha256(b).hexdigest()==a['sha256'] and len(b)==a['bytes']
 files[ap.as_posix()]=b
assert len(files)==57
for f,b in files.items():
 x=dest/f; assert x.resolve().is_relative_to(dest.resolve()) and not x.exists()
 x.parent.mkdir(parents=True,exist_ok=True); x.write_bytes(b); assert x.read_bytes()==b
sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')))
from translation_yaml import validate_document
issues=validate_document(yaml.safe_load((dest/yp.name).read_bytes()),dest)
if issues: raise ValueError(issues)
assert cat.read_bytes()==old
cat.write_bytes(new)
assert git('diff','--name-only').strip()==b'catalog.yaml'
publish_paths=['catalog.yaml']+[(dest/f).relative_to(repo).as_posix() for f in files]
assert len(publish_paths)==58
(work/'clark-publish-paths.json').write_text(json.dumps(publish_paths,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print('canon+catalog ready',work_id,len(publish_paths),expect)
