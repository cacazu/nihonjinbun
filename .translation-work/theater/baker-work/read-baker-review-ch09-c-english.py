from pathlib import Path
from hashlib import sha256
import json,sys
p=Path(__file__).resolve().parent
s=[]
for f in sorted(p.glob('ch09-C-??.json')):
 b=f.read_bytes(); s.extend(json.loads(b.decode('utf-8-sig')))
assert len(s)==213 and len({r['id'] for r in s})==213
start=int(sys.argv[1]); limit=int(sys.argv[2]); n=0
for j,row in enumerate(s[start:],start):
 msg=f"{j:03d} {row['id']} p{row['printed_page']}–{row['printed_page_end']} PG{row['line_start']}–{row['line_end']} {row['kind']}\n{row.get('source_text')}\n→ {row['ja']}\n"
 if n and n+len(msg)>limit: print(f'NEXT {j} OF {len(s)}');break
 print(msg); n+=len(msg)
else: print(f'NEXT {len(s)} OF {len(s)}')
