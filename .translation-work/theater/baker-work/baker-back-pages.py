from pathlib import Path
from lxml import html,etree
from collections import defaultdict
import re, json, unicodedata, sys
ROOT=Path('.')
db=html.fromstring((ROOT/'theater-drama-36580.htm').read_bytes())
txt=(ROOT/'theater-drama-36580.source').read_bytes().decode('latin1').splitlines()
token_rx=re.compile(r'[^\W_]+',re.UNICODE)
def words(s):
 s=unicodedata.normalize('NFKD',s).casefold().replace('æ','ae').replace('œ','oe')
 return token_rx.findall(s)
pages=defaultdict(list); p=None
ignore={'script','style'}
def render(e,sk=False):
 global p
 if e.tag=='a':
  k=e.get('id','')
  if re.fullmatch(r'page\d+',k):
   p=int(k[4:])
  elif k=='pageiii': p='iii'
 if sk or e.tag in ignore: return
 span=e.tag=='span' and e.get('class','')=='pagenum'
 # Traverse page number containers to process the anchor but not its printed number.
 if p and not span and e.text: pages[p].append(e.text)
 for c in e:
  render(c)
  if p and not span and c.tail: pages[p].append(c.tail)
render(db)
flat=[]; line_map=[]
for i,l in enumerate(txt[:21208],1):
 w=words(l)
 flat.extend(w); line_map.extend([i]*len(w))
hay=' '+' '.join(flat)+' '
ixs=defaultdict(list)
for i,w in enumerate(flat): ixs[w].append(i)
out={}; past=0
for i in range(1,522):
 pg=words(' '.join(pages[i]))
 if len(pg)<5:
  print(i,'no HTML text',len(pg),file=sys.stderr); continue
 found=[]
 for offs in range(min(35,len(pg)-5)):
  for n in (12,9,6):
   needle=pg[offs:offs+n]
   if len(needle)<n: continue
   for j in ixs[needle[0]]:
    if j < past or flat[j:j+n]!=needle: continue
    found.append((j-offs if j-offs>=past else j,j,offs,n))
   if found: break
  if found: break
 if not found:
  print(i,'unresolved',pg[:15],file=sys.stderr); continue
 pos,match,offs,n=min(found)
 # Treat inferred leading words as uncertain rather than asserting exact first-line identity.
 line=line_map[match] 
 out[str(i)]={'match_line':line,'matched_pg_html_word_offset':offs,'initial_phrase':' '.join(pg[:14]),'word_anchor':' '.join(pg[offs:offs+n]),'url':f'https://archive.org/details/dramatictechniqu00bake/page/{i}/mode/1up'}
 past=max(pos+1,past)
 if offs>15: print(i,'offset',offs,line,file=sys.stderr)
out['iii']={'match_line':None,'matched_pg_html_word_offset':0,'url':'https://archive.org/details/dramatictechniqu00bake/page/n8/mode/1up','note_ja':'印刷序iii頁。ヘンリー・サヴェージの序文参照を実見付する場合は人名の箇所を直接確認。'}
Path('baker-back-page-lines.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(len(out)-1,'matched printed pages')
