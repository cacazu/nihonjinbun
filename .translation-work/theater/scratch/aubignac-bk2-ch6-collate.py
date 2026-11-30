from pathlib import Path
import hashlib,yaml
p=Path('../drafts/theatre/aubignac-pratique-du-theatre-1657-fr-ja.yaml')
old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='49f826b05dd901baf58bee8d2397204d055247fb3fcb1a8e4bd9877bbbdfb3b8'
d=yaml.safe_load(old)
s={v['id']:v for v in d['segments']}
def span(t,exact):
 i=t.index(exact)
 return dict(start=i,end=i+len(exact),exact=exact)
for key in ('aubignac-0227','aubignac-0229','aubignac-0230','aubignac-0231'):
 loc=s[key]['source_locations'][0]
 for a,b in [('printed_page','pdf_page'),('printed_page_end','pdf_page_end')]:
  if a in loc and int(loc[a])>=141:
   assert int(loc[a]) in (141,142)
   loc[b]=int(loc[a])+5
s['aubignac-0222']['source_languages']=['la','fr']
for key,phrases in {
 'aubignac-0205':['les Sept devant Thebes'],
 'aubignac-0210':['Proscenium','Avant-Scéne'],
 'aubignac-0213':['les Suppliantes','l’Ion','l’Aiax','le Rudens','Cable','la Thisbé'],
 'aubignac-0215':['Les Grenoüilles','Terence justifié'],
 'aubignac-0217':['Terence justifié'],
 'aubignac-0219':['la Place Royalle','le Louvre'],
 'aubignac-0220':['La Scéne est à Aulide, à Eleusis, au Cherronese, en Argos','Que le Poëte demande aux Romains un petit espace au milieu de leurs grands & superbes bastimens, pour y transporter la ville d’Athenes sans Architectes.','J’abrége icy la ville d’Athenes sur cette Avant-Scéne durant cette Comédie, & dans cette maison demeure Phronesion.'],
 'aubignac-0226':['le Rudens'],
 'aubignac-0227':['les Suppliantes','l’Andromache','les Captifs','les Heros'],
}.items():
 u=s[key]
 for exact in phrases:
  u.setdefault('annotations',[]).append(dict(side='source',kind='emphasis',span=span(u['source_text'],exact)))
u=s['aubignac-0227']
loc99=dict(source_id='amsterdam-1715',precision='page',printed_page='99',url='https://archive.org/details/lapratiqueduth01aubi/page/n112/mode/1up')
term='hors les Heros de M. Corneille'
assert '['+term+']' in u['source_text']
u['source_locations'].append(loc99)
u['source_variants']=[dict(kind='comparison',text=term,source_locations=[loc99],description_ja='底本初版原刊140頁（PDF143葉）の空白に対し、1715年再刊第1冊99頁の紙面で確認して角括弧で補った。PDF145葉に付いたコルネイユ『オラース』についての長い後筆は、初版印刷本文に混入しない。')]
for no,key,fr,ja in [
 (40,'aubignac-0206','le lieu où paroist Floridor represente celuy où lors estoit Horace','フロリドールが姿を現す場所も、かつてオラースがいた場所を表さなくてはならない'),
 (41,'aubignac-0210','Proscenium ou Avant-Scéne','プロスケニウム、つまり「前舞台」'),
 (42,'aubignac-0215','Demea voyant Micion son frere au bout du Theatre','舞台の端に兄弟のミキオンを見つけるデメア'),
 (43,'aubignac-0220','pour y transporter la ville d’Athenes sans Architectes','建築家の手も借りず、そこにアテナイの町を移すのだ'),
 (44,'aubignac-0220','Samuel Petit','サミュエル・プティ'),
 (45,'aubignac-0220','& dans cette maison demeure Phronesion','この家にはフロネシオンが住んでいる'),
 (46,'aubignac-0224','ou par le recit, qui lors les rectifie, ou par une supposition facile','穏当な形に言い直した語りで、あるいは無理なく推し量れる形で'),
 (47,'aubignac-0227','comme Donat remarque que les maisons de Campagne sont toûjours supposées dans les Comédies estre aux Faux-bourgs','ドナトゥスが、喜劇の田舎家はいつも町はずれにあるとされる、と指摘するのがそれだ'),
]:
 r=next(x for x in d['references'] if x['id']==f'aubignac-ref-{no:02}')
 assert r['from']['segment_id']==key,(no,key,r)
 r['from']['source_span']=span(s[key]['source_text'],fr)
 r['from']['translation_span']=span(s[key]['translation_ja'],ja)
q=d['scope']['included'][1]
assert '同83–84頁。' in q['description_ja']
q['description_ja']=q['description_ja'].replace('同83–84頁。','同83–84頁、原刊140頁＝同99頁。')
d['scope']['excluded'].append(dict(source_id='print',description_ja='底本PDF144葉は原刊141頁下部の、PDF145葉は原刊140頁下部の複製。PDF143葉（140頁）と146葉（141頁）を読み、本稿では複製上の後筆・重複本文を別に収録しない。'))
class D(yaml.SafeDumper):
 def ignore_aliases(self,x):return True
D.add_representer(str,lambda d,s:d.represent_scalar('tag:yaml.org,2002:str',s,style=('|' if '\n' in s else '"')))
b=yaml.dump(d,Dumper=D,sort_keys=False,allow_unicode=True,width=100000)
assert yaml.safe_load(b)==d
q=p.with_suffix('.yaml.pending');assert p.read_bytes()==old
with q.open('x',encoding='utf-8',newline='\n') as f:f.write(b)
q.replace(p)
print(len(d['segments']),sum(len(v['translation_ja']) for v in d['segments']),len(d['notes']),hashlib.sha256(p.read_bytes()).hexdigest())
