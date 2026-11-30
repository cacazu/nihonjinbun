from pathlib import Path
import hashlib, re, yaml
p=Path('../drafts/theatre/aubignac-pratique-du-theatre-1657-fr-ja.yaml')
old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='a40150d353b7b1050cea7c3b23a2aadf24386c3390b768de32e42aeff083be90'
d=yaml.safe_load(old)
u=d['segments'][-1]
assert u['id']=='aubignac-0144'
loc_1657=dict(source_id='print',precision='page',printed_page='79',pdf_page=82)
ia='https://archive.org/details/lapratiqueduth01aubi'
locs=[dict(source_id='amsterdam-1715',precision='page',printed_page=str(n),url=f'{ia}/page/n{n+13}/mode/1up') for n in (56,57)]
u['source_locations'].extend(locs)
clips=re.findall(r'\[([^\]]+)\]',u['source_text'])
assert len(clips)==2
u['source_variants']=[dict(kind='comparison',text=clips[0],source_locations=[locs[0]],description_ja='底本原刊79頁でコルネイユ直前に欠けている敬称。1715年再刊第1冊56頁から補った。'),dict(kind='comparison',text=clips[1],source_locations=[locs[1]],description_ja='底本79頁の抹消・後筆・空白を含むひと続きの箇所を1715年再刊第1冊57頁から補い、印刷本文の代わりに見える後筆は混入させない。再刊側の綴りを保持。')]
u['translation_ja']=u['translation_ja'].replace('誰を愛し、その人が病の原因なのか、脈の変化から', 'どの女性を愛して病を得たのか、脈の変化から')
inc=d['scope']['included'][1]
assert inc['source_id']=='amsterdam-1715'
inc['description_ja']='初版スキャンの抹消・空白に限り、再刊の該当する読みに角括弧を付して補う。原刊75–76頁＝1715年第1冊53–54頁、原刊79頁＝同56–57頁。'
for uid, phrases in {'aubignac-0143':['Fable','l’Histoire','le Roman'],'aubignac-0144':['les Amours de Stratonice & d’Antiochus','La Theodore','Sophonisbe','la Mariane','le Cid','le Prince deguisé','le Cleomedon','Cyminde ou les deux Victimes']}.items():
 v=next(v for v in d['segments'] if v['id']==uid)
 v['annotations']=[]
 for phrase in phrases:
  i=v['source_text'].index(phrase)
  v['annotations'].append(dict(side='source',kind='emphasis',span=dict(start=i,end=i+len(phrase),exact=phrase)))
class D(yaml.SafeDumper):
 def ignore_aliases(self,x):return True
D.add_representer(str,lambda d,s:d.represent_scalar('tag:yaml.org,2002:str',s,style=('|' if '\n' in s else '"')))
b=yaml.dump(d,Dumper=D,sort_keys=False,allow_unicode=True,width=100000)
assert yaml.safe_load(b)==d
q=p.with_suffix('.yaml.pending');assert p.read_bytes()==old
with q.open('x',encoding='utf-8',newline='\n') as f:f.write(b)
q.replace(p)
print(len(d['segments']),sum(len(v['translation_ja']) for v in d['segments']),len(d['notes']),hashlib.sha256(p.read_bytes()).hexdigest())
