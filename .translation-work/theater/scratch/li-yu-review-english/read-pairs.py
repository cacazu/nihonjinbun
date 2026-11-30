from pathlib import Path
import sys,json
s=json.loads(Path(sys.argv[3] if len(sys.argv)>3 else 's0104-s0225-pairs.json').read_bytes())['pairs']
lo,hi=map(int,sys.argv[1:3])
for n in s:
 if lo<=int(n['id'][1:])<=hi:
  p=n['source_locations'][0]
  print(n['id'],p['line_start'],p['line_end'],n['source_text']);print(n['translation_ja']);print('ISSUES: '+str(n['issues']) if n.get('issues') else '')
