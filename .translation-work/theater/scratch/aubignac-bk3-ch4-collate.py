from pathlib import Path
import hashlib,yaml
p=Path('../drafts/theatre/aubignac-pratique-du-theatre-1657-fr-ja.yaml')
old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='258a6a60f0f0efbfa5e4bfcbeb435e670126591821f5ba161583b021019adc2f'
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
upd(443,'translation_ja','われわれ','わたしたち') if False else None
s[id(443)]['translation_ja']=s[id(443)]['translation_ja'].replace('われわれ','わたしたち')
s[id(449)]['source_languages']=['la','grc']
emph(442,'Des Chœurs.')
emph(445,'Le Chœur est une troupe d’Acteurs representans l’assemblée de ceux qui s’estoient rencontrez, ou qui vray-semblablement se devoient ou pouvoient rencontrer au lieu où s’est passée l’action exposée sur la Scéne.','l’Hecube','Cyclope','l’Antigone','l’Aiax','Promethée','les Sept devant Thèbes','Thebaïde','Que la Tragédie n’a jamais esté sans Chœur','Chevaliers')
emph(447,'Un Client oysif & qui ne donne qu’une soigneuse bien-veillance à ceux qu’il assiste','l’Aiax furieux','Suppliantes','Rhesus','Troades','Harangueuses','l’Antigone')
emph(450,'Rhesus','Grenouilles','Thesmophories','Suppliantes','Harangueuses','Tesmophories')
emph(454,'Que les Chœurs furent transportez des hymnes saintes dans les fables','& qu’au commencement ils n’estoient que d’une seule personne, comme dans le Curculion de Plaute')
emph(457,'Curculion','Une licence du Poëte & un trait de la Vieille Comédie, qui ne peut faire ny exemple ny regle.','Terence Justifié')
emph(459,'Proscenium','Que c’est tout ce qui se passe devant l’entrée du Chœur','l’Aiax','Rhesus','Harangueuses','le Chœur','l’Agamemnon','les Sept devant Thebes')
emph(461,'Suppliantes')
emph(463,'Harangueuses')
emph(470,'Nuées')
rows=[
(150,445,'Que la Tragédie n’a jamais esté sans Chœur','悲劇が合唱隊を欠いたことは一度もない'),
(151,447,'Un Client oysif & qui ne donne qu’une soigneuse bien-veillance à ceux qu’il assiste','その場で何もせず、つき従う相手に気遣いと好意を向けるだけの従者'),
(152,447,'selon l’art Poëtique au sens d’Aristote & d’Horace','アリストテレスとホラティウスによる詩作の技'),
(153,454,'Que les Chœurs furent transportez des hymnes saintes dans les fables','合唱隊は聖なる賛歌から寓話'),
(154,454,'& qu’au commencement ils n’estoient que d’une seule personne, comme dans le Curculion de Plaute','初めはプラウトゥスの『クルクリオ』のように一人しかいなかった'),
(155,459,'le Chœur estoit consideré comme un autre Acteur','合唱隊はほかの登場人物と同じ扱い'),
(156,470,'Dion en faveur de Platon, qui fut au commencement Poëte Tragique','ディオンが、初めは悲劇詩人だったプラトンのためにそうした'),
]
for n,k,fr,ja in rows:
 r=next(x for x in d['references'] if x['id']==f'aubignac-ref-{n:02}')
 assert r['from']['segment_id']==id(k)
 r['from']['source_span']=span(s[id(k)]['source_text'],fr)
 r['from']['translation_span']=span(s[id(k)]['translation_ja'],ja)
def lyon(page):
 return dict(source_id='lyon-1657',precision='page',printed_page=str(page),url=f'https://books.google.com/books?id=ME0ek0FB0DYC&pg=PA{page}')
loc=lyon(261)
u=s[id(457)]
u['source_locations'].append(loc)
u['source_variants']=[dict(kind='comparison',text='qui',source_locations=[loc],description_ja='原刊261頁の語は主底本で墨と手書きに覆われ、同年のリヨン本で印刷「qui」を確認した。')]
loc=lyon(262); am=dict(source_id='amsterdam-1715',precision='page',printed_page='186',url='https://archive.org/details/lapratiqueduth01aubi/page/n199/mode/1up')
u=s[id(459)]
u['source_locations'].extend([loc,am])
u['source_variants']=[dict(kind='comparison',text='& Proscenium',source_locations=[loc],description_ja='原刊262頁：主底本の行間・欄外にはこの箇所を訂正する手書きがある。印刷「& Proscenium」は同年のリヨン本で確認し、原文では印刷を採った。このままでは文のつながりが不自然なので、訳は1715年版の読みで補った。'),dict(kind='comparison',text='ou Proscenium ; il étoit',source_locations=[am],description_ja='1715年版186頁の印刷。舞台（プロスケニウム）のやや下に、合唱隊が腰掛ける専用の場所があった、という意味に解して訳した。')]
for x in d['scope']['included']:
 if x['source_id']=='lyon-1657':
  x['description_ja']=x['description_ja'].replace('当面、','').rstrip('。')+'。原刊261–262頁の墨消し・手書きの下の印刷も同年本で確認した。'
 if x['source_id']=='amsterdam-1715':
  x['description_ja']=x['description_ja'].rstrip('。')+'。原刊262頁の「& Proscenium estoit」の構文は、1715年版186頁の明示された読みを訳の補助に用いた。'
class D(yaml.SafeDumper):
 def ignore_aliases(self,x):return True
D.add_representer(str,lambda d,s:d.represent_scalar('tag:yaml.org,2002:str',s,style=('|' if '\n' in s else '"')))
b=yaml.dump(d,Dumper=D,sort_keys=False,allow_unicode=True,width=100000)
assert yaml.safe_load(b)==d
q=p.with_suffix('.yaml.pending');assert p.read_bytes()==old
with q.open('x',encoding='utf-8',newline='\n') as f:f.write(b)
q.replace(p)
print(len(d['segments']),sum(len(v['translation_ja']) for v in d['segments']),len(d['notes']),hashlib.sha256(p.read_bytes()).hexdigest())
