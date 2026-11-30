from pathlib import Path
import hashlib, re, yaml
p=Path('../drafts/theatre/aubignac-pratique-du-theatre-1657-fr-ja.yaml')
old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='8f61b1cdbd80a46dde75521fe0a5a726a801779371a899aa9249cdb601ae606b'
d=yaml.safe_load(old)
s={u['id']:u for u in d['segments']}
ia='https://archive.org/details/lapratiqueduth01aubi'
d['sources'].append(dict(id='amsterdam-1715',role='comparison',title='La Pratique du Theatre',languages=['fr'],url=ia,edition='Amsterdam : Jean-Frédéric Bernard, 1715, tome premier. Exemplaire de la University of Toronto.',contributor_ids=['author'],work_rights=dict(status='public_domain',jurisdiction='US',evidence_url=ia),description_ja='初版スキャンで文字が失われた箇所のみ、該当する再刊の紙面から補うための照合版。'))
d['scope']['included'].append(dict(source_id='amsterdam-1715',description_ja='初版スキャン原刊75–76頁の抹消・空白に限り、1715年再刊第1冊53–54頁の読みを括弧入りで補った。'))
u=s['aubignac-0139']
clips=re.findall(r'\[([^\]]+)\]',u['source_text'])
assert len(clips)==2
locs=[dict(source_id='amsterdam-1715',precision='page',printed_page=str(n),url=f'{ia}/page/n{n+13}/mode/1up') for n in (53,54)]
u['source_locations'].extend(locs)
u['source_variants']=[dict(kind='comparison',text=clips[0],source_locations=[locs[0]],description_ja='底本原刊75頁のコルネイユ直前の黒塗りは、1715年版第1冊53頁に Monsieur と残るため補った。'),dict(kind='comparison',text=clips[1],source_locations=[locs[1]],description_ja='底本原刊76頁の冒頭の空白を1715年版第1冊54頁から補った。コルネイユ全集Marty-Laveaux校訂1862年版第5巻『アンドロメダ』「検討」注16も初版75–76頁から同じ内容を引用する。')]
u['translation_ja']=u['translation_ja'].replace('コルネイユ氏','コルネイユ［氏］')
s['aubignac-0120']['source_text']=s['aubignac-0120']['source_text'].replace('découvriiray','découvriray')
for key, spans in {
 'aubignac-0118':['Icy paroist un Temple ouvert ; Icy se découvre un Palais orné de diverses colonnes & superbement basty. Icy les Acteurs se doivent asseoir en tel ordre. Icy cét Amant passionné baise la main à sa Maistresse. Icy le Roy parle à l’oreille de son Confident. Icy le Prince sort en colere'],
 'aubignac-0122':['Curculio'],
 'aubignac-0124':['Trinummus','Je croy que cét homme est de la race des Champignons, car il est tout couvert de sa teste.','Rudens'],
 'aubignac-0125':['Bacchides'],
 'aubignac-0126':['Casine'],
 'aubignac-0135':['l’Ion','Mostellaria'],
 'aubignac-0136':['l’Electre'],
 'aubignac-0137':['Qu’il croit que l’Aurore s’est enyvrée, & qu’elle ne se peut réveiller'],
 'aubignac-0138':['Rudens','Curculio','Grenoüilles','l’Aiax'],
 'aubignac-0139':['Andromede'],
}.items():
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
print('Book 1',len(d['segments']),sum(len(u['translation_ja']) for u in d['segments']),len(d['notes']),hashlib.sha256(p.read_bytes()).hexdigest())
