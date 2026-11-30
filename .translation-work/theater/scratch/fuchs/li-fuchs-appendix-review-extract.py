from pathlib import Path
import yaml,sys,hashlib,re
D=Path(__file__).resolve().parent
P=D/'../../drafts/fuchs/fuchs-revolution-of-the-theatre-de-ja.yaml'
b=P.read_bytes()
assert hashlib.sha256(b).hexdigest()=='920294a9b4a794a6fbc3d97b68928540a2c944e5c5b3f78b045f45f57cbb14fc'
x=yaml.safe_load(b)
a,b=map(int,sys.argv[1:3])
for u in x['segments']:
    if not (m:=re.fullmatch('appendix-p([0-9]+)',u['id'])) or not a<=int(m[1])<=b: continue
    print(u['id'], u['source_locations'][0].get('printed_page'),u['source_locations'][0].get('printed_page_end') or '')
    print(u['source_text'])
    print(u['translation_ja'])