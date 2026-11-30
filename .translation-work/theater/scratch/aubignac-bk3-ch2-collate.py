from pathlib import Path
import hashlib,yaml
p=Path('../drafts/theatre/aubignac-pratique-du-theatre-1657-fr-ja.yaml')
old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='ebf9a91ab28f656d154e3319c9cb792d64dea734e48495a7e556edfbb080d095'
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
upd(369,'source_text','Scenican','Scenicam')
upd(370,'source_text','κὴ','καὶ')
for n in (370,373,374,388,392,396,397,398,400):
 s[id(n)]['source_languages']=['la','grc']
s[id(405)]['source_languages']=['fr']
s[id(407)]['source_languages']=['la']
emph(358,'Des Episodes, selon la doctrine d’Aristote.')
emph(363,'La Chanson du Bouc','Chanson de Village')
emph(368,'Que des petites fables & d’un discours fait avec bouffonnerie, la Tragédie s’éleva à la perfection qu’elle acquit au temps de Sophocle.')
emph(372,'Qu’autre fois le Chœur joüoit seul toute la Tragedie.','Que ceux qui faisoient le Chœur estoient aussi les Histrions & les Acteurs de la Tragedie','Qu’anciennement la Tragedie, tant la serieuse que la Satyrique, n’estoit composée que du Chœur, & n’avoit aucuns Histrions ou Acteurs')
emph(378,'Qu’il promenoit ses Tragédies dans un chariot découvert, (ou pour mieux dire, dans une charette) d’où les Acteurs recitoient plusieurs brocards & parolles piquantes contre les passans','fleurit','devant')
emph(387,'estant moins illustre & moins considerable, on n’a pas eû tant de soin d’en faire les observations, & que les Magistrats n’en donnerent les Chœurs que bien tard, les ayant laissez à la discretion des particuliers qui faisoient joüer des Comedies.')
emph(395,'Une Piéce hors d’œuvre, ou un Discours survenant & inseré à la traverse dans un autre.','Que dans la Tragédie ce mot d’Episode signifie une chose survenuë, & sur-adjoûtée à une autre.','Que l’Episode veut dire une chose qui est hors la cause & le sujet d’une autre, à laquelle elle est jointe.','Que dans ces Episodes il n’y avoit rien qui pût s’approprier, ni aux actions, ni aux biens-faits, ny aux mysteres de leur Dieu','En tout cela rien de Bacchus.','De Thespis','Détourner la Tragedie, & la faire passer de l’honneur de Bacchus aux fables & aux affections passionnées.','Choses étrangeres au Sujet d’une Tragédie','Piéces hors d’œuvre & étrangeres','Qu’au commencement le Chœur fut sans Acteurs, & qu’apres les Acteurs furent sans Chœur','Que la Tragédie a quatre parties de Quantité, le Prologue, l’Episode, le Chœur, & l’Exode.')
emph(403,'est tout ce qui est entre deux chants du Chœur','un Acte','la Tragedie','Qu’Alexandre au dernier festin qu’il fit avant sa mort, recita un Episode de l’Androméde d’Euripide','une Piéce hors d’œuvre, & adjoûtée pour rire')
emph(404,'Qu’ayant disposé la Fable & resolu ce que l’on veut prendre du Sujet pour le mettre sur le Theatre, il faut y jetter les Episodes')
emph(406,'Que les Episodes doivent estre propres & naturels à la Fable','fables Episodiques')
emph(408,'Que les Episodes ne doivent point estre trop longs')
emph(411,'Episodiques','Composez')
rows=[
 (97,360,'à Icarius','イカリオスに教えた'),(98,360,'Trygodie','トリュゴーディア'),
 (99,363,'les Atheniens ayant transporté cette cérémonie dans leur ville','アテナイの人々がこの儀式を町に移すと'),
 (100,363,'La Chanson du Bouc','雄ヤギの歌'),(101,363,'Chanson de Village','村の歌'),
 (102,363,'& d’Eustatius','エウスタティオス'),(103,368,'les Poëtes prenoient occasion de loüer Bacchus','詩人たちがバックスをたたえるきっかけにしていた'),
 (104,368,'Que des petites fables & d’un discours fait avec bouffonnerie','悲劇は小さな寓話と道化めいた語りから出て'),
 (105,368,'Epigene Sicyonien','シキュオンのエピゲネス'),
 (106,372,'Qu’autre fois le Chœur joüoit seul toute la Tragedie.','昔は合唱隊だけで悲劇のすべてを演じた'),
 (107,372,'n’estoit composée que du Chœur, & n’avoit aucuns Histrions ou Acteurs','合唱隊だけで成り立ち、演技者、つまり俳優は一人もいなかった'),
 (108,372,'Thespis s’advisa d’y inserer un Acteur qui recitoit sans chanter','テスピスが、合唱隊全員が一息ついて休めるように、歌わずに語る俳優を入れることを思いついた'),
 (109,376,'Platon même nous apprend','プラトン自身'),(110,378,'plusieurs brocards & parolles piquantes contre les passans','通行人にさまざまな嘲りや辛辣な言葉を浴びせた'),
 (111,378,'cette Satyrique fut auparavant sans Acteurs','サテュロス劇にも初めは俳優がいなかった'),
 (112,378,'composoient la tetralogie','四部作を構成する'),
 (113,378,'de la lie de vin, selon Horace','ホラティウスによれば酒の澱を'),(114,378,'Virgile fait celuy de Siléne','ウェルギリウスも、シレノスの顔を'),
 (115,378,'des Cothurnes ou chaussures hautes','コトルノスという底の高い靴'),
 (116,378,'Sophocle qui fleurit dix ou douze ans devant la mort d’Æschyle','アイスキュロスの死の十年か十二年前に活躍したソポクレス'),
 (117,387,'Clement Alexandrin','アレクサンドリアのクレメンス'),
 (118,387,'& de Donat qui le dit en paroles expresses','ドナトゥスがはっきり述べている'),
 (119,387,'les Magistrats n’en donnerent les Chœurs que bien tard','役人が喜劇のために合唱隊を出すようになったのはごく遅く'),
 (120,387,'Sicilien contemporain de Thespis','テスピスと同時代に生きたシチリアの'),
 (121,387,'cét Epigene','アテナイオスが対話のような詩句を引用するエピゲネス'),
 (122,387,'Sannyrion, qui le premier y adjoûta les masques & les bouffonneries','最初に仮面と道化芸を加えたサンニュリオン'),
 (123,387,'Dioméde nomme les premiers Comiques','ディオメデスが最初の喜劇詩人と呼ぶ'),
 (124,395,'Julius Pollux, & Victorius','ユリウス・ポルクスとウィクトリウス'),
 (125,395,'Comme encore Suidas','スイダスもはっきり'),
 (126,395,'En tout cela rien de Bacchus.','これにはバックスが何もない'),
 (127,395,'Zenobius & Diogenian ont interpreté ce Proverbe','ゼノビオスとディオゲニアノスも同じようにこの諺を解釈し'),
 (128,395,'Détourner la Tragedie, & la faire passer de l’honneur de Bacchus aux fables & aux affections passionnées.','悲劇の向きを変え、バックスへの賛美から物語と激しい情念に移すこと'),
 (129,395,'elles luy doivent estre propres & naturelles','まさしく悲劇に固有で自然なものでなくてはならず'),
 (130,395,'Qu’au commencement le Chœur fut sans Acteurs, & qu’apres les Acteurs furent sans Chœur','初めは合唱隊だけで俳優がなく、後には俳優だけで合唱隊がなくなった'),
 (131,404,'il faut y jetter les Episodes','そこに挿話を入れなくてはならない'),
 (132,406,'fables Episodiques','挿話的な筋'),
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
