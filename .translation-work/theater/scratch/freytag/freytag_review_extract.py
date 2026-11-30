from pathlib import Path
import re,sys,yaml
p=Path('.translation-work/theater/drafts/freytag/freytag-technique-of-drama-de-ja.yaml')
d=yaml.safe_load(p.read_text(encoding='utf8'))
expr=re.compile(sys.argv[1])
for s in d['segments']:
    r=s['id']
    if expr.match(r):
        print(r,s['source_locations'][0].get('printed_page','front'),s['kind'])
        print(s.get('source_text') or '-')
        print(s.get('translation_ja') or '-','\n')
