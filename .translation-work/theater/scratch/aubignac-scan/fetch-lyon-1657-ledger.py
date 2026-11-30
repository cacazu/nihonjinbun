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
 futs={pool.submit(get,i):i for i in (75,76,79,84,109,110,119,120,140,143,144,157,158,159,160,165,166,167,168,171,179,195,199,200,208,218,219,220,221,223,224,225,226,227,228,229)}
 for f in concurrent.futures.as_completed(futs):
  try:print(f.result(),flush=True)
  except Exception as ex:print(futs[f],str(ex),flush=True)
