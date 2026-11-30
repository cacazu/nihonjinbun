from pathlib import Path
import hashlib,re,yaml
p=Path('../drafts/theatre/aubignac-pratique-du-theatre-1657-fr-ja.yaml')
old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='9ca3e4a4ec47227a7a2c803f5076294f7f8bda3cff1c4b2ec4af5dadf6d52e6e'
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
emph(538,'DES MONOLOGUES','Discours d’un seul Personnage.')
emph(539,'Monologue','la Monodie des Anciens','la Cassandre')
emph(547,'Recit d’un seul Personnage','appelle Monodie')
emph(557,'Des A-parte','Des Discours faits comme en soy-même en la présence d’autruy.')
emph(558,'A-parte')
emph(560,'l’Agamemnon')
emph(567,'Mostellaria','Qu’est-ce que tu dis ainsi en toy-même ?','l’Aulularia','Qu’elle aymoit mieux estre penduë que de servir davantage Euclion avare & insensé','Voyez comment cette Peste murmure en elle-mesme.')
emph(572,'Que les Poëtes pourroient faire des A-parte raisonnables si l’on avoit écrit sur l’un des costez du Theatre','Dans la Gaule','ils joüent maintenant les Comédies de telle sorte, que toutes choses sont exposées aux yeux des Spectateurs, toutes les Décorations se voyent sur l’Echafaut, les Personnages ne disparoissent jamais, ceux qui se taisent sont reputez absens ; mais certes il est bien ridicule que les Spectateurs connoissent bien que tu entends & que tu vois, & que toy-même n’entende pas ce qu’un autre dit de toy-même en ta presence, comme si tu n’estois pas où tu es ; & neantmoins le plus grand artifice du Poëte est de suspendre les esprits, & de leur faire toûjours attendre quelque nouveauté ; mais là, il ne se fait rien de nouveau, & l’on est plûtost rassasié qu’en appétit.')
emph(574,'Des Stances.')
emph(576,'Communs','vers Lyriques')
emph(577,'l’Andromache','une Elegie')
s[id(546)]['source_languages']=['grc']
s[id(548)]['source_languages']=['la','grc']
rows=[
(175,539,'la Monodie des Anciens','古代の人々の「モノディア」'),
(176,539,'la Monodie soit une Piéce de Poësie','モノディアは確かに'),
(177,539,'les Vers lugubres qui se chantoient par l’un de ceux qui composoient le Chœur en l’honneur d’un Mort','死者を敬うために合唱隊の一人が歌った、悲しみの詩句'),
(178,539,'au rapport d’Aristoxene','アリストクセノスの記述では'),
(179,539,'la Cassandre de Lycophron','リュコプロンの『カッサンドラ』'),
(180,545,'le mot Grec','ギリシア語のこの語'),
(181,547,'Recit d’un seul Personnage','一人の登場人物の語り'),
(182,547,'le discours d’Electre seule dans Euripide','エウリピデスの劇でエレクトラが一人で語る台詞'),
(183,561,'quoy qu’en die Scaliger','スカリゲルが舞台にまことに寛容なあまり何と言おうと'),
(184,567,'Qu’est-ce que tu dis ainsi en toy-même ?','あんなふうに一人で、何を言っているのだ'),
(185,567,'Voyez comment cette Peste murmure en elle-mesme.','見ろ、この厄介者めが何やら独りでつぶやいているぞ'),
(186,572,'voicy comme il en parle','彼の言い方はこうである'),
]
for n,k,fr,ja in rows:
 r=next(x for x in d['references'] if x['id']==f'aubignac-ref-{n:02}')
 assert r['from']['segment_id']==id(k)
 r['from']['source_span']=span(s[id(k)]['source_text'],fr)
 r['from']['translation_span']=span(s[id(k)]['translation_ja'],ja)
def lyon(page):
 return dict(source_id='lyon-1657',precision='page',printed_page=str(page),url=f'https://books.google.com/books?id=ME0ek0FB0DYC&pg=PA{page}')
for n,pages in [(561,[334]),(572,[339]),(576,[345]),(577,[345,346])]:
 u=s[id(n)];locs=[lyon(x) for x in pages]
 u['source_locations'].extend(locs)
 u['source_variants']=[dict(kind='comparison',text=piece,source_locations=locs,description_ja='Acting Archives底本の抹消ないし後筆が重なる箇所を、同年リヨン本の印刷で照合し、角括弧で採録した。') for piece in re.findall(r'\[([^\]]+)\]',u['source_text'])]
for x in d['scope']['included']:
 if x['source_id']=='lyon-1657':
  x['description_ja']=x['description_ja'].rstrip('。')+'。原刊334・339・345–346頁にも同年本の印刷から補った語句がある。'
class D(yaml.SafeDumper):
 def ignore_aliases(self,x):return True
D.add_representer(str,lambda d,s:d.represent_scalar('tag:yaml.org,2002:str',s,style=('|' if '\n' in s else '"')))
b=yaml.dump(d,Dumper=D,sort_keys=False,allow_unicode=True,width=100000)
assert yaml.safe_load(b)==d
q=p.with_suffix('.yaml.pending');assert p.read_bytes()==old
with q.open('x',encoding='utf-8',newline='\n') as f:f.write(b)
q.replace(p)
print(len(d['segments']),sum(len(v['translation_ja']) for v in d['segments']),len(d['notes']),hashlib.sha256(p.read_bytes()).hexdigest())
