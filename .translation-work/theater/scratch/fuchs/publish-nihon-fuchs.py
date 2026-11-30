from pathlib import Path
from hashlib import sha256
import json,sys,yaml
S=Path(__file__).resolve().parent
N=S.parents[3]
D=S.parents[1]/'drafts/fuchs'
V=(Path(__file__).resolve().parents[5] / 'book-sources/translated-yaml/scripts')
sys.path.insert(0,str(V))
from translation_yaml import load_document,validate_document,validate_catalog
F=S/'fuchs-ready.yaml'
data=F.read_bytes()
digest=sha256(data).hexdigest()
assert digest=='37c377c555a8526d32d10f9adc2f40698822e5538c6963327b87973888d5f302'
b=load_document(F)
assert b['workflow']['stage']=='ready' and not validate_document(b,D)
work=b['work_id']
assert work=='fuchs-revolution-of-the-theatre'
relative='translations/fuchs/fuchs-revolution-of-the-theatre-de-ja.yaml'
title=b['metadata']['title_ja']
catalog=N/'catalog.yaml'
before=catalog.read_bytes()
cat=yaml.safe_load(before)
assert not any(w['work_id']==work or w['file']==relative for w in cat['works'])
last=b'"in_progress_not_included":'
assert before.count(last)==1
nl='\r\n' if b'\r\n' in before else '\n'
line=dict(file=relative,title=title,
    coverage_note='1909年初版の前付・全9章、批評を集めた付録と印刷奥付、原刊図版17点を収録。原注12件・訳注7件、原刊目次11項目の本文リンクを収録。付録の共著対話五発言は原文・訳文とも非掲載。',
    source_and_rights='ミュンヘン、ゲオルク・ミュラー社1909年初版、トロント大学ロバーツ図書館所蔵（Internet Archive）。フックス本人の原文はパブリックドメイン。日本語新訳・独自の注はCC0 1.0。再録批評原文と原刊図版は別に帰属を示す。',
    work_id=work,sha256=digest)
j=lambda s:json.dumps(s,ensure_ascii=False)
entry=nl.join(('- ' if n==0 else '  ')+j(k)+': '+j(v) for n,(k,v) in enumerate(line.items()))+nl
new=before.replace(last,entry.encode('utf8')+last)
newcat=yaml.safe_load(new)
assert newcat['works'][:-1]==cat['works'] and newcat['works'][-1]==line
assert {k:v for k,v in newcat.items() if k!='works'}=={k:v for k,v in cat.items() if k!='works'}
f=N/relative
assert f.resolve().is_relative_to(N) and not f.exists()
assets=[]
for a in b['assets']:
    path=(N/a['path']).resolve()
    raw=(D/a['path']).read_bytes()
    assert path.is_relative_to(N/'assets') and not path.exists()
    assert sha256(raw).hexdigest()==a['sha256']
    assets.append((path,raw))
f.parent.mkdir(exist_ok=True)
with f.open('xb') as x:x.write(data)
for p,r in assets:
    p.parent.mkdir(exist_ok=True)
    with p.open('xb') as x:x.write(r)
assert catalog.read_bytes()==before
newpath=catalog.with_suffix('.yaml.fuchs-pending')
with newpath.open('xb') as x:x.write(new)
newpath.replace(catalog)
assert newcat['works'][-1]['sha256']==sha256(f.read_bytes()).hexdigest()
assert {r.as_posix() for r in (N/'translations').rglob('*.yaml')} == {(N/w['file']).as_posix() for w in newcat['works']}
errors=validate_document(load_document(f),N)
assert not errors,errors
assert not validate_document(load_document(f),N)
print('EXACT',digest,work,title,len(b['segments']),len(b['assets']),len(newcat['works']))
