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
assert doc['segments'][-1]['id']=='chapter-04-p003'
body=prev.decode('utf-8')
assert '\r' not in body
raw=(work/'gregory.html').read_bytes()
src=doc['sources'][0]
assert sha256(raw).hexdigest()==src['sha256']
tree=html.fromstring(raw)
main=tree.xpath('//section[@id="main"]')[0]
positions={n:i for i,n in enumerate(tree.iter()) if isinstance(n.tag,str)}
paper='paper-1913-ia'
comparison={'id':paper,'role':'comparison','title':src['title'],'languages':['en'],'url':'https://archive.org/details/ouririshtheatrec00greguoft','edition':src['edition'],'work_rights':src['work_rights'],'transcription_rights':{'status':'unknown','note_ja':'紙面比較用。デジタル画像自体は原稿に同梱しない。'},'description_ja':'同年同版紙面。頁境界と電子翻刻の疑義の箇所を照合する。'}
assert len(doc['sources'])==1
assert body.count('"scope":')==1
source_frag=yaml.dump({'sources':[comparison]},Dumper=Dumper,sort_keys=False,allow_unicode=True,width=1000,indent=2).split('\n',1)[1]
body=body.replace('"scope":',source_frag+'"scope":',1)
def scanned(p):
    return {'source_id':paper,'precision':'page','printed_page':p,'url':f'https://archive.org/download/ouririshtheatrec00greguoft/page/{p}.jpg'}

batch=json.loads((work/'gregory-ch04-batch-02.json').read_text(encoding='utf8'))
assert list(batch)==[f'p[{i}]' for i in range(147,154)]
rows=[]
for i,(xp,ja) in enumerate(batch.items(),4):
    n,=main.xpath('./'+xp)
    marker=n.xpath('preceding::span[@class="pagenumber"]/@id')[-1]
    actual='118' if marker=='1108' else marker
    markers=n.xpath('.//span[@class="pagenumber"]/@id')
    end=('117' if xp=='p[151]' else markers[-1] if markers else actual)
    s=segment(f'chapter-04-p{i:03}','chapter-04','paragraph',multiline(n),ja,loc(src['id'],actual,tree.getroottree().getpath(n),printed_page_end=end,anchor=marker),positions[n])
    if xp=='p[149]':
        assert 'Every night protectors' in s['source_text']
        s['source_variants']=[{'kind':'comparison','text':str(s['source_text']).replace('Every night protectors','Every night protestors',1),'description_ja':'原刊115頁の比較読み。底本の protectors に対し、原刊の protestors に従って訳した。','source_locations':[scanned('115')]}]
    if marker=='1108': s['source_locations'].append(scanned('118'))
    rows.append(s)
assert rows[-1]['id']=='chapter-04-p010'
frag=yaml.dump({'segments':rows},Dumper=Dumper,sort_keys=False,allow_unicode=True,width=1000,indent=2).split('\n',1)[1]
assert body.count('"workflow":')==1
body=body.replace('"workflow":',frag+'"workflow":',1)
scope='本文扉、第1章（原刊1〜49頁）、第2章（50〜77頁）、第3章（78〜108頁）、第4章（109〜118頁）の本文全文（書簡・詩・引用・図版キャプションを含む）。'
gap='現在の最終対訳：chapter-04-p010（原刊118頁）。次は原刊119頁の第5章「シング」の見出し（chapter-05-heading）。前付の目次・図版一覧・口絵、以後の本文、図版画像、付録と原注は未収録。刊本の逐語照合と全文見直しは未実施。'
body,n=re.subn(r'(?<="description_ja": ")本文扉、第1章[^"\r\n]+',scope,body,count=1);assert n==1
body,n=re.subn(r'(?<="description_ja": ")現在の最終対訳：[^"\r\n]+',gap,body,count=1);assert n==1
res=yaml.safe_load(body)
assert doc['segments']==res['segments'][:-len(rows)]
assert not (errors:=validate_document(res,repo_root=root)),errors
assert file.read_bytes()==prev
tmp=work/'gregory-draft-check.yaml'; assert not tmp.exists()
tmp.write_bytes(body.encode('utf8')); tmp.replace(file)
print(f'Valid {len(res["segments"])} segments; {len(rows)} new {rows[0]["id"]}–{rows[-1]["id"]}; total {sum(len(s["translation_ja"]) for s in res["segments"])} characters; SHA256 {sha256(file.read_bytes()).hexdigest()}')

