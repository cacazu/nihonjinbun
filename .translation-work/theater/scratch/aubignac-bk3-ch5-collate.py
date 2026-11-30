from pathlib import Path
import hashlib,yaml
p=Path('../drafts/theatre/aubignac-pratique-du-theatre-1657-fr-ja.yaml')
old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='bbc7cbd4e0eefa0035a1607abd11a0c116f0ad09ed9dc6360c00ec841b2835e5'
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
s[id(475)]['source_languages']=['la','fr']
s[id(492)]['source_languages']=['la','grc']
emph(473,'Des Actes.')
emph(474,'Acte','Episode','Drama')
emph(476,'Actus','Toute la partie de la Tragédie qui est entre deux chants','Rhese','Que le Chœur ne doit rien chanter au milieu des Actes qui ne soit fort convenable au Sujet.','Bacchantes')
emph(479,'les Oyseaux')
emph(481,'Mostellaria')
emph(482,'Que la raison qui obligea Menandre d’oster les Chœurs de la Comédie, & les Poëtes Latins de confondre souvent, c’est à dire, de lier les Actes en telle sorte que l’on n’y remarquoit aucune distinction, fut que les Spectateurs estoient devenus tellement impatiens, qu’ils se retiroient aussi tost que les Acteurs cessoient de paroistre sur la Scéne, pour faire place à la musique qui marquoit les intervalles des Actes')
emph(485,'l’Epidicus','les Bacchides')
emph(486,'Que les Sçavans ne sont pas d’accord que ç’ait esté par cette raison que Menandre osta les Chœurs de la Comédie, & qu’il confondit les Actes','l’Eunuque','Que les Actes en sont plus embarrassez qu’en nulle autre, & que les Sçavans seuls les peuvent distinguer','Tandis que retiré dans la maison je tiendray le grand Conseil de mes fourbes, la musique vous divertira.','l’Heautontimorumenos','l’Amphitryon')
emph(488,'l’Oreste','les Horaces')
emph(490,'la Constitution de la Fable','la Composition de la Tragédie','la Versification')
emph(491,'La Constitution de la Fable','Qu’il est permis au Poëte de supposer quelque chose contre la vray-semblance, pourveu que ce soit hors la fable','Oedipe')
emph(494,'La Composition de la Tragédie','Qu’apres avoir constitué la Fable','il y faut inserer les Episodes','& prendre garde encore qu’ils soient naturellement attachez à la Fable')
emph(495,'la Versification')
emph(500,'l’Heautontimorumenos')
emph(502,'Que le commencement doit estre illustre','L’Oreste','la Marianne')
rows=[
(157,474,'Horace est, je croy, le premier qui nous en a donné le precepte','教えを残したのはホラティウスが最初だとわたしは思う'),
(158,477,'sous le nom de Seneque','セネカの名で伝わる'),
(159,479,'La grande difficulté pourtant','もっとも、そこに'),
(160,482,'Que c’est quand le Theatre demeure vuide, & sans aucun Acteur','舞台が空になって登場人物が一人もいないとき'),
(161,482,'apposer leurs noms dans les inscriptions publiques','公の上演記録に、詩人や主役の演技者とともに自分の名も記させた'),
(162,486,'Que les Actes en sont plus embarrassez qu’en nulle autre','どの作品より幕の区切りが入り組み'),
(163,488,'de prendre l’Action qu’il veut mettre sur le Theatre à son dernier poinct','舞台にかけたい行為を、最後の段階'),
(164,491,'pourveu que ce soit hors la fable','筋の外であれば'),
(165,496,'il faut envisager son Sujet d’un trait d’œil','一目で主題を見渡し'),
(166,496,'que chaque Acte devoit estre ouvert par un nouveau Personnage','どの幕も新しい登場人物が始めなくてはならない'),
(167,502,'Que le commencement doit estre illustre','始まりは輝かしくなければならない'),
]
for n,k,fr,ja in rows:
 r=next(x for x in d['references'] if x['id']==f'aubignac-ref-{n:02}')
 assert r['from']['segment_id']==id(k)
 r['from']['source_span']=span(s[id(k)]['source_text'],fr)
 r['from']['translation_span']=span(s[id(k)]['translation_ja'],ja)
def lyon(page):
 return dict(source_id='lyon-1657',precision='page',printed_page=str(page),url=f'https://books.google.com/books?id=ME0ek0FB0DYC&pg=PA{page}')
groups=[
 (474,(276,),[],'同年リヨン本で、主底本の墨がかかった幕数および「幕」の語史の印刷を照合した。'),
 (476,(279,281),['quinze à seize cens','aussi'],'原刊279頁は主底本で手書きの「ou dix sept-cens」が上書きされている。リヨン本で印刷の「quinze à seize cens」を確認。281頁の「aussi」も同年本の印刷を採る。'),
 (477,(282,),['que quelques-uns ont prise'],'原刊282頁の上書き箇所は、同年リヨン本の印刷を採る。'),
 (479,(283,),['il se trouve','s’y trouve'],'原刊283頁の手書き「il s’y voit」「s’y rencontre」は採らず、同年リヨン本で確認した印刷を採る。'),
 (486,(287,290),['au','dans les','dans le'],'原刊287頁の墨の下および290頁の後筆の下の印刷は、同年リヨン本で確認した。'),
 (488,(291,),None,'原刊291頁末前のコルネイユ『オラース』評は主底本で白く覆われる。同年リヨン本の印刷から採録した。'),
 (494,(293,294),None,'原刊293頁末–294頁のコルネイユ『シンナ』評は主底本で覆われる。同年リヨン本の印刷から採録した。'),
 (496,(296,297),['le plaisir nous lasse','le'],'原刊296–297頁の加筆・抹消のある結語は、同年リヨン本の印刷を採る。'),
 (499,(297,),['en ces occasions ce qu’il faut faire'],'原刊297頁の手書き訂正箇所は、同年リヨン本の印刷を採る。'),
]
for n,pages,txt,why in groups:
 u=s[id(n)];locs=[lyon(q) for q in pages];u['source_locations'].extend(locs)
 if txt==None:
  txt=[u['source_text'].split('[')[1].split(']')[0]]
 if txt:
  u['source_variants']=[dict(kind='comparison',text=t,source_locations=locs,description_ja=why) for t in txt]
for x in d['scope']['included']:
 if x['source_id']=='lyon-1657':
  x['description_ja']=x['description_ja'].rstrip('。')+'。原刊276・279・281–283・287・290–291・293–294・296–297頁も、主底本で被覆や上書きのある箇所を同年リヨン本で照合し、採録の箇所を本文と注記に示した。'
class D(yaml.SafeDumper):
 def ignore_aliases(self,x):return True
D.add_representer(str,lambda d,s:d.represent_scalar('tag:yaml.org,2002:str',s,style=('|' if '\n' in s else '"')))
b=yaml.dump(d,Dumper=D,sort_keys=False,allow_unicode=True,width=100000)
assert yaml.safe_load(b)==d
q=p.with_suffix('.yaml.pending');assert p.read_bytes()==old
with q.open('x',encoding='utf-8',newline='\n') as f:f.write(b)
q.replace(p)
print(len(d['segments']),sum(len(v['translation_ja']) for v in d['segments']),len(d['notes']),hashlib.sha256(p.read_bytes()).hexdigest())
