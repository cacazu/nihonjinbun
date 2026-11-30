import subprocess, concurrent.futures, json
from pathlib import Path
book='ME0ek0FB0DYC'
def get(page):
 pid=f'PA{page}'; base=f'lyon-{book}-{pid}'
 index=Path(base+'.json')
 if not index.exists():
  subprocess.run(['curl.exe','-sSL','--max-time','14',f'https://books.google.com/books?id={book}&pg={pid}&jscmd=click3','-o',str(index)],capture_output=True)
 data=json.loads(index.read_text(encoding='utf-8-sig'))
 row=next(x for x in data['page'] if x.get('pid')==pid)
 out=Path(base+'.jpg')
 if not out.exists():
  subprocess.run(['curl.exe','-sSL','--max-time','14',row['src'],'-o',str(out)],capture_output=True)
 return page,out.stat().st_size
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
 futs={pool.submit(get,i):i for i in (241,244,246,248,255,256,259,260,261,262,263,264,265,266,267,268,269,270,271,272,273,274,275)}
 for f in concurrent.futures.as_completed(futs):
  try:print(f.result(),flush=True)
  except Exception as ex:print(futs[f],str(ex),flush=True)
