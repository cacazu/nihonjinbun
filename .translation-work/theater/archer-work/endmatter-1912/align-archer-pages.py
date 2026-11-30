from pathlib import Path
from collections import Counter,defaultdict
from hashlib import sha256
import difflib,json,re,unicodedata
from lxml import etree
import yaml

scratch=Path(__file__).resolve().parent
up=scratch.parent
pdf=up/'cu31924026078448.pdf'
xml=up/'cu31924026078448_djvu.xml'
pg=up/'theater-drama-10865.source'
dr=up.parent/'drafts/archer/play-making-en-ja.yaml'
def dg(p):return sha256(p.read_bytes()).hexdigest()
xml_pages=etree.parse(str(xml)).xpath('//OBJECT')
lines=pg.read_text(encoding='utf-8-sig').splitlines()
book_pg_start=105;book_pg_end=next(i for i,t in enumerate(lines,1) if t.startswith('*** END OF THE PROJECT GUTENBERG EBOOK'))
assert lines[book_pg_start-1].strip()=='_BOOK I_'
def words(t):
 t=unicodedata.normalize('NFKD',t.casefold()).replace('’',"'")
 t=''.join(c for c in t if not unicodedata.combining(c))
 return re.findall(r"[a-z]+(?:'[a-z]+)?|[0-9]+",t)
pt=[]; line_map=[]
for i in range(book_pg_start,book_pg_end):
 w=words(lines[i-1]);pt.extend(w);line_map.extend([i]*len(w))
by_n={n:{} for n in (5,7)}
for n,m in by_n.items():
 for i in range(len(pt)-n+1):
  k=tuple(pt[i:i+n])
  m[k]=-1 if k in m else i
ds=yaml.safe_load(dr.read_bytes())
draft_segments=ds['segments']
segment_intervals={}
for s in draft_segments:
 for l in s.get('source_locations',[]):
  if l.get('source_id')=='pg-10865-2024' and l.get('line_start') and s.get('kind') not in {'note_body','annotation'}:
   a=l['line_start'];b=l.get('line_end',a)
   for q in range(a,b+1):
    assert q not in segment_intervals or segment_intervals[q]==s['id'],(q,s['id'],segment_intervals[q])
    segment_intervals[q]=s['id']
appendix=json.loads((scratch/'archer-endmatter-cornell-1912.json').read_bytes())
refs=Counter(p for v in appendix['printed_page_references'].values() for r in v for p in range(r['page_start'],r['page_end']+1))

def blocks(page,page_number):
 paragraphs=[]
 for para in page.xpath('.//PARAGRAPH'):
  lines_w=[]
  for li in para.xpath('.//LINE'):
   ws=li.xpath('WORD')
   if not ws:continue
   peak=int(ws[0].get('coords').split(',')[1])
   value=' '.join((w.text or '').strip() for w in ws)
   lines_w.append((peak,value))
  if lines_w:paragraphs.append(lines_w)
 if not paragraphs:return [],None
 first=paragraphs[0]
 header=None
 if len(first)==1 and first[0][0]<.14*int(page.get('height')):
  t=first[0][1].strip()
  letters=''.join(c for c in t if c.isalpha())
  if letters.isupper() and len(t.split())<=12 and not t.startswith('BOOK '):
   header=t;paragraphs=paragraphs[1:]
  elif 'PLAY-MAKING' in t and len(t.split())<=4:
   header=t;paragraphs=paragraphs[1:]
 return paragraphs,header

def still_match(pgs,ocr,n):
 if n>len(ocr):return []
 return [(i,pgs[tuple(ocr[i:i+n])]) for i in range(len(ocr)-n+1)
         if pgs.get(tuple(ocr[i:i+n]),-1)>=0]

# Roman chapter and part headings establish sparse title leaves which do not
# contain enough words for the n-gram alignment used on prose.
part_pg={}
for i in range(book_pg_start,book_pg_end):
 a=lines[i-1].strip().strip('_')
 if re.fullmatch(r'BOOK (I|II|III|IV|V)',a):
  part_pg[a]=i
