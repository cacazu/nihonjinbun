from pathlib import Path
import hashlib, yaml
p=Path('../drafts/theatre/aubignac-pratique-du-theatre-1657-fr-ja.yaml')
old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='8cf7bbc6378735748883115c6aa73fa32927a003afbaad0c5156ecf92688629a'
d=yaml.safe_load(old)
s={u['id']:u for u in d['segments']}
u=s['aubignac-0103']
u['source_text']=u['source_text'].replace('ut hanc','ne hanc')
u['translation_ja']=u['translation_ja'].replace('始まったこの喜劇を終わりまで運ぶために','始まったこの喜劇をあっけなく終わらせないために')
u['source_variants']=[dict(kind='diplomatic',text='ne',source_locations=u['source_locations'],description_ja='底本原刊57頁の引用は ne。Gallica bpt6k33071t 所収の Havet 校訂本文は Ut とし、校異に Ne と記す。ここでは底本の読みを保った。')]
u=s['aubignac-0107']
u['source_variants']=[dict(kind='diplomatic',text='Profectò',source_locations=u['source_locations'],description_ja='底本59頁の欄外引用の語頭は印刷欠けがあるため、字形と引用元から補った。劇中の話者の区分は底本に従った。')]
quotes={
 'aubignac-0101':['Dans son Amphitryon','Je suis Jupiter, & me change en Amphitryon quand il me plaist, paroissant ainsi & pour l’amour de vous','afin de continuer cette Comedie, & pour l’amour d’Alcmene, afin qu’elle soit reconnuë innocente.'],
 'aubignac-0104':['Aulularia','De quoy riez vous ? je vous connois tous, & sçay bien qu’il y a parmy vous beaucoup de Larrons.'],
 'aubignac-0106':['Pœnulus','Voyez, c’est de l’or','Ouy, Messieurs, mais de l’or de Comedie, dont on engraisse les Bœufs en Barbarie, qui neantmoins doit passer pour bon or en cette Piece','Cistellaria','Mercator','Mostellaria','Pseudolus','Perse','Rudens','Sticus','Trinummus','Truculentus'],
 'aubignac-0108':['Pseudolus','Que ne pries-tu aussi ces Spectateurs ?','Ils n’ont pas accoustumé de me prier, ni moy eux ; mais si vous voulez, Messieurs, témoigner que nostre Troupe & cette Comedie vous ont contentez, je vous prieray pour demain.'],
 'aubignac-0110':['Rudens',"Je vous en prierois bien aussi Messieurs, mais je n’ay rien à luy donner : il n’y a rien de bon ni de prest chez moy, & je veux croire que vous estes priez de souper en ville, mais s’il vous plaist donner vostre approbation à cette Comedie, je vous prie de venir tous soupper chez moy, d’aujourd’huy en seize ans.",'Asinaria','les Captifs'],
}
for key, spans in quotes.items():
 u=s[key]
 u['annotations']=[]
 for q in spans:
  a=u['source_text'].index(q)
  u['annotations'].append(dict(side='source',kind='emphasis',span=dict(start=a,end=a+len(q),exact=q)))
class D(yaml.SafeDumper):
 def ignore_aliases(self,x):return True
D.add_representer(str,lambda d,s:d.represent_scalar('tag:yaml.org,2002:str',s,style=('|' if '\n' in s else '"')))
b=yaml.dump(d,Dumper=D,sort_keys=False,allow_unicode=True,width=100000)
assert yaml.safe_load(b)==d
q=p.with_suffix('.yaml.pending');assert p.read_bytes()==old
with q.open('x',encoding='utf-8',newline='\n') as f:f.write(b)
q.replace(p)
print('validated model',len(d['segments']),sum(len(s['translation_ja']) for s in d['segments']),len(d['notes']),hashlib.sha256(p.read_bytes()).hexdigest())
