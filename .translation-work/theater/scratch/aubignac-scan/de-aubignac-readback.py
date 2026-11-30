import sys,hashlib,yaml
from pathlib import Path
p=Path('.translation-work/theater/drafts/theatre/aubignac-pratique-du-theatre-1657-fr-ja.yaml')
r=p.read_bytes()
assert hashlib.sha256(r).hexdigest()=='ab4015533518a45cd6b5fab2e44c97c55116e2845ba4fe1ddb01c23177b0ec22'
d=yaml.safe_load(r)
b={s['id']:s for s in d['segments']}
for i in range(int(sys.argv[1]),int(sys.argv[2])+1):
 k='aubignac-'+str(i).zfill(4); s=b[k]
 print(k,[a.get('printed_page') for a in s['source_locations']],s['kind'])
 print(s['source_text'])
 print(s['translation_ja'])
