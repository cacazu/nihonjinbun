from pathlib import Path
import hashlib,yaml
p=Path('../drafts/theatre/aubignac-pratique-du-theatre-1657-fr-ja.yaml')
old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='34b998318520495d938301e09b94570bb42db3938a584e934ecbcfa57907e9ac'
d=yaml.safe_load(old)
s={v['id']:v for v in d['segments']}
def span(t,exact):
 i=t.index(exact)
 return dict(start=i,end=i+len(exact),exact=exact)
u=s['aubignac-0246']
a='古代の作者たちを引こうと思っても、彼らは技法のせいで作品が幾世紀もの間生き残る栄誉を妨げられないどころか、こういうありがたい返事が返ってきた。'
assert a in u['translation_ja']
u['translation_ja']=u['translation_ja'].replace(a,'技法に従いながらも、幾世紀ものあいだ作品が生き残る栄誉を得た古代の作者たちを引こうとすると、こういうありがたい返事が返ってきた。')
s['aubignac-0250']['source_languages']=['it','la']
for key,phrases in {
 'aubignac-0246':['Qu’ils avoient bien travaillé pour leur temps, mais qu’en ce temps icy ils eussent passé pour ridicules'],
 'aubignac-0248':['Epopées en prose','Tour d’un Soleil'],
 'aubignac-0249':['Jour naturel, ou de 24. heures','Jour artificiel'],
 'aubignac-0251':['Une'],
 'aubignac-0252':['Continuë'],
}.items():
 u=s[key]
 for exact in phrases:
  u.setdefault('annotations',[]).append(dict(side='source',kind='emphasis',span=span(u['source_text'],exact)))
for no,key,fr,ja in [
 (50,'aubignac-0246','observerent assez raisonnablement cette regle du Temps','この時間の規則を十分に理にかなう形で守った'),
 (51,'aubignac-0249','comme l’ont bien expliqué Castelvetro & Piccolomini','カステルヴェトロとピッコローミニ'),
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
