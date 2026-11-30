from pathlib import Path
import hashlib,sys,yaml
p=Path('aubignac-review-fr/ab401553-fixed.yaml')
b=p.read_bytes();h=hashlib.sha256(b).hexdigest()
assert h=='ab4015533518a45cd6b5fab2e44c97c55116e2845ba4fe1ddb01c23177b0ec22',h
d=yaml.safe_load(b)
a,z=map(int,sys.argv[1:]);sq=d['segments'][a-1:z]
for x in sq:
 v=x['source_locations'][0] if x['source_locations'] else {}
 print(f"==== {x['id']} {x['section_id']} {x['kind']} {v.get('printed_page','')}-{v.get('printed_page_end','')} PDF{v.get('pdf_page','')} ====")
 print(x['source_text'] or '[translator]')
 print('→',x['translation_ja'])
