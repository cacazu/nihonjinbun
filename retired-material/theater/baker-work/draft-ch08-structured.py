import json,re,hashlib
from pathlib import Path
from lxml import html,etree
from html import unescape
base=Path('theater/baker-work')
import sys
tag=sys.argv[1] if len(sys.argv)>1 else 'A-03'
plan=json.loads((base/f'ch08-{tag}-authoring.json').read_bytes())
h=(base/'theater-drama-36580.htm').read_bytes(); assert hashlib.sha256(h).hexdigest()=='a9f11f2017a23c2f5b267f3743f549f8aee224383c473642e337f880fbbe4625'
txt=(base/'theater-drama-36580.source').read_bytes(); assert hashlib.sha256(txt).hexdigest()=='c58bf6253b0f390ecf15208ceaf2cb518f0bd04102a8ba7b66db727b5c0907cb'
lines=txt.decode('latin1').splitlines()
t=html.parse(str(base/'theater-drama-36580.htm')); result=[]
def pg_of(e):
 p=e.xpath('preceding::span[@class="pagenum"][1]'); return int(p[0].text_content().strip())
def orig(x):
 s=etree.tostring(x,encoding='unicode',method='html',with_tail=False)
 s=re.sub(r'<span class="pagenum">.*?</span>','',s,flags=re.S)
 s=re.sub(r'<sup.*?>(\d+)</sup>',r'[\1]',s,flags=re.S)
 if tag.startswith('B-'): s=re.sub(r'<a\b[^>]*href="#ft[^"]+"[^>]*>\s*<span class="sp">\s*(\d+)\s*</span>\s*</a>',r'[\1]',s,flags=re.S)
 s=re.sub(r'<br[^>]*>','\f',s); s=unescape(re.sub(r'<[^>]+>','',s))
 return '\n'.join(' '.join(r.split()) for r in re.split(r'\f\s*|\n\s*\n',s.strip()) if r.strip())
def add(lo,hi,xpath,kind,ja,pg=None,ext=None):
 e=t.xpath(xpath); assert len(e)==1; e=e[0]; pg=pg or pg_of(e)
 end=max([pg]+[int(q.text_content().strip()) for q in e.xpath('.//span[@class="pagenum"]')])
 ext=ext or {}
 x=dict(id=f'dt-c08{tag.lower()}-{len(result)+1:03}',section_id='dt-c08',line_start=lo,line_end=hi,ja=ja,kind=kind,xpath=xpath,source_text=None if ext.get('omit_source') else orig(e),printed_page=str(pg),printed_page_end=str(end),primary_authority='https://archive.org/details/dramatictechniqu00bake/page/'+str(pg)+'/mode/1up')
 x.update(ext); assert (ja or x.get('omit_source')) and (x['source_text'] or x.get('omit_source'))
 result.append(x)
def locate(lo,hi):
 a=[]; groups=[]
 for i in range(lo,hi+2):
  if i<=hi and lines[i-1].strip(): a.append(i)
  elif a: groups.append([a[0],a[-1]]); a=[]
 return groups
def process(item):
 lo,hi=item['scope']; gr=locate(lo,hi); gf=[]
 for a,b in gr:
  gf+=item.get('splitRaw',{}).get(str(a),[[a,b]])
 xs=t.xpath(f'/html/body/div[{item["div"]}]/p')
 ps=[(i,e) for i,e in enumerate(xs,1) if i not in item.get('skip',[])]
 j=item['ja']; assert len(j)==len(ps)==len(gf),(len(j),len(ps),len(gf),[(i,' '.join(e.text_content().split())[:28]) for i,e in ps])
 for (i,e),(a,b),ja in zip(ps,gf,j):
  kind='heading' if i in item.get('heading',[]) else 'stage_direction' if i in item.get('directions',[]) else 'separator' if i in item.get('separators',[]) else 'speaker_label' if i in item.get('speaker',[]) else 'verse' if i in item.get('verse',[]) else 'dialogue'
  ext={}
  for q in item.get('quotes',[]):
   if q['from']<=i<=q['to']:
    ext.update(quote_id=q['id'],source_title=q['title'],source_author=q['who'],web_authority=q['url'],source_identity_note_ja=q.get('note'))
    if q.get('rights'): ext['publication_status']=q['rights']
  add(a,b,t.getpath(e),kind,ja,None,ext)
for f in plan.get('order',[]):
 if f=='div': process(plan['importRows'].pop(0))
 else:
  vals=plan['fixed'].pop(0); add(*vals)
assert not plan['fixed'] and not plan['importRows']
assert len({x['xpath'] for x in result})==len(result)
out=base/f'ch08-{tag}.json'; out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(len(result),sum(len(x['ja'] or '') for x in result),hashlib.sha256(out.read_bytes()).hexdigest())
