from pathlib import Path
import hashlib, yaml
p=Path('../drafts/theatre/aubignac-pratique-du-theatre-1657-fr-ja.yaml')
old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='0067489f58405b2720a47999ff68d7fa37859607607e9b5cffee63d1e6e3330e'
d=yaml.safe_load(old)
s={v['id']:v for v in d['segments']}
s['aubignac-0189']['source_languages']=['grc','la']
s['aubignac-0195']['source_languages']=['fr']
def span(text, exact):
 a=text.index(exact)
 return dict(start=a,end=a+len(exact),exact=exact)
for key, phrases in {
 'aubignac-0188':['Heautontimorumenos','Qu’il ne peut estre considerable selon les Loix, s’il n’est fait d’une seule & unique contexture & sans interruption; autrement qu’on peut dire que ce sont deux Testamens, & tous deux non valables: l’un pour n’avoir pas esté bien achevé, & l’autre pour n’avoir pas esté bien commencé.'],
 'aubignac-0193':['l’Aiax'],
 'aubignac-0194':['le Plutus'],
}.items():
 u=s[key]
 for exact in phrases:
  u.setdefault('annotations',[]).append(dict(side='source',kind='emphasis',span=span(u['source_text'],exact)))
for no,key,fr,ja in [
 (36,'aubignac-0188','non seulement une, mais encore continuë','ただ一つであるばかりでなく、連続していなければならない'),
 (37,'aubignac-0188','le Droit Romain','ローマ法'),
 (38,'aubignac-0194','Mr. Menage','メナージュ氏'),
]:
 r=next(x for x in d['references'] if x['id']==f'aubignac-ref-{no:02}')
 assert r['from']['segment_id']==key
 r['from']['source_span']=span(s[key]['source_text'],fr)
 r['from']['translation_span']=span(s[key]['translation_ja'],ja)
class D(yaml.SafeDumper):
 def ignore_aliases(self,x):return True
D.add_representer(str,lambda d,s:d.represent_scalar('tag:yaml.org,2002:str',s,style=('|' if '\n' in s else '"')))
b=yaml.dump(d,Dumper=D,sort_keys=False,allow_unicode=True,width=100000)
assert yaml.safe_load(b)==d
q=p.with_suffix('.yaml.pending');assert p.read_bytes()==old
with q.open('x',encoding='utf-8',newline='\n') as f:f.write(b)
q.replace(p)
print(len(d['segments']),sum(len(v['translation_ja']) for v in d['segments']),len(d['notes']),hashlib.sha256(p.read_bytes()).hexdigest())
