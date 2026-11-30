
from pathlib import Path
from lxml import html, etree
from difflib import SequenceMatcher
import re,json
w=Path(__file__).resolve().parent
ln=(w/'theater-drama-36580.source').read_text(encoding='latin1').splitlines()
hp=w/'theater-drama-36580.htm'; tree=html.parse(str(hp));tbl=tree.xpath('/html/body/table')[17]
assert len(tbl.xpath('tr'))==46
def pgtok(s):
 return [j for j in re.findall(r"\[[0-9]+\]|[\w]+(?:'[\w]+)*", s.replace('_','').replace('’',"'").lower())]
cells=[];span=0;prev=None
for r,tr in enumerate(tbl.xpath('./tr'),1):
 tds=tr.xpath('./td');col=0
 for td in tds:
  col+=1
  if span and prev==col:col+=1
  n=int(td.get('rowspan','1'))
  cp=html.fragment_fromstring(etree.tostring(td,encoding='unicode'))
  pg=[]
  for a in td.xpath('preceding::a[starts-with(@name,"page")][1]'):pg.append(int(a.get('name')[4:]))
  for p in cp.xpath('.//span[contains(@class,"pagenum")]'):
   pg.append(int(p.text_content().strip()))
   p.drop_tree()
  for a in cp.xpath('.//a[starts-with(@href,"#ft")]'):
   a.text='['+a.text_content()+']'
   for ch in list(a):a.remove(ch)
  txt=' '.join(cp.text_content().split())
  if txt.strip():cells.append(dict(row=r,column=col,xpath=tree.getpath(td),pages=pg,rowspan=n,html_text=txt))
  if n>1: assert span==0; span=n;prev=col
 if span:span-=1
 assert col<=2
cols={}
for c in [1,2]:
 pg=[]
 for li in range(10611,10934):
  s=ln[li-1]
  br=[m for m in re.finditer(r'(?<=\S) {2,}(?=\S)',s) if 37<=m.end()<=41 or (li==10930 and m.end()==44)]
  if br:
   mi=br[0];x=s[:mi.start()] if c==1 else s[mi.end():]
  elif len(s)-len(s.lstrip())>=35:x=s if c==2 else ''
  else:x=s if c==1 else ''
  if x.strip():pg.append((li,x.strip()))
 cols[c]=dict(pg_raw=pg,pg_tokens=[(li,i,token) for i,(li,s) in enumerate(pg) for token in pgtok(s)])
for c in [1,2]:
 pgt=cols[c]['pg_tokens']
 offs=[]; htmlt=[]
 for j,v in enumerate(cells):
  if v['column']!=c:continue
  tk=pgtok(v['html_text']); offs.append((j,len(htmlt),len(htmlt)+len(tk)));htmlt.extend(tk)
 pair=SequenceMatcher(a=htmlt,b=[x[2] for x in pgt],autojunk=False)
 ops=pair.get_opcodes()
 print(c,len(pgt),len(htmlt),round(pair.ratio(),3),'differences',sum(x[0]!='equal' for x in ops))
 for op,a,b,k,n in ops:
  if op=='equal':continue
  print('delta',op,'PG line',pgt[min(k,len(pgt)-1)][0],'HTML',htmlt[a:b],'PG',[x[2] for x in pgt[k:n]])
 mapping={ia:k+(ia-a) for op,a,b,k,n in ops if op=='equal' for ia in range(a,b)}
 for j,a,b in offs:
  idxs=[mapping[i] for i in range(a,b) if i in mapping]; assert idxs,(cells[j]['row'],c,a,b)
  first,last=pgt[idxs[0]][0],pgt[idxs[-1]][0]
  raw=' '.join(st for li,st in cols[c]['pg_raw'] if first<=li<=last)
  here=pgtok(raw);other=htmlt[a:b];mt=SequenceMatcher(a=here,b=other,autojunk=False)
  v=cells[j]
  v.update(line_start=first,line_end=last,pg_text=raw,ratio=mt.ratio())
  if mt.ratio()<.92: print('cell',v['row'],c,first,last,round(mt.ratio(),2),'PG',len(here),'HTML',len(other))
print('cells',len(cells))
(w/'baker-c07-king-john-cells-private.json').write_text(json.dumps(cells,ensure_ascii=False,indent=2),encoding='utf8')
for v in cells:
 print(v['row'],v['column'],f'{v["line_start"]}-{v["line_end"]}',v['pages'],len(v['html_text']),round(v['ratio'],2))

