from pathlib import Path
from collections import defaultdict
import csv,difflib,hashlib,json,re,sys,unicodedata,yaml

home=Path.cwd()/'.translation-work/theater'
work=home/'scratch/freytag'
src=home/'drafts/freytag/freytag-technique-of-drama-de-ja.yaml'
full=yaml.safe_load(src.read_text(encoding='utf8'))
scan=(work/'freytag-1863-erara-fulltext.txt').read_text(encoding='utf8')
def tokenize(v):
    v=re.sub(r"(?<=\w)-[ \n]+(?=\w)","",v)
    return re.findall(r"[a-zäöü]+|\d+",v.lower().replace('ß','ss'))
def grams(t,n):
    return {tuple(t[k:k+n]) for k in range(len(t)-n+1)}
entries=[s for s in full['segments'] if s['source_text'] and s['kind'] not in ('separator','figure_text')]
text=tokenize(' '.join(s['source_text'] for s in entries))
norm=tokenize(scan)
g4=grams(text,4); g4ref=grams(norm,4)
rows=[]
for e in entries:
    a=grams(tokenize(e['source_text']),4)
    score=len(a&g4ref)/len(a) if a else 1.
    if score<.25 and len(a)>=9:
        h=e['source_locations'][0]
        rows.append((round(score,3),e['id'],h.get('printed_page'),len(a),e['source_text'][:230]))

# Match local OCR spans with exact shingles, flag gaps; matched intervals measure OCR, not proof of compliance.
a=[]
for i in range(len(norm)-3):
    if tuple(norm[i:i+4]) in g4:
        a.append((i,i+4))
gap=[]
end=0
for x,y in a:
    if x-end>=20:
        gap.append((x-end,end,x,' '.join(norm[end:x]),' '.join(norm[max(0,end-11):end]),' '.join(norm[x:x+11])))
    end=max(end,y)
if len(norm)-end>=20:
    gap.append((len(norm)-end,end,len(norm),' '.join(norm[end:]),' '.join(norm[max(0,end-11):end]),''))

audit={'method':'Case-insensitive exact 4-token shingles of OCR and edition YAML; low-confidence flags only. High score does not by itself verify every reading or translation.',
 'draft_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'segment_count':len(entries),
 'ocr_token_count':len(norm),'transcription_token_count':len(text),'shingle_match':{'ocr_in_yaml':len(g4 & g4ref)/len(g4ref),'yaml_in_ocr':len(g4 & g4ref)/len(g4)},
 'low_match_source_blocks':rows,
 'consecutive_unmatched_ocr_blocks':sorted(gap,reverse=True)}
print(len(norm),len(text),len(g4 & g4ref),len(g4),len(g4ref),len(rows),len(gap))
for item in sorted(gap,reverse=True)[:53]:
    print(item[0],item[4],'|',item[3][:500],'|',item[5])
print('LOW',*rows[:100],sep='\n')
(work/'freytag-full-audit-ocr.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
