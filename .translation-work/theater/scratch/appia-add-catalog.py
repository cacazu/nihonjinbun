from pathlib import Path
import hashlib,yaml,re
root=Path.cwd().parents[2]
cat=root/'catalog.yaml'
raw=cat.read_bytes()
doc=yaml.safe_load(raw)
work='appia-oeuvre-art-vivant-1921-fr-ja'
rel=f'translations/theatre/{work}.yaml'
sha='9cf9238c1dd966970cfb7356909818a64083bdfa4ce4ac7c2aab6080d09e3f73'
assert hashlib.sha256((root/rel).read_bytes()).hexdigest()==sha
assert not any(x.get('file')==rel or x.get('work_id')==work for x in doc['works'])
entry=f'''- "file": "{rel}"
  "title": "生きた芸術作品"
  "coverage_note": "1921年初版の前付・序・本文と素描・解説・奥付を収録（校正済み300単位、図版19頁・20図）。別著者の署名詩は原文・訳とも収録せず、該当箇所の訳者注から原刊103頁を案内。図1点の判読できない書き込みは画像に保持。"
  "source_and_rights": "1921年ジュネーヴ・パリ、Atar版。アッピアの文章・素描はパブリックドメイン。トロント大学ロバーツ図書館蔵の原刊を底本とし、日本語訳はCC0 1.0。"
  "work_id": "{work}"
  "sha256": "{sha}"
'''
if b'\r\n' in raw:entry=entry.replace('\n','\r\n')
anchor=b'- "file": "translations/theatre/becq-de-fouquieres-art-de-la-mise-en-scene-1884-fr-ja.yaml"'
assert raw.count(anchor)==1
payload=raw.replace(anchor,entry.encode()+anchor)
candidate=yaml.safe_load(payload)
after=candidate['works']
inserted=[x for x in after if x.get('work_id')==work];assert len(inserted)==1 and inserted[0]['sha256']==sha
assert len(after)==len(doc['works'])+1 and [x for x in after if x.get('work_id')!=work]==doc['works']
assert {k:v for k,v in doc.items() if k!='works'}=={k:v for k,v in candidate.items() if k!='works'}
assert cat.read_bytes()==raw
p=cat.with_suffix('.yaml.pending')
with p.open('xb') as w:w.write(payload)
p.replace(cat)
print('Catalog existing works',len(doc['works']),'now',len(after),'addition',rel,sha)
