from pathlib import Path
from collections import Counter
import json,re,unicodedata
from difflib import SequenceMatcher
root=Path('.')
db=json.loads((root/'baker-back-bpl-index-ocr.json').read_text(encoding='utf-8'))
pg=lambda kind:json.loads((root/f'baker-back-{kind}.json').read_text(encoding='utf-8'))
rows=[x for k in ('authors','quotations','subjects') for x in pg(k)['rows']]
def clean(s):
 s=s.replace('œ','oe').replace('æ','ae').replace('Œ','oe').replace('Æ','ae')
 s=s.replace('–','-').replace('—','-')
 s=re.sub(r'(\w)\s*-\s*\n\s*(\w)',r'\1\2',s)
 s=re.sub(r'(\d)\s*-\s+(\d)',r'\1-\2',s)
 s=unicodedata.normalize('NFKD',s).casefold()
 s=''.join(c for c in s if not unicodedata.combining(c))
 s=re.sub(r'\b(?:act|part)\s+(m1|m|mi|1m|iii|im|11|1|iv|v|i|ii)\b',lambda m: m.group(0).split()[0]+' ACTNUM',s)
 s=s.replace('se.','sc.').replace('!', ' ').replace('|',' ')
 return re.findall(r'\d+-\d+|[a-z0-9]+',s)
# Coordinate split checked against every photographed separator.
cuts={523:1105,524:1220,525:997,526:1180,527:1060,528:0,529:1030,530:1155,531:1025}
audit={}
for n,w,rs in db:
 if n==528: 
  print(528,'blank',len(rs)); assert not rs; continue
 if n>=532: continue
 oll=[]; orr=[]
 for r in rs:
  seq=[s for s,c in r]
  j=' '.join(seq).strip()
  if not seq or j in {'523','524','525','526','527','528','529','530','531','53°','I.'} or (re.search(r'INDEX\W+OF\W+(AUTHORS|QUOTATIONS|SUBJECTS)',j) is not None): continue
  ll=[s for s,c in r if (c[0]+c[2])/2<cuts[n] and s!='|']
  rr=[s for s,c in r if (c[0]+c[2])/2>=cuts[n] and s!='|']
  if ll: oll.append(' '.join(ll))
  if rr: orr.append(' '.join(rr))
 src='\n'.join(oll+orr)
 original=[x for x in rows if x['index_page']==n]
 a=clean('\n'.join(r.get('primary_source_text',r['source_text']) for r in original))
 b=clean(src)
 sm=SequenceMatcher(None,a,b,autojunk=False)
 audit[str(n)]={'ratio':sm.ratio(),'original_tokens':len(a),'ocr_tokens':len(b),'changes':[]}
 print(n,'index records',len(original),'token ratio',f'{sm.ratio():.3f}','cut',cuts[n])
 for op,aa,az,ba,bz in sm.get_opcodes():
  if op!='equal':
   record={'op':op,'keys':a[aa:az],'ocr':b[ba:bz],'prefix':a[max(aa-4,0):aa],'postfix':a[az:az+4]}
   audit[str(n)]['changes'].append(record)
   if len(a[aa:az])+len(b[ba:bz])>1: print(' '.join(record['prefix']),'['+' '.join(record['keys'])+']','→','['+' '.join(record['ocr'])+']',' '.join(record['postfix']))
 (root/f'baker-back-bpl-p{n}-column-ocr.txt').write_text(src+'\n',encoding='utf-8')
(root/'baker-back-bpl-ocr-comparison.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
