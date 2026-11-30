from pathlib import Path
import hashlib,yaml
p=Path('../drafts/theatre/aubignac-pratique-du-theatre-1657-fr-ja.yaml')
old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='2d1abd1e09127f5deb12fef81efedde4625d66ecbbbfbe06d6c80715112cab5d'
d=yaml.safe_load(old)
s={v['id']:v for v in d['segments']}
def id(n):return f'aubignac-{n:04}'
def span(t,exact):
 i=t.index(exact)
 return dict(start=i,end=i+len(exact),exact=exact)
def upd(n,field,a,b):
 u=s[id(n)]; t=u[field];assert t.count(a)==1,(n,a)
 u[field]=t.replace(a,b)
def emph(n,*phrases):
 u=s[id(n)]
 for x in phrases:
  u.setdefault('annotations',[]).append(dict(side='source',kind='emphasis',span=span(u['source_text'],x)))
upd(425,'translation_ja','この呼び名は、アイスキュロスが加えた第二の俳優に対して使われるようになった。','アイスキュロスが第二の俳優を加えて初めて、第二との区別でそう呼ばれるようになった。')
s[id(418)]['source_languages']=['fr','grc','la']
for n in (419,427,435):s[id(n)]['source_languages']=['la','grc']
emph(412,'Des Acteurs anciens, ou premiers recitateurs des Episodes, contre l’opinion de quelques Modernes.')
emph(414,'la Trouppe des Comédiens','Qu’autres-fois le Chœur seul joüoit toute la Tragedie','Qu’en cela cét Autheur nous apprend qu’autres-fois les Histrions joüoient, sans musique & sans danse','Que l’Histrion introduit par Thespis, estoit un Personnage bouffon qui chantoit seul, qui dansoit & joüoit ensemble des instrumens ; & qu’Eschyle apres y en introduisit deux, separant la Danse du Chant & des instrumens ; & que Sophocle en fit trois pour ces trois actions differentes.')
emph(415,'Chœur','Troupe','Qu’on portoit aux autres Troupes les Piéces faciles à representer.')
emph(416,'Que la Tragédie serieuse ou bouffonne, n’estoit faite au commencement que par le Chœur','Que la Tragédie n’avoit point d’Histrions','Hypocrites','Representateurs d’autres hommes que ce qu’ils sont','Eileos','Artisans','Ministres de Bacchus','Thespia','Danseurs','Que quand on vit arriver sur le Theatre les Joüeurs d’instrumens sans danser avec le reste du Chœur, & le Chœur chanter & danser sans joüer des instrumens, on s’en fascha comme d’une nouveauté contraire à la coûtume.','Eumenides')
emph(423,'Que par le moyen des trois Acteurs introduits par ces trois grandes lumieres du Theatre, Thespis, Æschyle, & Sophocle, la Tragédie receût toute sa splendeur & sa derniere perfection')
emph(425,'Discours principal','Chant principal','Que par ce moyen il osta du Theatre les longues & ennuyeuses Monodies, ou Recits d’une seule personne, mettant en leur place les entretiens, ou devis de differens Acteurs.','le Chant d’un seul','Chanter pour Reciter','Qu’au commencement la Tragédie estoit Monoprosope','& qu’Æschyle y porta les entretiens de plusieurs','Principal discours','Recits d’une seule personne')
emph(430,'Protagoniste','Deuteragoniste','Tritagoniste','Danseur','Musicien','Que souvent entre les Acteurs Grecs, celuy qui fait le second ou le troisiéme personnage, quoy qu’il ayt la voix plus forte que le premier, la modere & la tient plus basse pour ne pas paroistre à son desavantage.','Que les Tritagonistes agissent tousjours avec beaucoup de moderation.')
emph(434,'Faire le troisiéme discours pour le troisiéme personnage ou Tritagoniste')
rows=[
(133,416,'Que la Tragédie n’avoit point d’Histrions','悲劇には演技者がいなかった'),
(134,416,'au rapport de Julius Pollux','ユリウス・ポルクスによれば'),
(135,416,'Artisans, ou Ministres de Bacchus','バックスの芸人あるいは奉仕者'),
(136,416,'que même on loüoit à prix d’argent','金で雇われることすらあった'),
(137,416,'representer par la danse ce qu’ils avoient exprimé par leurs vers','詩句で表したことを踊りでうまく表す'),
(138,416,'& Horace nous dit clairement','またホラティウスも'),
(139,425,'Discours principal, & non pas Chant principal','「主たる台詞」と呼び、「主たる歌」とは呼ばない'),
(140,425,'Et Philostrate','ピロストラトスは'),
(141,425,'Aussi quand Scaliger écrit la même chose','同じことを書くスカリゲルも'),
(142,425,'que Donat dit avoir esté prononcez par les Histrions & non pas chantez','ドナトゥスによれば、そうした対話は演技者たちが台詞として語ったのであって、歌ったのではない'),
(143,430,'l’Histrion introduit par Thespis est nommé Protagoniste','テスピスが入れた演技者はプロタゴニステース'),
(144,430,'Et pour cela Ciceron écrit','このためキケロは'),
(145,430,'Et Porphyre a dit','ポルピュリオスも'),
(146,434,'D’où vient que Demosthenes dit','だからデモステネスは'),
(147,436,'ce qu’il fit peut-estre à l’imitation des Grecs','彼はギリシア人をまねたのかもしれない'),
(148,438,'toute la Tragédie & toute la Comédie','悲劇と喜劇のすべて'),
(149,438,'comme il se voit dans Plutarque','プルタルコスやルキアノスに見られるように'),
]
for n,k,fr,ja in rows:
 r=next(x for x in d['references'] if x['id']==f'aubignac-ref-{n:02}')
 assert r['from']['segment_id']==id(k)
 r['from']['source_span']=span(s[id(k)]['source_text'],fr)
 r['from']['translation_span']=span(s[id(k)]['translation_ja'],ja)
class D(yaml.SafeDumper):
 def ignore_aliases(self,x):return True
D.add_representer(str,lambda d,s:d.represent_scalar('tag:yaml.org,2002:str',s,style=('|' if '\n' in s else '"')))
b=yaml.dump(d,Dumper=D,sort_keys=False,allow_unicode=True,width=100000)
assert yaml.safe_load(b)==d
q=p.with_suffix('.yaml.pending');assert p.read_bytes()==old
with q.open('x',encoding='utf-8',newline='\n') as f:f.write(b)
q.replace(p)
print(len(d['segments']),sum(len(v['translation_ja']) for v in d['segments']),len(d['notes']),hashlib.sha256(p.read_bytes()).hexdigest())
