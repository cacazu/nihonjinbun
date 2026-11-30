import sys,yaml,pathlib,hashlib,collections
p=pathlib.Path('.translation-work/theater/drafts/fuchs/fuchs-revolution-of-the-theatre-de-ja.yaml')
b=p.read_bytes(); assert hashlib.sha256(b).hexdigest()=='920294a9b4a794a6fbc3d97b68928540a2c944e5c5b3f78b045f45f57cbb14fc'
d=yaml.safe_load(b)
s=[x for x in d['segments'] if x.get('section_id')==f'chapter-{int(sys.argv[1]):02d}']
for i,x in enumerate(s,1):
 if len(sys.argv)>2 and not int(sys.argv[2])<=i<=int(sys.argv[3]):continue
 print(i,x['id'],x['kind'],[v.get('printed_page') or v.get('url','').split('/')[-3] for v in x.get('source_locations',[])])
 print(x.get('source_text'))
 print(x.get('translation_ja'))
