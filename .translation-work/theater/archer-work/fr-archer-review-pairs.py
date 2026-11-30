from pathlib import Path
import yaml,hashlib,sys,json
base=Path(__file__).resolve().parent
d=json.loads((base/'fr-archer-c11-c14-pairs-afb9fd78.json').read_text(encoding='utf8'))
chapter,start,end=map(int,sys.argv[1:])
units=[v for v in d['segments'] if v['section_id']==f'pm-c{chapter}']
for i,v in enumerate(units[start:end],start):
 locs=' '.join(f"{q.get('printed_page','')}{'–'+str(q['printed_page_end']) if q.get('printed_page_end') else ''}{(' PG'+str(q['line_start'])+'–'+str(q.get('line_end',''))) if q.get('line_start') else ''}" for q in v['source_locations'])
 print(i,v['id'],v['kind'],locs)
 print('EN:',v['source_text'],'\nJA:',v['translation_ja'],'\n')
