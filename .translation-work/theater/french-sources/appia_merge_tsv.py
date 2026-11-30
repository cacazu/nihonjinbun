from pathlib import Path
import prepare_appia as p
src=Path('appia-pairs.txt')
orig=src.read_text(encoding='utf-8-sig').splitlines()[:37]
def take(file):
 for line in Path(file).read_text(encoding='utf-8-sig').splitlines():
  if line.strip():
   ix,page,kind,ja=line.split('|',3)
   yield f"{page}|elements|{kind}|{p.french([int(i) for i in ix.split('+')])}|{ja}"
import sys
segments=orig
for f in sys.argv[1:]:segments+=list(take(f))
assert all('縺' not in row and '\ufffd' not in row for row in segments)
src.write_text('\n'.join(segments)+'\n',encoding='utf8')
