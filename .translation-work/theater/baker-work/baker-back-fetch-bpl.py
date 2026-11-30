from pathlib import Path
from urllib.request import Request,urlopen
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from PIL import Image
from io import BytesIO
from lxml import etree
import json
r='https://archive.org/download/dramatictechniqu00bake/'
def get(u):
 with urlopen(Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=25) as x: return x.read()
raw=get('https://archive.org/metadata/dramatictechniqu00bake')
data=json.loads(raw)
m=data['metadata']
print({k:m.get(k) for k in ('identifier','title','contributor','publisher','collection','date','page-progression','imagecount')},flush=True)
sc=[x for x in data['files'] if x['name'].endswith('_scandata.xml')]
assert len(sc)==1,sc
raw=get(r+sc[0]['name'])
Path('baker-back-bpl-scandata.xml').write_bytes(raw)
tree=etree.fromstring(raw)
leaves={}
for elem in tree.xpath('//pageData/page'):
 i=int(elem.get('leafNum')); label=elem.findtext('pageNumber'); t=elem.findtext('pageType'); add=elem.findtext('addToAccessFormats')
 if label is not None and label.isdecimal(): leaves[int(label)]=i
 if i>532: print(i,label,t,add)
print('523–531',[(n,leaves.get(n)) for n in range(523,532)])
def img(d):
 name,u=d
 try:
  b=get(u)
  with Image.open(BytesIO(b)) as i: i.load(); shape=i.size
  Path(name).write_bytes(b)
  return name,u,shape,sha256(b).hexdigest(),len(b)
 except Exception as e: return name,u,str(e)
todo=[(f'baker-back-bpl-p{n}.jpg',r+f'page/{n}/scale/2') for n in range(523,532)]
for e in tree.xpath('//pageData/page'):
 i=int(e.get('leafNum'))
 if i>leaves[531]:
  todo.append((f'baker-back-bpl-n{i}.jpg',r+f'page/n{i}/scale/2'))
with ThreadPoolExecutor(max_workers=3) as ex: items=list(ex.map(img,todo))
for a in items: print(a,flush=True)
Path('baker-back-bpl-images.json').write_text(json.dumps(items,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
