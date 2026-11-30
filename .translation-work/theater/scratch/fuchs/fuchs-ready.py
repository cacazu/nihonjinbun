from pathlib import Path
import copy, hashlib, sys, yaml, re, os
from datetime import datetime,timezone
from collections import Counter
from PIL import Image
from lxml import html as lhtml
D=Path(__file__).resolve().parent
N=D.parents[3]
H=Path(__file__).resolve().parents[5]
W=D.parents[1]/'drafts/fuchs'
FILE=W/'fuchs-revolution-of-the-theatre-de-ja.yaml'
c=D/'fuchs-qa-candidate.yaml'
sha=lambda raw:hashlib.sha256(raw).hexdigest()
assert sha(c.read_bytes())=='a4faaea0dd51f45b5c402f896519e60693df9842ac603e3df2258875655407e1'
assert sha(FILE.read_bytes())=='920294a9b4a794a6fbc3d97b68928540a2c944e5c5b3f78b045f45f57cbb14fc'
sys.path.insert(0,str(H/'scripts'))
sys.path.insert(0,str(H/'book-sources/translated-yaml/scripts'))
from translation_yaml import load_document,validate_document,content_hash
from build_yaml_book_pages import render_body
b=load_document(c)
assert len(b['segments'])==575 and len(b['notes'])==19 and len(b['figures'])==17 and len(b['references'])==32
for s in b['segments']:
    if s['translation_status']=='draft': s['translation_status']='reviewed'
assert [s['id'] for s in b['segments'] if s['translation_status']!='reviewed']==['appendix-p109']
ids=[s['id'] for k in ('sections','segments','notes','references','assets','figures') for s in b[k]]
assert len(ids)==len(set(ids))==676
assert [g['segment_ids'] for g in b['scope']['known_gaps']]==[['appendix-p109']]
assert len(b['scope']['excluded'])==1
raw_counts=Counter(x['kind'] for x in b['segments'])
assert not raw_counts.get('index_entry') # No printed index in this volume.
for a in b['assets']:
    p=(W/a['path']).resolve()
    assert p.is_relative_to(W)
    raw=p.read_bytes()
    assert sha(raw)==a['sha256'] and len(raw)==a['bytes']
    with Image.open(p) as im:
        assert im.size==(a['width'],a['height'])
        im.verify()
b['workflow']['stage']='ready'
b['workflow']['full_review']=dict(status='complete',completed_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),reviewed_by='日本人文編集（前付・第1～9章と付録の原文・訳を分担で独立対照）',content_sha256=content_hash(b))
assert not validate_document(b,W)
rd=D/'release-preflight'
rd.mkdir(exist_ok=True)
skip=['half-title-section','title-page','contents','preface','frontispiece','colophon-section']
book=render_body(b,dict(slug='die-revolution-des-theaters',speech_skip_sections=skip),rd,source_root=W)
html=book[0]
(rd/'body.html').write_text(html,encoding='utf8')
s=lhtml.fromstring(html)
assert len(s.xpath('//figure[@class="yaml-book-figure"]'))==17
ids=s.xpath('//@id')
assert len(ids)==len(set(ids))
assert s.xpath('//*[@id="plate-206-editorial"]//a[@href="#chapter-06-p005"]')
assert s.xpath('//*[@id="appendix-p109-translator-note-body"]//a[@href="https://digi.ub.uni-heidelberg.de/diglit/kk1908/0465"]')
assert '原刊頁リンクの付与を推奨' not in html
for i in range(1,12): assert s.xpath(f'//*[@id="contents-entry-{i:02}"]//a[starts-with(@href,"#")]')
assert all(t[1:] in ids for t in s.xpath('//a[starts-with(@href,"#")]/@href') if len(t)>1)
assert '五つの発言' in html
class Dumper(yaml.SafeDumper):
    def ignore_aliases(self,o): return True
    def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
Dumper.add_representer(str,lambda d,s:d.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s else '"'))
out=yaml.dump(b,Dumper=Dumper,allow_unicode=True,sort_keys=False,width=100000,line_break='\n').encode('utf8')
cand=D/'fuchs-ready.yaml'; cand.write_bytes(out)
assert load_document(cand)==b
assert not validate_document(load_document(cand),W)
print('READY',sha(out),b['workflow']['full_review']['content_sha256'],len(ids),len(html),'figures 17, 575 segments, footnotes 19, historical index not present, 11 original contents links')
if '--write' in sys.argv:
    t=D/'fuchs-ready-write.tmp'
    assert not t.exists()
    t.write_bytes(out)
    os.replace(t,FILE)
    assert FILE.read_bytes()==out
