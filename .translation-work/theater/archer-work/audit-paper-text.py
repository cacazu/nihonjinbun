from pathlib import Path
import yaml,re,unicodedata,collections,json,xml.etree.ElementTree as ET,hashlib
base=Path(__file__).resolve().parent
pages=list(ET.parse(base/'cu31924026078448_djvu.xml').iter('OBJECT'))
def tok(s):
 s=unicodedata.normalize('NFKD',s.replace('œ','oe').replace('æ','ae').lower())
 s=''.join(c for c in s if not unicodedata.combining(c))
 return re.findall('[a-z]+|[0-9]+',s)
def spell(raw):
 return re.sub(r"(?<=[a-z])[-‐]\s*\n\s*(?=[a-z])","",raw,flags=re.I)
def ng(t,n):return [tuple(t[i:i+n]) for i in range(len(t)-n+1)]
paper={}
for pn in range(1,313):
 ls=[' '.join(w.text or '' for w in l.iter('WORD')) for l in pages[pn+13].iter('LINE')]
 paper[pn]=tok(spell('\n'.join(ls)))
b=yaml.safe_load((base.parent/'drafts/archer/play-making-en-ja.yaml').read_bytes())
match=collections.defaultdict(set)
for p,t in paper.items():
 for q in ng(t,4): match[q].add(p)
coverage=[]
for s in b['segments']:
 if not any(x['source_id']=='pg-10865-2024' and 'line_start' in x for x in s['source_locations']):continue
 t=tok(s['source_text']);qs=ng(t,4)
 if not qs:continue
 hits=collections.Counter(p for q in qs for p in match[q])
 good=sum(1 for q in qs if q in match and match[q]);ratio=good/len(qs)
 best=sorted((p,v) for p,v in hits.items() if v>=max(2,max(hits.values(),default=0)*0.012))
 if len(t)>19 and ratio<0.75:coverage.append((s['id'],len(t),round(ratio,3),hits.most_common(5),s['source_text'][:125]))
print('significant potential mismatches:',len(coverage))
for k in coverage:print(*k)
# independent inverse ngram check prints longest run with no 4-word overlap in the canonical electronic texts on each actual volume page
index=set()
for s in b['segments']:
 for q in ng(tok(s['source_text']),4):index.add(q)
unexplained=[]
for p in range(3,242):
 t=paper[p];flags=[q not in index for q in ng(t,4)]
 for mt in re.finditer('1{11,}',''.join('1' if v else '0' for v in flags)):
  a,z=mt.span();unexplained.append((p,z-a,' '.join(t[a:z+3])))
print('longest paper-only gaps:',len(unexplained))
for k in unexplained:print(*k)
