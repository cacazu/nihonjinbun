from pathlib import Path
from hashlib import sha256
import json, re, sys
import yaml
from lxml import html
home=Path(__file__).resolve().parents[6]
driver=Path(__file__).resolve().parent
sys.path.append(str(driver))
from draft import Dumper, loc, segment, Block
from gregory_more import multiline
site=(Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml')
sys.path.append(str(site/'scripts'))
from translation_yaml import validate_document
root=Path(__file__).resolve().parents[3]
target=driver.parent/'drafts/gregory/our-irish-theatre-1913-en-ja.yaml'
prev=target.read_bytes()
doc=yaml.safe_load(prev)
source=doc['sources'][0]
file=driver/'gregory.html'
assert sha256(file.read_bytes()).hexdigest()==source['sha256']
tree=html.fromstring(file.read_bytes())
main=tree.xpath('//section[@id="main"]')[0]
positions={node:i for i,node in enumerate(tree.iter()) if isinstance(node.tag,str)}
source_id=source['id']
folder=Path(__file__).parent
batchnum=int(sys.argv[1])
endnum=int(sys.argv[2])
steps=dict(json.loads((folder/f'gregory-ch02-batch-{batchnum:03d}-{endnum:03d}.json').read_text(encoding='utf-8')))
assert doc['segments'][-1]['id']==f'chapter-02-p{batchnum-1:03d}'
page_begin=None
new=[]
for number,(rel,ja) in enumerate(steps.items(),batchnum):
 node,=main.xpath('./'+rel)
 isverse=node.tag=='blockquote' or rel=='p[100]'
 key=f'chapter-02-p{number:03}'
 xp=tree.getroottree().getpath(node)
 assert len(ja)>0 and not any(s['id']==key for s in doc['segments'])
 marker=node.xpath('preceding::span[@class="pagenumber"]/@id')
 page=marker[-1]
 page_begin=page if page_begin is None else page_begin
 ends=node.xpath('.//span[@class="pagenumber"]/@id')
 end=ends[-1] if ends else page
 s=segment(key,'chapter-02','verse' if isverse else 'paragraph',multiline(node,blank=isverse),ja,loc(source_id,page,xp,printed_page_end=end,anchor=page),positions[node])
 assert s['source_text'].strip()
 new.append(s)
assert number==endnum
assert positions[tree.xpath(doc['segments'][-1]['source_locations'][0]['xpath'])[0]]<new[0]['source_locations'][0]['source_sequence']
assert len({s['source_locations'][0]['xpath'] for s in new+doc['segments']})==len(new+doc['segments'])
fragment=yaml.dump({'segments':new},Dumper=Dumper,sort_keys=False,allow_unicode=True,width=1000,indent=2).split('\n',1)[1]
body=prev.decode('utf-8')
style='\r\n' if '\r\n' in body else '\n'
body=body.replace('"workflow":',fragment.replace('\n',style)+'"workflow":',1)
scope_in='本文扉、第1章本文全文（原刊1〜49頁、本文・書簡・序詩・図版のキャプション）、第2章の連続初稿'+str(endnum)+'単位（原刊50〜'+end+'頁）。'
nextdesc='現在の最終対訳：'+new[-1]['id']+'（原刊'+end+'頁）。次は第2章の直後の段落（chapter-02-p'+str(endnum+1).zfill(3)+'）から。前付の目次・図版一覧・口絵、以後の本文、図版画像、付録と原注は未収録。刊本の逐語照合と全文見直しは未実施。'
body,n=re.subn(r'(?<="description_ja": ")本文扉、第1章本文全文[^"\r\n]+',scope_in,body,count=1)
assert n==1
body,n=re.subn(r'(?<="description_ja": ")現在の最終対訳：[^"\r\n]+',nextdesc,body,count=1)
assert n==1
cand=yaml.safe_load(body)
assert cand['segments'][:len(doc['segments'])]==doc['segments']
assert not (errors:=validate_document(cand,repo_root=root)), errors
assert target.read_bytes()==prev, 'file changed concurrently'
temp=target.with_suffix('.staging')
temp.write_bytes(body.encode('utf-8'))
temp.replace(target)
print(target)
print(f'VALID {len(cand["segments"])} segments, new {len(new)} {new[0]["id"]} through {new[-1]["id"]}, pages {page_begin}–{end}, new {sum(len(s["translation_ja"]) for s in new)} Japanese chars, total {sum(len(s["translation_ja"]) for s in cand["segments"])}')
print('sha256:',sha256(target.read_bytes()).hexdigest())

