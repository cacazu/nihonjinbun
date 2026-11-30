
import json,sys,hashlib,re
from pathlib import Path
work=Path(sys.argv[1]); out=work/'chapter18-23'; cfg=json.loads(Path(sys.argv[2]).read_bytes())
raw=(work/'theater-drama-10865.source').read_bytes()
h=lambda b:hashlib.sha256(b).hexdigest()
assert h(raw)==cfg['pg_source_sha256']
assert h((work/cfg['first_edition']['file']).read_bytes())==cfg['first_edition']['sha256']
lines=raw.decode('utf-8-sig').splitlines()
lq=cfg['pg_range']; a,b=lq; nts=0; row_ids=set(); masked=[]
all_positions=set()
for r in cfg['rows']:
 id=r['id']; assert id not in row_ids;row_ids.add(id)
 aa,bb=r['line_start'],r['line_end']; assert a<=aa<=bb<=b and r['translation_ja'].strip()
 positions={x for x in range(aa,bb+1) if lines[x-1].strip()}
 assert all_positions.isdisjoint(positions)
 all_positions.update(positions)
 kind=r['kind']; s='\n'.join(x.strip() for x in lines[aa-1:bb])
 if kind not in ('verse','list_item','quotation'): s=' '.join(s.splitlines()).replace(' --','--')
 if kind=='note_body' and not r.get('note_continuation'):
   assert s.startswith('[Footnote ')
   s=re.sub(r'^\[Footnote (\d+): ',r'[\1] ',s)
 if kind=='note_body':
  if s.endswith(']'):s=s[:-1]
  nts+=1
 annotations=[]
 while (m:=re.search(r'_([^_]+)_',s)):
  v=m[1]; p=m.start();s=s[:p]+v+s[m.end():]
  annotations.append({'side':'source','kind':'emphasis','span':{'start':p,'end':p+len(v),'exact':v}})
 r['source_text']=s
 if annotations:r['annotations']=annotations
 if kind=='separator': assert set(s)-set('* ')==set()
 assert all((r.get('pdf_page',0) or 0)>0 and (r.get('pdf_page_end',0) or 0)>0 for _ in [0])
assert all_positions=={x for x in range(a,b+1) if lines[x-1].strip()},(a,b,sorted(set(range(a,b+1))-all_positions))
for item in cfg['notes']:
 assert item['segment_id'] in row_ids and item['target_segment_id'] in row_ids
 s=next(x for x in cfg['rows'] if x['id']==item['target_segment_id'])
 assert s['source_text'].count(item['source_marker'])==s['translation_ja'].count(item['translation_marker'])==1
assert len(cfg['notes'])<=nts
cfg['other_verification']={'covered_nonblank_pg_lines':len(all_positions),'rows':len(cfg['rows']),'notes':len(cfg['notes'])}
out.mkdir(exist_ok=True)
f=out/f'c{cfg["chapter"]:02d}.json'; f.write_text(json.dumps(cfg,ensure_ascii=False,indent=2)+'\n',encoding='utf8',newline='\n')
print(f,h(f.read_bytes()),cfg['other_verification'])
