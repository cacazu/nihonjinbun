import json,re,hashlib
from pathlib import Path
from lxml import html,etree
from html import unescape
base=Path('theater/baker-work')
data=json.loads((base/'ch08-A-02-authoring.json').read_bytes())
h=(base/'theater-drama-36580.htm').read_bytes()
assert hashlib.sha256(h).hexdigest()=='a9f11f2017a23c2f5b267f3743f549f8aee224383c473642e337f880fbbe4625'
txt=(base/'theater-drama-36580.source').read_bytes()
assert hashlib.sha256(txt).hexdigest()=='c58bf6253b0f390ecf15208ceaf2cb518f0bd04102a8ba7b66db727b5c0907cb'
t=html.parse(str(base/'theater-drama-36580.htm')); result=[]; coords=set()
for n,v in enumerate(data,1):
 lo,hi,xpath,kind,ja,pg,*extra=v; ext=extra[0] if extra else {}
 e=t.xpath(xpath); assert len(e)==1; e=e[0]
 s=etree.tostring(e,encoding='unicode',method='html',with_tail=False)
 s=re.sub(r'<span class="pagenum">.*?</span>','',s,flags=re.S)
 s=re.sub(r'<a name="fna[^"]+.*?</a>','',s,flags=re.S)
 s=re.sub(r'<sup.*?>(\d+)</sup>',r'[\1]',s, flags=re.S)
 s=re.sub(r'<br[^>]*>','\f',s); s=unescape(re.sub(r'<[^>]+>','',s))
 parts=[' '.join(r.split()) for r in re.split(r'\f\s*|\n\s*\n',s.strip()) if r.strip()]
 x=dict(id=f'dt-c08a-02-{n:03}',section_id='dt-c08',line_start=lo,line_end=hi,ja=ja,kind=kind,xpath=xpath,source_text=None if ext.get('omit_source') else '\n'.join(parts),printed_page=str(pg),printed_page_end=str(pg),primary_authority='https://archive.org/details/dramatictechniqu00bake/page/'+str(pg)+'/mode/1up')
 if xpath.startswith('/html/body/p[') or ext.get('omit_source'):
  pp=e.xpath('preceding::span[@class="pagenum"][1]')
  if pp:
   pg=int(pp[0].text_content().strip()); x.update(printed_page=str(pg),primary_authority='https://archive.org/details/dramatictechniqu00bake/page/'+str(pg)+'/mode/1up')
  x['printed_page_end']=str(max([pg]+[int(q.text_content().strip()) for q in e.xpath('.//span[@class="pagenum"]')]))
 if x.get('table_id')=='dt-c08-hamlet-quartos-polonius':
  pg0={1:320,2:320,3:320,4:320,5:320,6:321,7:322}[x['row']]
  pg1={1:320,2:320,3:320,4:320,5:321,6:322,7:322}[x['row']]
  x.update(printed_page=str(pg0),printed_page_end=str(pg1),primary_authority='https://archive.org/details/dramatictechniqu00bake/page/'+str(pg0)+'/mode/1up')
 x.update(ext)
 if kind=='table_cell':
  assert parts and ja and (x['table_id'],x['row'],x['column']) not in coords; coords.add((x['table_id'],x['row'],x['column']))
 result.append(x)
out=base/'ch08-A-02.json'; out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(len(result),len(coords),sum(len(x['ja'] or '') for x in result),hashlib.sha256(out.read_bytes()).hexdigest())
