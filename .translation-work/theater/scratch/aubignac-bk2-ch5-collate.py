from pathlib import Path
import hashlib, yaml
p=Path('../drafts/theatre/aubignac-pratique-du-theatre-1657-fr-ja.yaml')
old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='2c8c0b71b30ac6359d31384df610040b1a2ab58af006f56e2513dbc8b10e6673'
d=yaml.safe_load(old)
s={v['id']:v for v in d['segments']}
def span(t,exact):
 i=t.index(exact)
 return dict(start=i,end=i+len(exact),exact=exact)
ia='https://archive.org/details/lapratiqueduth01aubi'
for key,paper,terms,detail in [
 ('aubignac-0199',83,'avantures','初版底本119頁（PDF122葉）の両端に痕跡のある抹消語は、1715年再刊第1冊83頁の紙面で avantures と確認、角括弧で補った。'),
 ('aubignac-0201',84,'d’une Princesse dans le Poëme le mieux reçu de nôtre temps','初版底本120頁（PDF123葉）の抹消された一節は、1715年再刊第1冊84頁の紙面により角括弧で補った。表記は再刊による。作名は両版とも明記されない。'),
]:
 u=s[key]
 assert '['+terms+']' in u['source_text']
 loc=dict(source_id='amsterdam-1715',precision='page',printed_page=str(paper),url=f'{ia}/page/n{paper+13}/mode/1up')
 u['source_locations'].append(loc)
 u['source_variants']=[dict(kind='comparison',text=terms,source_locations=[loc],description_ja=detail)]
s['aubignac-0201']['translation_ja']=s['aubignac-0201']['translation_ja'].replace('恋に、誰もが難を認めたのがその例だ。','恋が広く難ありとされたのがその例だ。')
for key, phrases in {
 'aubignac-0198':['Episode','Une histoire à deux fils','l’Oreste'],
 'aubignac-0199':['Simples','Composez','Reconnoissance','l’Ion','Peripétie','De la disposition du Poëme Dramatique','Poëmes composez'],
 'aubignac-0201':['de Paléne'],
 'aubignac-0202':['dans Paléne'],
}.items():
 u=s[key]
 for phr in phrases:
  exact='Paléne' if phr.endswith('Paléne') else phr
  if exact=='Paléne':
   f=u['source_text'].index(phr)+len(phr)-len(exact)
   loc=dict(start=f,end=f+len(exact),exact=exact)
  else:loc=span(u['source_text'],exact)
  u.setdefault('annotations',[]).append(dict(side='source',kind='emphasis',span=loc))
r=next(x for x in d['references'] if x['id']=='aubignac-ref-39')
u=s['aubignac-0199']
assert r['from']['segment_id']==u['id']
r['from']['source_span']=span(u['source_text'],'Peripétie')
r['from']['translation_span']=span(u['translation_ja'],'急転')
q=d['scope']['included'][1]
assert '同77–78頁。' in q['description_ja']
q['description_ja']=q['description_ja'].replace('同77–78頁。','同77–78頁、原刊119–120頁＝同83–84頁。')
class D(yaml.SafeDumper):
 def ignore_aliases(self,x):return True
D.add_representer(str,lambda d,s:d.represent_scalar('tag:yaml.org,2002:str',s,style=('|' if '\n' in s else '"')))
b=yaml.dump(d,Dumper=D,sort_keys=False,allow_unicode=True,width=100000)
assert yaml.safe_load(b)==d
q=p.with_suffix('.yaml.pending');assert p.read_bytes()==old
with q.open('x',encoding='utf-8',newline='\n') as f:f.write(b)
q.replace(p)
print(len(d['segments']),sum(len(v['translation_ja']) for v in d['segments']),len(d['notes']),hashlib.sha256(p.read_bytes()).hexdigest())
