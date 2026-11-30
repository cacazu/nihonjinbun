from pathlib import Path
from datetime import datetime, timezone
from importlib.util import spec_from_file_location, module_from_spec
import sys,hashlib,yaml
ws=Path.cwd().parent
p=ws/'drafts'/'theatre'/'appia-oeuvre-art-vivant-1921-fr-ja.yaml'
before=p.read_bytes()
assert hashlib.sha256(before).hexdigest()=='051a134b05e027f094af0928facf9045b91a3f0369628455914ae2cc3f737c60'
d=yaml.safe_load(before)
sid='appia-editorial-poem-103'
a=d['segments'][206]
assert a['id']=='appia-0207' and a['section_id']=='flame' and d['segments'][207]['id']=='appia-0208'
assert a['source_locations'][0]['printed_page']=='103'
url='https://archive.org/details/loeuvredartvivan00appiuoft/page/n108/mode/1up'
location=dict(source_id='print',precision='page',printed_page='103',pdf_page=109,url=url)
label='原刊103頁を見る'
ja='訳者注：原刊103頁には、ジャック・シュヌヴィエール（Jacques Chenevière）の署名入りの詩があります。この版にはその原文・訳文を掲載していません。'+label+'。'
start=ja.index(label)
d['segments'].insert(207,dict(id=sid,section_id='flame',kind='paragraph',origin='editorial',source_text=None,source_languages=[],source_locations=[location],translation_ja=ja,translation_status='reviewed'))
d['references'].append(dict(id='appia-poem-103-source',kind='cross_reference',origin='translator',status='verified',**{'from':{'segment_id':sid,'translation_span':dict(start=start,end=start+len(label),exact=label)},'to':dict(type='source_location',location=location)}))
d['scope']['excluded'][1]['description_ja']='第8節の原刊103頁（PDF109頁）にあるジャック・シュヌヴィエールの署名詩は、掲載に必要な権利を確認できなかったため原文・日本語訳とも収録しない。該当箇所に著者名と原刊頁へのリンクを示した。'
d['sources'][0]['work_rights']['jurisdiction']='JP / CH / US'
d['sources'][0]['work_rights']['note_ja']='対象はアドルフ・アッピア（1928年没）の文章と素描。別著者ジャック・シュヌヴィエール（1976年没）の署名詩に、この権利表示は適用しない。'
root=Path(__file__).resolve().parents[4]
sys.path.insert(0,str(root/'scripts'))
sys.path.insert(0,str(root/'book-sources'/'translated-yaml'/'scripts'))
import translation_yaml as v
import build_yaml_book_pages as builder
d['workflow']['stage']='ready'
d['workflow']['full_review']['completed_at']=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
d['workflow']['full_review']['content_sha256']=v.content_hash(d)
class D(yaml.SafeDumper):
 def ignore_aliases(self,x):return True
D.add_representer(str,lambda d,s:d.represent_scalar('tag:yaml.org,2002:str',s,style=('|' if '\n' in s else '"')))
content=yaml.dump(d,Dumper=D,sort_keys=False,allow_unicode=True,width=100000)
assert yaml.safe_load(content)==d
orig=yaml.safe_load(before)
assert [s for s in d['segments'] if s['id']!=sid]==orig['segments']
assert d['assets']==orig['assets'] and d['figures']==orig['figures']
assert p.read_bytes()==before
renderdir=Path('appia-release-preflight')
renderdir.mkdir(exist_ok=True)
render=builder.render_body(d,{'slug':'appia-oeuvre-art-vivant'},renderdir,source_root=ws/'drafts')
assert isinstance(render,tuple)
h=render[0]
assert h.index('id="appia-0207"')<h.index('id="'+sid+'"')<h.index('id="appia-0208"')
assert f'href="{url}"' in h and label in h
assert h.count('<figure ')==19,len(h)
assert len(list((renderdir/'figures').glob('*.png')))==19
(renderdir/'body.html').write_text(h,encoding='utf-8')
nextfile=p.with_suffix('.yaml.pending')
with nextfile.open('x',encoding='utf-8',newline='\n') as f:f.write(content)
nextfile.replace(p)
print('draft SHA',hashlib.sha256(p.read_bytes()).hexdigest(),'review content SHA',d['workflow']['full_review']['content_sha256'],'301 segments; 19 figures')
