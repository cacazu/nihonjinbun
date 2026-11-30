from pathlib import Path
import hashlib,yaml,re
p=Path('../drafts/theatre/aubignac-pratique-du-theatre-1657-fr-ja.yaml')
old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='7abd9b84a9e21d09b8272af5ed532bca12b5fd827cd10846401a500c3f842fc9'
d=yaml.safe_load(old)
s={int(u['id'].split('-')[-1]):u for u in d['segments']}
def span(t,exact):
 i=t.index(exact)
 return dict(start=i,end=i+len(exact),exact=exact)
for k in (295,296,298):s[k]['source_languages']=['grc','la']
s[324]['source_languages']=['grc']
s[317]['translation_ja']=s[317]['translation_ja'].replace('幕間の道化役者（エンボラリウス）すなわち道化、','幕間の道化役者（エンボラリウス）、').replace('偉い人物を道化を演じさせるために','偉い人物に道化を演じさせるために')
s[330]['translation_ja']=s[330]['translation_ja'].replace('『イチジクについての注解』75頁の、リュキア人でなくヘーラクレイア人。99頁。','ヘーラクレイア人、75頁。リュキア人ではない。『イチジクについての注解』99頁。')
for n,k,fr,ja in [
 (62,290,'Or comme il y a trois sortes de Vies','生活には'),
 (63,290,'le Theatre aussi a receu trois genres de Poëmes Dramatiques','戯曲が三種生まれた'),
 (64,293,'de grandes avantures','大きな事件'),
 (65,293,'l’Estat d’une fortune heroïque','英雄的な運命のありよう'),
 (66,293,'Une Imitation des discours & de la vie des Heros','英雄たちの言葉と生き方の模倣'),
 (67,293,'il y en a un grand nombre dont l’issuë est heureuse','幸福に終わるものは多い'),
 (68,293,'Que la Catastrophe de cette Tragédie estoit entierement Comique','この悲劇の結末はまったく喜劇的だ'),
 (69,293,'à Victorius la méme chose de l’Electre','ヴィクトリウスも『エーレクトラー』について'),
 (70,293,'autant à Stiblin de l’Alceste','シュティーブリンも『アルケースティス』について'),
 (71,301,'Scaliger a raison de reprendre Plaute','スカリゲルが非難したのはもっともである'),
 (72,301,'ce dessein est trop genereux pour le Theatre Comique','この決意は喜劇の舞台には気宇が高すぎる'),
 (73,301,'la fin des Comédies n’est pas toûjours heureuse','喜劇の終わりはいつも幸福とは限らない'),
 (74,306,'Tragédie Satyrique','サテュロス悲劇'),
 (75,308,'disputoient l’honneur & le prix de leur Art','自分たちの技の栄誉と賞を競った'),
 (76,315,'Que la Tragédie & la Comédie estoient deux Poëmes tellement distinguez','悲劇と喜劇はあまりに異なる二種の劇であった'),
 (77,317,'Que Plaute le donne à son Amphitryon','プラウトゥスは『アンピトルオー』にこの名を与える'),
 (78,317,'Que les Tavernieres [estoient] celles','［酒場喜劇だった］'),
 (79,317,'Tragi-Comédie, ou Hilaro-Comédie','悲喜劇または「ヒラロ喜劇」'),
 (80,317,'Que c’est par raillerie','ための冗談だ'),
 (81,322,'parmy les Grecs','ギリシア人'),
 (82,322,'Un Ecrit Bouffon. Hesychius appelle l’Autheur Bouffon & Rieur','「道化の書」と呼ぶ。ヘーシュキオスは作者を道化、笑う者と呼ぶ'),
 (83,322,'pour un Scurre ou faiseur de plaisanteries','おどけ者、つまり人を笑わせる者'),
 (84,322,'que Vossius dit estre la méme que l’Hilaro-Tragédie','ウォッシウスがヒラロ悲劇と同じものだという'),
 (85,322,'deux Poësies de cette sorte, chantées & dansées sur les Theatres','舞台で歌い踊るもの'),
 (86,328,'toutes les Poësies des Anciens se chantoient & dansoient avec des gesticulations ingenieuses','巧みな身振りを添えて歌われ、踊られた'),
 (87,328,'au rapport d’un certain Jason cité par Athenée','アテナイオスが引く、あるイアーソーンの報告'),
 (88,328,'les chants du Chœur','合唱の歌'),
 (89,328,'Pilades estant fort estimé pour dancer les Tragédies, & Batyllus les Comédies','ピュラデースは悲劇を踊ることで、バテュッロスは喜劇を踊ることで高く評価された'),
 (90,328,'Plutarque en fait deux grands Discours dans ses Propos de Table','プルータルコスは『食卓歓談』で二つの長い議論を展開している'),
]:
 r=next(x for x in d['references'] if x['id']==f'aubignac-ref-{n:02}')
 assert r['from']['segment_id']==s[k]['id'],(n,r['from'],k)
 r['from']['source_span']=span(s[k]['source_text'],fr)
 r['from']['translation_span']=span(s[k]['translation_ja'],ja)
