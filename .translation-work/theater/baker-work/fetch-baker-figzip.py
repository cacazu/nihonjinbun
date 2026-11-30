
from pathlib import Path
from zipfile import ZipFile
from io import BytesIO
import urllib.request,re
w=Path(__file__).resolve().parent/'baker-c09-figure-witnesses'
urls=['https://www.gutenberg.org/ebooks/36580.html.images','https://www.gutenberg.org/cache/epub/36580/pg36580-h.zip','https://www.gutenberg.org/files/36580/36580-h.zip','https://dev.gutenberg.org/cache/epub/36580/pg36580-h.zip','https://mirror.csclub.uwaterloo.ca/gutenberg/3/6/5/8/36580/36580-h.zip','https://www.gutenberg.org/ebooks/36580.epub.images']
for u in urls:
 try:
  req=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'})
  with urllib.request.urlopen(req,timeout=11) as h: b=h.read(5000000)
  print(u,len(b),b[:4],flush=True)
  if not b.startswith(b'PK'):continue
  with ZipFile(BytesIO(b)) as z:
   members=[n for n in z.namelist() if re.search(r'(444|445|446|448|450|452|454)\.',n) and not n.endswith('.htm')]
   print(members,flush=True)
   if len(members)<7:continue
   for n in members:
    (w/('pg-'+Path(n).name)).write_bytes(z.read(n))
   break
 except Exception as ex: print(u,type(ex).__name__,str(ex)[:70],flush=True)

