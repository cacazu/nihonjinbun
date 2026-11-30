import sys,pathlib,yaml,hashlib
p=pathlib.Path('.translation-work/theater/drafts/freytag/freytag-technique-of-drama-de-ja.yaml'); b=p.read_bytes(); assert hashlib.sha256(b).hexdigest()=='aad01b1b4e00dd16265cd10a1c6f39eec6a7f01d43fc1b4e450881f6ce8d8210'
w=yaml.safe_load(b); subset=[s for s in w['segments'] if s['section_id'].startswith('chapter-02')]; print('N',len(subset)); assert len(subset)==197
lo,hi=map(int,sys.argv[1:3]);
for i in range(lo,hi):
 x=subset[i]; loc=x.get('source_locations',[{}])[0]; print(f"{i:03} {x['id']} {x['kind']} p.{loc.get('printed_page')}: {x['source_text']}\n→ {x['translation_ja']}")