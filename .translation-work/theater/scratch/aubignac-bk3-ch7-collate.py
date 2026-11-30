from pathlib import Path
import hashlib,yaml
p=Path('../drafts/theatre/aubignac-pratique-du-theatre-1657-fr-ja.yaml')
old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='13a985adb5e8106f867bbfee0341f83b46262be790c5c993c2349a389bb7a65f'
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
emph(514,'Des Scénes.')
emph(516,'le mot de Scéne','Scenopegia','Scenites')
emph(519,'Estre sur la Scéne','Estre visibles & en estat d’agir sur le Theatre','Que la bouffonne Lucie à l’âge de cent ans, recitoit encore sur la Scéne.')
emph(521,'la Décoration du Theatre','Proscenion','Avant-Scéne')
emph(526,'Proscenion','Avant-Scéne','celuy d’Acte')
emph(528,'Presence','Recherche','Bruit','Temps')
emph(529,'Presence')
emph(530,'Recherche','Fuitte')
emph(531,'Bruit')
emph(532,'Temps','l’Eunuque','Qu’il est en peine de trouver Cherea qui devoit prendre soin ce jour-là d’une débauche, que l’heure de l’assignation est passée, qu’il va le chercher dans son logis, & le rencontre aussi-tost')
emph(534,'Scéne de Necessité','Scéne d’éclaircissement')
emph(535,'l’Andria','l’Hecyre','Protatiques')
emph(536,'l’Admiration','l’Exclamation')
emph(537,'Necessité','d’Eclaircissement')
rows=[
(169,516,'certains Peuples d’Arabie celuy de Scenites','アラビアのある民族もスケーニタイの名を得た'),
(170,516,'comme Virgile le prend dans l’Æneide','ウェルギリウスが『アエネーイス』で用いるように'),
(171,519,'& ainsi l’entend Pline','プリニウスも'),
(172,521,'nommer Scéne les ornemens d’une Pompe funebre','葬儀の行列の飾りも「セーヌ」と呼んだ'),
(173,524,'le Jurisconsulte Labeo définit la Scéne, au rapport d’Ulpien','ウルピアヌスによれば、法学者ラベオはこの意味で「セーヌ」を定義する'),
(174,526,'une addition des Interprétes & des Glossateurs','注釈家や註解家の付け加え'),
]
for n,k,fr,ja in rows:
 r=next(x for x in d['references'] if x['id']==f'aubignac-ref-{n:02}')
 assert r['from']['segment_id']==id(k)
 r['from']['source_span']=span(s[id(k)]['source_text'],fr)
 r['from']['translation_span']=span(s[id(k)]['translation_ja'],ja)
def lyon(page):
 return dict(source_id='lyon-1657',precision='page',printed_page=str(page),url=f'https://books.google.com/books?id=ME0ek0FB0DYC&pg=PA{page}')
for n,num,page,txt in [(520,171,313,'ibi Scudery ita en son Apologie.'),(525,173,314,s[id(525)]['source_text'].strip('[]')),(534,None,321,'leur donnant en')]:
 u=s[id(n)];loc=lyon(page);u['source_locations'].append(loc)
 u['source_variants']=[dict(kind='comparison',text=txt,source_locations=[loc],description_ja='主底本の墨消しまたは手書きで隠れる印刷本文を、同年リヨン本で確認した。')]
 if num:
  note=next(x for x in d['notes'] if x['id']==f'aubignac-note-{num:02}')
  note['source_locations'].append(loc)
 if n==525:
  u['source_locations']=[loc]
  note['source_locations']=[loc]
s[id(520)]['source_languages']=['fr','la']
for x in d['scope']['included']:
 if x['source_id']=='lyon-1657':
  x['description_ja']=x['description_ja'].rstrip('。')+'。原刊313・314頁の原注、および原刊321頁の筆訂正下の文言も同年本の印刷から採録した。'
class D(yaml.SafeDumper):
 def ignore_aliases(self,x):return True
D.add_representer(str,lambda d,s:d.represent_scalar('tag:yaml.org,2002:str',s,style=('|' if '\n' in s else '"')))
b=yaml.dump(d,Dumper=D,sort_keys=False,allow_unicode=True,width=100000)
assert yaml.safe_load(b)==d
q=p.with_suffix('.yaml.pending');assert p.read_bytes()==old
with q.open('x',encoding='utf-8',newline='\n') as f:f.write(b)
q.replace(p)
print(len(d['segments']),sum(len(v['translation_ja']) for v in d['segments']),len(d['notes']),hashlib.sha256(p.read_bytes()).hexdigest())
