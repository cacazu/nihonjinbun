from pathlib import Path
from urllib.request import Request,urlopen
from hashlib import sha1
from lxml import etree
from zipfile import ZipFile
from io import BytesIO
u='https://archive.org/download/dramatictechniqu00bake/dramatictechniqu00bake_djvu.xml'
b=urlopen(Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=35).read()
assert sha1(b).hexdigest()=='8167e513c20c8d165527c5051c3e78e05004f597',len(b)
Path('baker-back-bpl-ocr.xml').write_bytes(b)
doc=etree.fromstring(b)
objects=doc.xpath('//OBJECT')
print('objects',len(objects),[(i,objects[i].get('data'),objects[i].get('width')) for i in range(532, min(552,len(objects)))])
# Each leaf is divided into x-left and x-right columns based on the median x of OCR words.
text=[]
for n in range(523,535):
 e=objects[n+13]
 W=int(e.get('width'))
 rows=[]
 for l in e.xpath('.//LINE'):
  words=[]
  for w in l.xpath('./WORD'):
   cc=list(map(int,w.get('coords').split(',')))
   words.append((w.text,cc))
  if words: rows.append(words)
 text.append((n,W,rows))
import json
Path('baker-back-bpl-index-ocr.json').write_text(json.dumps(text,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
