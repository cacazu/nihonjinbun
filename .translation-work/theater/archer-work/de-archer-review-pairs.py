from pathlib import Path
import yaml,json,sys,collections
d=Path(__file__).parent
p=d.parent/'drafts/archer/play-making-en-ja.yaml'
y=yaml.safe_load(p.read_bytes())
ids={f'pm-c0{i}' if i < 10 else f'pm-c{i}' for i in (8,9,10)}
rs=[s for s in y['segments'] if s['section_id'] in ids]
for i,s in enumerate(rs):
    if len(sys.argv)>1 and not (int(sys.argv[1])<=i<int(sys.argv[2])):continue
    locs=[(l.get('printed_page'),l.get('printed_page_end'),l.get('line_start'),l.get('line_end')) for l in s['source_locations']]
    if len(sys.argv)>1:
        print(f"{i} {s['id']} {s['kind']} {locs}\nEN: {s['source_text']}\nJA: {s['translation_ja']}\n")
    else: print(i,s['id'],s['kind'],len(s['source_text'] or ''),locs)
