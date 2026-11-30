from pathlib import Path
from hashlib import sha256
import json,re,sys
import yaml
from lxml import html
from draft import Dumper,loc,segment,chapter
from gregory_more import multiline
work=Path(__file__).resolve().parent
root=work.parents[2]
site=(Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml')
sys.path.append(str(site/'scripts'))
from translation_yaml import validate_document
file=work.parent/'drafts/gregory/our-irish-theatre-1913-en-ja.yaml'
prev=file.read_bytes()
doc=yaml.safe_load(prev)
assert doc['segments'][-1]['id']=='chapter-03-p043'
body=prev.decode('utf-8')
eol='\r\n' if '\r\n' in body else '\n'
def add(before, item, root_key):
    global body
    assert body.count(before)==1
    frag=yaml.dump({root_key:[item]},Dumper=Dumper,sort_keys=False,allow_unicode=True,width=1000,indent=2).split('\n',1)[1].replace('\n',eol)
    body=body.replace(before,frag+before,1)
    return
data=(work/'gregory.html').read_bytes(); src=doc['sources'][0]
assert sha256(data).hexdigest()==src['sha256']
tree=html.fromstring(data)
main=tree.xpath('//section[@id="main"]')[0]
positions={n:i for i,n in enumerate(tree.iter()) if isinstance(n.tag,str)}
section='chapter-04'
heading=f'{section}-heading'
add('"segments":',chapter(section,[heading]),'sections')
end=None
new=[]
for i,(xp,ja) in enumerate(json.loads((work/'gregory-ch04-batch-01.json').read_text(encoding='utf8')).items()):
 n,=main.xpath('./'+xp)
 s=n.xpath('preceding::span[@class="pagenumber"]/@id')[-1]
 ends=n.xpath('.//span[@class="pagenumber"]/@id')
 end=ends[-1] if ends else s
 if i==0:
    text='CHAPTER IV\nTHE FIGHT OVER "THE PLAYBOY"'; kind='heading'; key=heading
 else:
    text=multiline(n);kind='paragraph';key=f'{section}-p{i:03}'
 l=loc(src['id'],s,tree.getroottree().getpath(n),printed_page_end=end,anchor='IV' if i==0 else s)
 new.append(segment(key,section,kind,text,ja,l,positions[n]))
for a in new: add('"workflow":',a,'segments')
add('"figures":',{
 'id':'sara-allgood-plate','status':'planned','path':'assets/gregory-our-irish-theatre-1913/sara-allgood-80.gif',
 'media_type':'image/gif',
 'rights':{'status':'unknown','note_ja':'ロバート・グレゴリーの素描。画像の同版照合・配布条件は未確定。'},
 'source_locations':[{'source_id':'upenn-1913','precision':'block','printed_page':'80','xpath':'/html/body/section[3]/p[109]/img','anchor':'80','url':'https://digital.library.upenn.edu/women/gregory/theatre/80.gif'}]
},'assets')
add('"groups":',{
 'id':'chapter-03-figure-sara','asset_id':'sara-allgood-plate','caption_ja':None,
 'alt_ja':'サラ・オールグッドの鉛筆による肖像',
 'placement':{'anchor_type':'segment','anchor_id':'chapter-03-p005','position':'before'},
 'required':True,'caption_segment_ids':['chapter-03-p005']
},'figures')
old='        - "chapter-03"'+eol+'  "excluded":'
assert old in body;body=body.replace(old,'        - "chapter-03"'+eol+'        - "chapter-04"'+eol+'  "excluded":',1)
scope='本文扉、第1章（原刊1〜49頁）、第2章（50〜77頁）、第3章（78〜108頁）の本文全文（書簡・詩・引用・図版キャプションを含む）、第4章の冒頭（109〜'+end+'頁）。'
st='現在の最終対訳：'+new[-1]['id']+'（原刊'+end+'頁）。次は第4章113頁のイェイツの到着を記した段落（chapter-04-p004）。前付の目次・図版一覧・口絵、以後の本文、図版画像、付録と原注は未収録。刊本の逐語照合と全文見直しは未実施。'
body,n=re.subn(r'(?<="description_ja": ")本文扉、第1章本文全文[^"\r\n]+',scope,body,count=1); assert n==1
body,n=re.subn(r'(?<="description_ja": ")現在の最終対訳：[^"\r\n]+',st,body,count=1); assert n==1
res=yaml.safe_load(body)
assert res['segments'][:len(doc['segments'])]==doc['segments']
assert not (errors:=validate_document(res,repo_root=root)), errors
assert file.read_bytes()==prev
temp=work/'gregory-validated-staging.yaml'
temp.write_bytes(body.encode('utf-8'))
temp.replace(file)
print(f'Valid {len(res["segments"])} units; {res["segments"][-1]["id"]}; p.{end}; {sum(len(x["translation_ja"]) for x in res["segments"])} chars; {sha256(file.read_bytes()).hexdigest()}')

