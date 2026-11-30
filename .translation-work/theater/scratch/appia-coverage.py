from pathlib import Path
import os,re,sys
ws=Path.cwd()
src=ws.parent/'french-sources'
os.chdir(src);sys.path.insert(0,str(src))
from prepare_appia import french
def covered(files):
 used=set()
 for name in files:
  for line in (ws/('appia-section'+name+'.tsv')).read_text(encoding='utf-8-sig').splitlines():
   used.update(map(int,line.split('|')[0].split(':')[0].split('+')))
 return used
for fs in [('06','07a','07b'),('09a','09b')]:
 used=covered(fs)
 print(fs,min(used),max(used))
 for i in range(min(used),max(used)+1):
  if i not in used:print(i,repr(french((i,))[:115]))
