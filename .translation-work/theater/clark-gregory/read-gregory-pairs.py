from pathlib import Path
import sys,yaml
sections,start,end=sys.argv[1:4]
d=yaml.safe_load(Path('../drafts/gregory/our-irish-theatre-1913-en-ja.yaml').read_bytes())
r=[s for s in d['segments'] if s['section_id'] in sections.split(',')]
for s in r[int(start):int(end)]:
 n=s['source_locations'][0]['printed_page'];m=s['source_locations'][0].get('printed_page_end',n); print(s['id'],n if n==m else n+'–'+m,'\n'+(s['source_text'] or '【図】')+'\n'+s['translation_ja'])
