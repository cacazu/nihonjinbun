import json,pathlib,sys,re
d=json.loads(pathlib.Path(__file__).with_name('baker-qa-06-07-review-base.json').read_text('utf8'))
a,b=map(int,sys.argv[1:3]); ss=d['segments']
for x,s in enumerate(ss[a-1:b],a):
 f=s.get('source_locations',[{}])[0]
 print(x,s['id'].replace('dt-',''),f.get('page_start',f.get('line_start','-')))
 print(s.get('source_text','∅').replace('\n',' / '))
 print(s.get('translation_ja','∅').replace('\n',' / '))
