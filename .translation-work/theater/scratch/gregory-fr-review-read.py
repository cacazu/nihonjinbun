from pathlib import Path
import sys, hashlib, yaml
root=Path(__file__).resolve().parents[1]
b=(root/'drafts/gregory/our-irish-theatre-1913-en-ja.yaml').read_bytes()
assert hashlib.sha256(b).hexdigest()=='d55989a8801bd195c78bf58a83bd66c77848426b151614db8635eb645dd7492d'
d=yaml.safe_load(b)
k,a,z=sys.argv[1:]
rs=[v for v in d['segments'] if v['section_id']==k]
if a=='list':
 for i,v in enumerate(rs):print(i,v['id'],len(v.get('source_text') or ''),len(v.get('translation_ja') or ''))
else:
 for v in rs[int(a):int(z)]:
  pages=[u.get('printed_page') for u in v.get('source_locations',[])]
  print(f"## {v['id']} | {v['kind']} | {pages}\n{v.get('source_text') or ''}\n{v.get('translation_ja') or ''}")
