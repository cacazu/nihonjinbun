from pathlib import Path
import hashlib,yaml
p=Path('../drafts/theatre/aubignac-pratique-du-theatre-1657-fr-ja.yaml')
old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='7b77326896b95e4113b77a423cdb2f4980f944074ea414d183fec731b7f8bcf0'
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
emph(335,'Des parties de Quantité du Poëme Dramatique, & specialement du Prologue.')
emph(337,'Le Prologue','le Chœur','l’Episode','l’Exode','est toute la partie de la Tragédie qui est devant l’entrée du Chœur. L’Episode est tout ce qui est entre deux chants du Chœur ; & l’Exode est toute la partie aprés laquelle il n’y a plus de chant du Chœur.')
emph(339,'Que sans les reproches du Vieux Poëte, ce Nouveau n’auroit sceu quel Sujet prendre pour faire ses Prologues.')
emph(341,'Pseudolus','Captifs','Pœnulus','Menechmes','Trinummus','Adelphes')
emph(342,'Que c’est un Discours fait aux Spectateurs, & qui precede la veritable composition de la Comedie.','Que les Prologues de la Comédie & de la Tragédie sont bien differens, parce que dans la premiere le Prologue est étranger au Poëme, & que dans la seconde il y est incorporé & en fait partie.','Cistellaria')
emph(344,'Mercator','Pseudolus','Trinummus','Adelphes','Qu’ils ne s’arresteront point à declarer l’Argument de ces Piéces, parce que les premiers Acteurs le découvriront assez par leurs actions.')
emph(346,'l’Amphitryon','l’Aulularia','Rudens','Trinummus')
emph(347,'Le Prologue','est cette partie de la Tragédie qui précede l’arrivée du Chœur au Theatre.','Rhese','Persiennes','Suppliantes','Que le Chœur fait le Prologue')
emph(348,'Pheniciennes','Medée','l’Agamemnon')
emph(349,'l’Iphigenie en Aulide')
emph(350,'l’Electre','l’Agamemnon','faire le Prologue','Ce Personnage fait le Prologue','Ce Personnage parle le premier.')
emph(352,'Une partie de la Fable aprés un Acte ou entre deux Actes.','Bocane','Vincennes','Mimes','Embolaires','Exodiaires')
emph(354,'Exodos & Exodion')
emph(357,'l’Episode','Cinq Actes','Quatre Intervales des Actes')
s[id(343)]['source_languages']=['la','grc']
for n,k,fr,ja in [
 (91,339,'Que sans les reproches du Vieux Poëte, ce Nouveau n’auroit sceu quel Sujet prendre pour faire ses Prologues.','あの老詩人の非難がなかったら、この新米詩人は序幕に何を取り上げたらよいか、わからなかっただろう'),
 (92,342,'C’est pourquoy Donat dit','それゆえドナトゥスは'),
 (93,344,'Plaute en son Pseudolus & en son Trinummus, & Terence en ses Adelphes','プラウトゥスは『プセウドルス』と『三文銭』で、テレンティウスは『兄弟』で'),
 (94,352,'Une partie de la Fable aprés un Acte ou entre deux Actes.','一幕の後、または二幕の間に置かれる物語の一部分'),
 (95,354,'Vossius veut que l’Exode & la Catastrophe soient la même chose','ウォッシウスは、終幕と結末は同じものだと考える'),
 (96,354,'ceux qu’ils nommoient Exodiaires','エクソディアリウスと呼ばれる者たち'),
]:
 r=next(x for x in d['references'] if x['id']==f'aubignac-ref-{n:02}')
 assert r['from']['segment_id']==id(k)
 r['from']['source_span']=span(s[id(k)]['source_text'],fr)
 r['from']['translation_span']=span(s[id(k)]['translation_ja'],ja)
loc=dict(source_id='amsterdam-1715',precision='page',printed_page='147',url='https://archive.org/details/lapratiqueduth01aubi/page/n160/mode/1up')
u=s[id(344)]
u['source_locations'].append(loc)
u['source_variants']=[dict(kind='comparison',text=u['source_text'].split('[')[1].split(']')[0],source_locations=[loc],description_ja='原刊208頁で「Poëme.」と「& je ne puis approuver」の間のコルネイユ評は白い紙のようなもので覆われ読めない。1715年版147頁の現物で確認し、同版の語を角括弧で比較補足した。')]
for sc in d['scope']['included']:
 if sc.get('source_id')=='amsterdam-1715':
  sc['description_ja']=sc['description_ja'].rstrip('。')+'。原刊208頁の覆われたコルネイユ評も1715年版147頁から比較補足した。'
class D(yaml.SafeDumper):
 def ignore_aliases(self,x):return True
D.add_representer(str,lambda d,s:d.represent_scalar('tag:yaml.org,2002:str',s,style=('|' if '\n' in s else '"')))
b=yaml.dump(d,Dumper=D,sort_keys=False,allow_unicode=True,width=100000)
assert yaml.safe_load(b)==d
q=p.with_suffix('.yaml.pending');assert p.read_bytes()==old
with q.open('x',encoding='utf-8',newline='\n') as f:f.write(b)
q.replace(p)
print(len(d['segments']),sum(len(v['translation_ja']) for v in d['segments']),len(d['notes']),hashlib.sha256(p.read_bytes()).hexdigest())
