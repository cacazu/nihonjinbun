import pathlib,yaml,hashlib,sys
p=pathlib.Path('.translation-work/theater/drafts/fuchs/fuchs-revolution-of-the-theatre-de-ja.yaml'); raw=p.read_bytes(); assert hashlib.sha256(raw).hexdigest()=='920294a9b4a794a6fbc3d97b68928540a2c944e5c5b3f78b045f45f57cbb14fc'; d=yaml.safe_load(raw); a=[x for x in d['segments'] if x['section_id'] in ['half-title-section','title-page','contents','preface','frontispiece','chapter-01','chapter-02','chapter-03']]; assert len(a)==161
l,h=map(int,sys.argv[1:]);
for i,x in enumerate(a[l:h],l):
 q=x.get('source_locations',[{}])[0]; print(f'{i:03} {x["id"]} {x["kind"]} p{q.get("printed_page",q.get("page_label"))}: {x["source_text"]}\n→ {x["translation_ja"]}')
