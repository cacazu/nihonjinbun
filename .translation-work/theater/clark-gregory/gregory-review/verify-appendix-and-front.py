from collections import defaultdict,Counter
from hashlib import sha256
from pathlib import Path
import re,yaml
from lxml import html,etree
w=Path(__file__).resolve().parent
root=w.parents[1]
p=root/'drafts/gregory/our-irish-theatre-1913-en-ja.yaml'
raw=p.read_bytes(); assert sha256(raw).hexdigest()=='d55989a8801bd195c78bf58a83bd66c77848426b151614db8635eb645dd7492d'
d=yaml.safe_load(raw)
raw2=(w.parent/'gregory.html').read_bytes(); assert sha256(raw2).hexdigest()==d['sources'][0]['sha256']
h=html.fromstring(raw2.decode('utf8')); idx={s['id']:s for s in d['segments']}
wanted=[s for s in d['segments'] if s['section_id'].startswith('front-') or s['section_id'] in ('title','appendices','appendix-01')]
norm=lambda s:' '.join((s or '').split())
def extract(node):
 return re.sub(r'\s+', ' ', ' '.join(node.itertext())).strip()
failed=[]
source_exact=0
matches=Counter()
for s in wanted:
 loc=next((x for x in s['source_locations'] if x['source_id']==d['sources'][0]['id']),None)
 if not loc:print('paper only',s['id'],repr(s['source_text']));continue
 a=h.xpath(loc['xpath'])
 if len(a)!=1: failed.append((s['id'],repr(s['source_text']),f'xpath={len(a)}'));continue
 actual=norm(a[0].text_content())
 alt=extract(a[0])
 if s['id'].endswith('-date'):
  cells=a[0].getparent().xpath('./td[position()<=3]')
  actual=norm(' '.join(td.text_content() for td in cells))
  alt=actual
 exp=norm(s['source_text'])
 if actual==exp or alt==exp:matches[s['section_id']]+=1
 else:failed.append((s['id'],repr(exp),repr(actual),repr(alt)))
print('matches',dict(matches),'nomatch',len(failed))
for f in failed:print('nomatch',*f,sep=' | ')
month=0; day=0; year=0
months=dict(zip('Jan Feb Mar Apr May June July Aug Sept Oct Nov Dec'.split(),range(1,13)))
dates=Counter(); ddate=[]
for s in wanted:
 if not re.search(r'-date$',s['id']):continue
 a=s['source_text']
 m=re.search(r'([A-Z][a-z]+)\.?',a)
 de=re.search(r'(\d{1,2})(st|nd|rd|th)',a)
 y=re.search(r'(18\d\d|19\d\d)',a)
 if m:month=months[m[1]]
 if de:day=int(de[1])
 if y:year=int(y[1])
 ja=f'{year}年{month}月{day}日'
 if ja!=s['translation_ja']:ddate.append((s['id'],a,ja,s['translation_ja']))
 dates[s['source_locations'][0]['printed_page']]+=1
print('expanded date rows',dict(dates),'mismatch',ddate)
asset={x['id']:x for x in d['assets']}
figures={x['id']:x for x in d['figures']}
refs=[]
for r in d['references']:
 i=r['from']['segment_id']; f=r['from']
 if not i.startswith('front-'):continue
 s=idx[i]; target=r['to']
 for key,text in [('source_span',s['source_text']),('translation_span',s['translation_ja'])]:
  sp=f[key]; assert text[sp['start']:sp['end']]==sp['exact']
 if target['type']=='segment':
  expected=idx[target['id']]['source_locations'][0].get('printed_page')
 else:
  a=asset[figures[target['id']]['asset_id']]
  expected=a['source_locations'][0].get('printed_page')
 refs.append((i,target['id'],expected))
print('reference_count',len(refs),'mapped',refs)
orig_tables=h.xpath('/html/body/section[3]/table[position()<7]')
expected=0; raw_rows=[]
# For each of six grids, enumerate every nonblank cell and verify coverage.
actual=set(x['xpath'] for s in wanted if s['section_id']=='appendix-01' for x in s['source_locations'] if 'xpath' in x and '/table[' in x['xpath'])
for xpath in list(actual):
 if xpath.endswith('/td[1]'):
  for extra in h.xpath(xpath.rsplit('/',1)[0]+'/td[position()>1 and position()<=3]'):
   actual.add(extra.getroottree().getpath(extra))
ignored=[]
for n,tab in enumerate(orig_tables,1):
 rows=tab.xpath('./tr'); count=0
 for row in rows:
  for td in row.xpath('./th|./td'):
   if not norm(td.text_content()):continue
   sel=td.getroottree().getpath(td)
   sel2=re.sub(r'/td\[1\]$','/td',sel)
   if sel not in actual and sel2 not in actual:
    # Inspect table punctuation and multi-cell values rather than hiding them.
    ignored.append((sel,norm(td.text_content())))
   count+=1
 raw_rows.append((n,len(rows),count))
print('paper tables/subrows/nonblank corp cells',raw_rows, 'canonical locs',len(actual),'not linked',ignored)