for k,phrases in {
 293:['l’Estat d’une fortune heroïque','Une Imitation des discours & de la vie des Heros','Une chose magnifique, serieuse, grave & convenable aux agitations & aux grands revers de la fortune des Princes','Que la Catastrophe de cette Tragédie estoit entierement Comique','l’Electre','l’Alceste'],
 305:['Satyrique','Pastorale','Idille','Eglogue'],306:['Tragédie Satyrique'],308:['Chytres','le Poliphéme','l’Alceste'],
 312:['Tragédie aux Piéces','Tragi-Comedies','Bradamante'],313:['Tragi-Comédie'],314:['Que le mot de Tragi-Comédie estoit usité chez les Latins'],
 317:['Les Fables Atellannes','Aprés cela je vous veux expliquer l’Argument de cette Tragédie. Quoy vous rechignez ? parce que j’ay nommé cette Piéce, Tragédie ? mais je suis Dieu, & je la changeray bien-tost si vous voulez, & de Tragédie qu’elle est, je feray qu’elle sera une Comédie, sans y changer un seul vers.','Je feray par un mélange qu’elle sera Tragi-Comédie, car je n’estime pas raisonnable qu’une Piéce soit toute Comédie, quand les Roys & les Dieux y viennent agir ? comment donc ; puis qu’un Esclave en est l’un des principaux Personnages, j’en feray, comme je vous ay dé-jà dit, une Tragi-Comédie.','joüera luy méme en cette Comédie','Ecoutez maintenant l’argument de cette Comédie','Que les Tavernieres [estoient] celles qui recevoient des Personnages de qualité avec des gens de basse condition','Un Poëme Dramatique dont tout le Sujet est heroïque, & la fin heureuse, la plus noble & la plus agreable espece de Tragédie, fort commune parmy les Anciens'],
 322:['Un Ecrit Bouffon','Bouffon & Rieur','Autheur de Poësie ridicule','Hilaroedie','Pharmaceutre'],
 328:['les Sept devant Thebes','Qu’il ne se faut jamais méler que de ce qu’on [sçait bien, si] l’on y veut reüssir','Propos de Table','Qu’une Dance parlante','une Poësie muette'],
}.items():
 for exact in phrases:
  s[k].setdefault('annotations',[]).append(dict(side='source',kind='emphasis',span=span(s[k]['source_text'],exact)))
def add(k,pg,txt,desc):
 u=s[k]
 loc=dict(source_id='amsterdam-1715',precision='page',printed_page=str(pg),url=f'https://archive.org/details/lapratiqueduth01aubi/page/n{pg+13}/mode/1up')
 if loc not in u['source_locations']:u['source_locations'].append(loc)
 u.setdefault('source_variants',[]).append(dict(kind='comparison',text=txt,source_locations=[loc],description_ja=desc))
add(317,135,'les Artistes','原刊192頁の「Embolaires」と「ou Bouffons」の間への後筆には「les Artisans」に見える語がある。1715年版135頁には印刷で「les Artistes」があるが、原刊底本の判読できる印刷にはないため本文に採らなかった。')
add(317,137,'étoient','原刊195頁は当該語に抹消と後筆「sont」が重なる。1715年版137頁の対応語「étoient」により旧綴りに合わせて［estoient］と比較補足した。')
for q,desc in zip(re.findall(r'\[([^\]]+)\]',s[328]['source_text']),[
 '原刊199頁で後筆が固有名の末尾を覆う。1715年版141頁の「Hegesias le」を角括弧で照合した。',
 '原刊200頁のセネカの言葉は印刷部の一部を後筆が覆う。1715年版141頁の読みを角括弧で補った。',
 '原刊200頁の、本文が覆われ後筆が載った箇所に対応する1715年版141頁のピュラデースの逸話を、角括弧で区別した。',
]): add(328,141,q,desc)
add(332,141,s[332]['source_text'].split('[')[1][:-1],'原刊200頁には後筆が複数の欄外出典の行を覆う。1715年版141頁の欄外注に対応する箇所を角括弧で比較補足した。')
for sc in d['scope']['included']:
 if sc.get('source_id')=='amsterdam-1715':
  sc['description_ja']=sc['description_ja'].rstrip('。')+'。原刊195頁と199–200頁の後筆に覆われた語句・舞踊の逸話・欄外注は1715年版137・141頁で照合した。'
d['scope']['excluded'].append(dict(source_id='print',description_ja='第2巻末と第3巻扉の間のPDF205葉（原刊202頁相当）は無文字の白紙。'))
assert all(u['id']==f'aubignac-{i:04}' for i,u in enumerate(d['segments'],1))
class D(yaml.SafeDumper):
 def ignore_aliases(self,x):return True
D.add_representer(str,lambda d,s:d.represent_scalar('tag:yaml.org,2002:str',s,style=('|' if '\n' in s else '"')))
b=yaml.dump(d,Dumper=D,sort_keys=False,allow_unicode=True,width=100000)
assert yaml.safe_load(b)==d
q=p.with_suffix('.yaml.pending');assert p.read_bytes()==old
with q.open('x',encoding='utf-8',newline='\n') as f:f.write(b)
q.replace(p)
print(len(d['segments']),sum(len(v['translation_ja']) for v in d['segments']),len(d['notes']),hashlib.sha256(p.read_bytes()).hexdigest())