print('part heading PG lines',part_pg)
map_pages=[]; prev=-1
for num in range(1,313):
 obj=xml_pages[num+13]
 assert obj.get('usemap').endswith(f'_{num+13:04d}.djvu')
 groups,header=blocks(obj,num)
 paras=['\n'.join(s for _,s in q) for q in groups]
 top=' '.join(paras[0].split()) if paras else ''
 joined='\n\n'.join(paras)
 normalized=words(re.sub(r'(?<=[a-zA-Z])-(?: +)?\n(?=[a-z])','',joined))
 r=dict(printed_page=str(num),pdf_page=num+14,source_leaf=num+13,
        source='https://archive.org/details/cu31924026078448/page/n'+str(num+13)+'/mode/1up',
        used_by_index_references=refs[num],ocr_running_header=header)
 if not normalized:
  r.update(status='blank',pg_matching_line=None,draft_segment_id=None)
 elif len(normalized)<=10 and re.match(r'BOOK (?:I|II|III|IV|V)\b',top):
  key=re.match(r'BOOK (?:I|II|III|IV|V)\b',top).group()
  line=part_pg[key]
  pgi=line_map.index(line)
  r.update(status='part_title',pg_matching_line=line,draft_segment_id=segment_intervals.get(line),head_ocr=top,
   pg_matching_text=lines[line-1].strip(),pg_span_start_line=line,pg_span_end_line=line+2,ida_token_start=pgi)
  assert pgi>prev,(num,pgi,prev)
  prev=pgi
 else:
  h=still_match(by_n[7],normalized,7)
  if not h:h=still_match(by_n[5],normalized,5)
  if not h:
   r.update(status='unresolved',pg_matching_line=None,draft_segment_id=None,head_ocr=top)
   print('unmatched',num,normalized[:15])
  else:
   # PG end-of-chapter notes may follow a different order. Prefer a cluster
   # supported by several matching windows in the top of the printed body.
   diffs=Counter((j-i)//18 for i,j in h if j>prev and i<=max(105,len(normalized)//2))
   if not diffs:
    diffs=Counter((j-i)//18 for i,j in h if j>prev)
   assert diffs,(num,h,prev)
   core=max(diffs,key=lambda z:(sum(diffs.get(k,0) for k in (z-1,z,z+1)),-abs(z-diffs.most_common(1)[0][0])))
   pile=[(i,j) for i,j in h if abs((j-i)//18-core)<=1 and j>prev]
   assert pile
   center=sorted(j-i for i,j in pile)[len(pile)//2]
   g0=max(0,center-80);g1=min(len(pt),center+len(normalized)+80)
   al=difflib.SequenceMatcher(None,normalized,pt[g0:g1],autojunk=False)
   runs=[(q.a,q.b+g0,q.size) for q in al.get_matching_blocks() if q.size>=5]
   rr=[(i,j,k) for i,j,k in runs if j>prev and abs(j-i-center)<=54]
   assert rr,(num,top,core,center)
   i,j,k=rr[0]
   start_token=max(prev+1,j-i)
   end_tokens=max(j2+k2-1 for i2,j2,k2 in rr)
   if num==3:
    # The chapter opening already displays its number/title in the reader.
    l=113
   else:
    l=line_map[start_token]
   exact_line=line_map[j]
   visible=segment_intervals.get(l)
   if not visible and exact_line-l<=3: visible=segment_intervals.get(exact_line)
   if not visible:
    options=[(val,segment_intervals[val]) for val in range(l,min(exact_line+8,line_map[end_tokens])+1) if val in segment_intervals]
    visible=options[0][1] if options else None
   r.update(status='aligned' if i<45 else 'alignment_check',pg_matching_line=exact_line,
            pg_span_start_line=l,pg_span_end_line=line_map[end_tokens],draft_segment_id=visible,
            head_ocr=top[:250],matching_ocr_tokens=i,pg_matching_text=' '.join(pt[j:j+min(18,k)]),
            first_exact_alignment_words=k,matched_body_words=sum(n for _,_,n in rr),
            window_ngram_hits=len(pile),ida_token_start=start_token)
   if r['status']!='aligned' or k<6 or i>=12:print('review',num,l,exact_line,'skip',i,'first',k,top[:76])
   assert start_token>prev,(num,start_token,prev)
   prev=start_token
 map_pages.append(r)
print('classes',Counter(r['status'] for r in map_pages))
print('currently mapped segments',sum(bool(r.get('draft_segment_id')) for r in map_pages),'index-occurring pages',sum(bool(v) for v in refs.values()))
print('referenced blanks/errors',[(x['printed_page'],x['status'],x['used_by_index_references']) for x in map_pages if x['status'] not in {'aligned','part_title'} and x['used_by_index_references']])
for k in (53,49,220,291,299,312):
 a=map_pages[k-1]; print(k,a['pg_matching_line'],a['draft_segment_id'],a.get('pg_matching_text'))
obj=dict(source=dict(edition='Chapman & Hall London, 1912, Cornell University Library copy',
  cornell_url='https://archive.org/details/cu31924026078448',pdf_sha256=dg(pdf),djvu_xml_sha256=dg(xml),pg_source_sha256=dg(pg),
  pg_source_id='pg-10865-2024',draft_yaml_sha256=dg(dr)),
 method_ja='Cornellの紙面連番を0起点のスキャン葉=原刊頁+13に対応し、柱・頁数字を本文から除外。行折返しのハイフンを補正し、7語（取れない時に5語）の一意列と本文側の一致ランを求めた。PGの同じ段落が複数の印刷頁にまたがる場合は、同じ固定段落への移動が正しい。可視ノンブルなしの扉・白頁は区別した。未統合の章の本文IDはnull、PG行は対象章原稿結合後に実体IDで再生成。頁単位であり、索引語がその段落自体に出ることまでは保証しない。',
 pages=map_pages)
out=scratch/'archer-printed-pages-to-pg.json'
out.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(out.name,dg(out),out.stat().st_size)
