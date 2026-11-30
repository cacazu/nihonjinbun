from pathlib import Path
import hashlib,yaml
p=Path('../drafts/theatre/aubignac-pratique-du-theatre-1657-fr-ja.yaml')
old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='37e53c50cc95d907817fa7f0ffac921a5b84d5f16cf800f159d5cc3cfae2c251'
d=yaml.safe_load(old)
s={v['id']:v for v in d['segments']}
def span(t,exact):
 i=t.index(exact)
 return dict(start=i,end=i+len(exact),exact=exact)
def replace(k,field,a,b):
 u=s[k]
 assert u[field].count(a)==1,(k,a)
 u[field]=u[field].replace(a,b)
replace('aubignac-0282','translation_ja','その憐れみが非常に強く、心を打つものになる。','その憐れみは非常に強くなり、悲劇ならではの喜びをもたらす。')
replace('aubignac-0287','translation_ja','同時代の作者たちには、静かにしておいてもらおう。','同時代の作者たちについては、とやかく言わずにおこう。')
replace('aubignac-0285','source_text','[dont je me suis toûjours fort étonné ; car il n’en ignore pas la regle, & ne manque ni de lumieres ni de forces pour faire ces achévemens pour peu qu’il se mette en peine d’y mediter.]','[dont je me suis toûjours fort étonné ; car il n’en ignore pas la regle, & ne manque ni de lumieres ni de forces pour faire ces achévemens pour peu qu’il se mette en peine d’y mediter.]')
for k,phrases in {
 'aubignac-0279':['Catastrophe','le Stichus'],
 'aubignac-0282':['Que les Incidens qui ne sont pas preparez, péchent souvent contre la vray-semblance par leur trop grande precipitation','la Mort de Cesar','le Martyre de Polieucte','la Marianne','le Comte d’Essaix'],
 'aubignac-0285':['Qu’est devenu quelque Personnage interessé dans les grandes intrigues du Theatre','Quels sont les sentimens de quelqu’un des principaux Acteurs aprés le dernier evenement qui fait cette Catastrophe','la Panthée','le Cid'],
 'aubignac-0286':['Des Discours Pathétiques','l’Horace','Timocrate'],
}.items():
 u=s[k]
 for exact in phrases:
  u.setdefault('annotations',[]).append(dict(side='source',kind='emphasis',span=span(u['source_text'],exact)))
for n,k,fr,ja in [
 (60,'aubignac-0279','qu’un renversement des premieres dispositions du Theatre','劇のはじめの形勢の逆転'),
 (61,'aubignac-0282','Aristote & tous ceux qui l’ont suivy','アリストテレスとその教えに従ったすべての人々'),
]:
 r=next(x for x in d['references'] if x['id']==f'aubignac-ref-{n:02}')
 assert r['from']['segment_id']==k
 r['from']['source_span']=span(s[k]['source_text'],fr)
 r['from']['translation_span']=span(s[k]['translation_ja'],ja)
loc=dict(source_id='amsterdam-1715',precision='page',printed_page='126',url='https://archive.org/details/lapratiqueduth01aubi/page/n139/mode/1up')
u=s['aubignac-0285']
u['source_locations'].append(loc)
u['source_variants']=[dict(kind='comparison',text=u['source_text'].split('[')[1][:-1],source_locations=[loc],description_ja='原刊179頁の「Autheur」に続くコルネイユ評の末尾は紙を貼ったような白地で読めない。1715年版126頁にある文を角括弧で比較補足した。')]
for sc in d['scope']['included']:
 if sc.get('source_id')=='amsterdam-1715':
  sc['description_ja']=sc['description_ja'].rstrip('。')+'。原刊179頁で覆われた『ル・シッド』に続くコルネイユ評末尾は、1715年版126頁を比較補足として採った。'
class D(yaml.SafeDumper):
 def ignore_aliases(self,x):return True
D.add_representer(str,lambda d,s:d.represent_scalar('tag:yaml.org,2002:str',s,style=('|' if '\n' in s else '"')))
b=yaml.dump(d,Dumper=D,sort_keys=False,allow_unicode=True,width=100000)
assert yaml.safe_load(b)==d
q=p.with_suffix('.yaml.pending');assert p.read_bytes()==old
with q.open('x',encoding='utf-8',newline='\n') as f:f.write(b)
q.replace(p)
print(len(d['segments']),sum(len(v['translation_ja']) for v in d['segments']),len(d['notes']),hashlib.sha256(p.read_bytes()).hexdigest())
