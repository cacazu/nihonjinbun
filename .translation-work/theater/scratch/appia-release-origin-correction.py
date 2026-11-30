from pathlib import Path
import sys,hashlib,yaml
ws=Path.cwd().parent
p=ws/'drafts'/'theatre'/'appia-oeuvre-art-vivant-1921-fr-ja.yaml'
old=p.read_bytes();assert hashlib.sha256(old).hexdigest()=='45637aa152c0964a75057fd427f4e8d3319aff274e26955aa25d2f2e051a2330'
root=Path(__file__).resolve().parents[4]
sys.path[:0]=[str(root/'scripts'),str(root/'book-sources'/'translated-yaml'/'scripts')]
from translation_yaml import content_hash
from build_yaml_book_pages import render_body
d=yaml.safe_load(old);note=d['segments'][207]
assert note['id']=='appia-editorial-poem-103' and note['origin']=='editorial'
note['origin']='translator'
d['workflow']['full_review']['content_sha256']=content_hash(d)
target=Path('appia-release-preflight')
h,_=render_body(d,{'slug':'appia-oeuvre-art-vivant'},target,source_root=ws/'drafts')
site='https://archive.org/details/loeuvredartvivan00appiuoft/page/n108/mode/1up'
assert h.index('id="appia-0207"')<h.index('id="appia-editorial-poem-103"')<h.index('href="'+site+'"')<h.index('id="appia-0208"')
assert h.count('<figure ')==19 and h.count('原刊103頁を見る')==1
(target/'body.html').write_text(h,encoding='utf-8')
class D(yaml.SafeDumper):
 def ignore_aliases(self,x):return True
D.add_representer(str,lambda d,s:d.represent_scalar('tag:yaml.org,2002:str',s,style=('|' if '\n' in s else '"')))
b=yaml.dump(d,Dumper=D,sort_keys=False,allow_unicode=True,width=100000)
t=p.with_suffix('.yaml.pending'); assert p.read_bytes()==old
with t.open('x',encoding='utf-8',newline='\n') as f:f.write(b)
t.replace(p)
print('final sha',hashlib.sha256(p.read_bytes()).hexdigest(),'review',content_hash(d))
