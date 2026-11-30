from pathlib import Path
from hashlib import sha256
import json, re, sys
import yaml
from lxml import html
home=Path(__file__).resolve().parents[6]
driver=Path(__file__).resolve().parent
sys.path.append(str(driver))
from draft import Dumper, loc, segment, Block, chapter
from gregory_more import multiline
site=(Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml')
sys.path.append(str(site/'scripts'))
from translation_yaml import validate_document
root=Path(__file__).resolve().parents[3]
target=driver.parent/'drafts/gregory/our-irish-theatre-1913-en-ja.yaml'
folder=Path(__file__).parent
prev=target.read_bytes()
doc=yaml.safe_load(prev)
src=doc['sources'][0]
data=(driver/'gregory.html').read_bytes()
assert sha256(data).hexdigest()==src['sha256']
tree=html.fromstring(data)
main=tree.xpath('//section[@id="main"]')[0]
positions={node:i for i,node in enumerate(tree.iter()) if isinstance(node.tag,str)}
body=prev.decode('utf-8')
style='\r\n' if '\r\n' in body else '\n'
ch='chapter-03'
stage=int(sys.argv[1]) if len(sys.argv)>1 else 1
assert doc['segments'][-1]['id'] == {1:'chapter-02-p040', 2:f'{ch}-p003', 3:f'{ch}-p014', 4:f'{ch}-p023', 5:f'{ch}-p028',6:f'{ch}-p036'}[stage]
steps=json.loads((folder/f'gregory-ch03-batch-{stage:02d}.json').read_text(encoding='utf-8'))
new=[]
for i,(rel,ja) in enumerate(steps.items(), {1:0,2:4,3:15,4:24,5:29,6:37}[stage]):
    node,=main.xpath('./'+rel)
    kind='heading' if node.tag=='h3' else ('figure_text' if node.xpath('.//img') else 'paragraph')
    key=f'{ch}-heading' if kind=='heading' else f'{ch}-p{i:03}'
    page=node.xpath('preceding::span[@class="pagenumber"]/@id')[-1]
    ends=node.xpath('.//span[@class="pagenumber"]/@id')
    end=ends[-1] if ends else page
    source_text=('CHAPTER III\nPLAY-WRITING' if kind=='heading' else multiline(node))
    xp=tree.getroottree().getpath(node)
    new.append(segment(key,ch,kind,source_text,ja,loc(src['id'],page,xp,printed_page_end=end,anchor='III' if kind=='heading' else page),positions[node],languages=['en','ga'] if rel=='p[114]' else ['en']))
if stage==1:
    assert all(v['id']!=ch for v in doc['sections'])
    block=yaml.dump({'sections':[chapter(ch,[f'{ch}-heading'])]},Dumper=Dumper,sort_keys=False,allow_unicode=True,width=1000,indent=2).split('\n',1)[1]
    body=body.replace('"segments":',block.replace('\n',style)+'"segments":',1)
    body=body.replace('        - "chapter-02"'+style+'  "excluded":','        - "chapter-02"'+style+'        - "chapter-03"'+style+'  "excluded":',1)
stop=new[-1]
described='本文扉、第1章本文全文（原刊1〜49頁、本文・書簡・序詩・図版のキャプション）、第2章本文全文（原刊50〜77頁）、第3章の連続初稿（原刊78〜'+end+'頁）。'
gap='現在の最終対訳：'+stop['id']+'（原刊'+end+'頁）。次は第3章の直後の段落（'+ch+f'-p{i+1:03}）から。前付の目次・図版一覧・口絵、以後の本文、図版画像、付録と原注は未収録。刊本の逐語照合と全文見直しは未実施。'
body,n=re.subn(r'(?<="description_ja": ")本文扉、第1章本文全文[^"\r\n]+',described,body,count=1); assert n==1
body,n=re.subn(r'(?<="description_ja": ")現在の最終対訳：[^"\r\n]+',gap,body,count=1); assert n==1
fragment=yaml.dump({'segments':new},Dumper=Dumper,sort_keys=False,allow_unicode=True,width=1000,indent=2).split('\n',1)[1]
body=body.replace('"workflow":',fragment.replace('\n',style)+'"workflow":',1)
if stage==1:
    assert '書き記した『四大家』と同じ' in body
    body=body.replace('書き記した『四大家』と同じ','書き記した四人の碩学（四大家）と同じ',1)
if stage==5:
    g={'id':'gregory-abbey-advice','kind':'quotation','members':[{'segment_id':v['id']} for v in new[:6]],'separator':'\n'}
    bits=yaml.dump({'groups':[g]},Dumper=Dumper,sort_keys=False,allow_unicode=True,width=1000,indent=2).split('\n',1)[1]
    body=body.replace('""...', '""...', 0) if False else body
    pos=body.rfind('...'+style)
    assert pos>body.index('"groups":')
    body=body[:pos]+bits.replace('\n',style)+body[pos:]
cand=yaml.safe_load(body)
assert len(cand['segments'])==len(doc['segments'])+len(new)
assert len({s['source_locations'][0]['xpath'] for s in cand['segments']})==len(cand['segments'])
assert not (errors:=validate_document(cand,repo_root=root)), errors
assert target.read_bytes()==prev
t=target.with_suffix('.staging')
t.write_bytes(body.encode('utf-8'))
t.replace(target)
print(f'VALID {len(cand["segments"])} segments; new {len(new)} through {stop["id"]}, p. {end}; new {sum(len(s["translation_ja"]) for s in new)} chars; total {sum(len(s["translation_ja"]) for s in cand["segments"])} chars; {sha256(target.read_bytes()).hexdigest()}')

