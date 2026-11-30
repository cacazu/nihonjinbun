from pathlib import Path
import hashlib,yaml
p=Path('../drafts/theatre/aubignac-pratique-du-theatre-1657-fr-ja.yaml')
old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='d23d3bc30af556b899d0c400af19f0a9b1f17ac6511e893ba2c6991f05851e11'
d=yaml.safe_load(old)
s={v['id']:v for v in d['segments']}
def id(n):return f'aubignac-{n:04}'
def span(t,exact):
 i=t.index(exact)
 return dict(start=i,end=i+len(exact),exact=exact)
def emph(n,*phrases):
 u=s[id(n)]
 for x in phrases:
  u.setdefault('annotations',[]).append(dict(side='source',kind='emphasis',span=span(u['source_text'],x)))
emph(504,'Des Intervalles des Actes.')
emph(507,'Qu’il n’y a point d’homme qui voulust faire une Oraison d’une seule periode, encore qu’il eust l’haleine assez bonne & assez longue pour la reciter')
emph(513,'Rétablissement du Theatre François','du Theatre')
u=s[id(505)]
r=next(x for x in d['references'] if x['id']=='aubignac-ref-168')
assert r['from']['segment_id']==id(505)
r['from']['source_span']=span(u['source_text'],'des actions qui seroient horribles à voir & à faire')
r['from']['translation_span']=span(u['translation_ja'],'見るにも行うにもむごい行為')
for n,page,cor in [(507,305,'aucun'),(513,310,'dans')]:
 u=s[id(n)]
 loc=dict(source_id='lyon-1657',precision='page',printed_page=str(page),url=f'https://books.google.com/books?id=ME0ek0FB0DYC&pg=PA{page}')
 u['source_locations'].append(loc)
 u['source_variants']=[dict(kind='comparison',text=cor,source_locations=[loc],description_ja='主底本の墨消しないし手書きで隠れる印刷は同年リヨン本で確認した。')]
for x in d['scope']['included']:
 if x['source_id']=='lyon-1657':
  x['description_ja']=x['description_ja'].rstrip('。')+'。原刊305・310頁の墨消しと手書きも同年本の印刷で補った。'
class D(yaml.SafeDumper):
 def ignore_aliases(self,x):return True
D.add_representer(str,lambda d,s:d.represent_scalar('tag:yaml.org,2002:str',s,style=('|' if '\n' in s else '"')))
b=yaml.dump(d,Dumper=D,sort_keys=False,allow_unicode=True,width=100000)
assert yaml.safe_load(b)==d
q=p.with_suffix('.yaml.pending');assert p.read_bytes()==old
with q.open('x',encoding='utf-8',newline='\n') as f:f.write(b)
q.replace(p)
print(len(d['segments']),sum(len(v['translation_ja']) for v in d['segments']),len(d['notes']),hashlib.sha256(p.read_bytes()).hexdigest())
