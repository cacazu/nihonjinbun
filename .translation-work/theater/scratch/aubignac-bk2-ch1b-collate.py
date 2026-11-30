from pathlib import Path
import hashlib, yaml
p=Path('../drafts/theatre/aubignac-pratique-du-theatre-1657-fr-ja.yaml')
old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='6e800ff0872227fbda1501204eaa0e4c12ccd3a99aaed6a3bca29cd6b8154c1d'
d=yaml.safe_load(old)
s={v['id']:v for v in d['segments']}
ia='https://archive.org/details/lapratiqueduth01aubi'
p60=dict(source_id='amsterdam-1715',precision='page',printed_page='60',url=f'{ia}/page/n73/mode/1up')
u=s['aubignac-0147']
assert '[consumé]' in u['source_text']
u['source_locations'].append(p60)
u['source_variants']=[dict(kind='comparison',text='consumé',source_locations=[p60],description_ja='初版の底本原刊84頁の黒い抹消箇所は1715年再刊第1冊60頁に consumé とあるため補った。83頁の du Sujet は抹消線と重なるが印刷字が読めるので初版のまま。')]
s['aubignac-0148']['source_languages'].append('grc')
for uid, phrases in {
 'aubignac-0147':['Qu’il faut suivre l’opinion commune, ou feindre des choses qui luy soient conformes','Cesar Poltron','Messalline chaste','les Phéniciennes','l’Oedipe','son Oedipe','sa Thebaïde','L’Electre','Cœphores','fabuleux'],
 'aubignac-0154':['Timoleon'],
 'aubignac-0156':['l’Esther'],
}.items():
 v=s[uid]
 v['annotations']=[]
 for phrase in phrases:
  i=v['source_text'].index(phrase)
  v['annotations'].append(dict(side='source',kind='emphasis',span=dict(start=i,end=i+len(phrase),exact=phrase)))
d['scope']['included'][1]['description_ja']=d['scope']['included'][1]['description_ja'].replace('同56–57頁。','同56–57頁、原刊84頁＝同60頁。')
class D(yaml.SafeDumper):
 def ignore_aliases(self,x):return True
D.add_representer(str,lambda d,s:d.represent_scalar('tag:yaml.org,2002:str',s,style=('|' if '\n' in s else '"')))
b=yaml.dump(d,Dumper=D,sort_keys=False,allow_unicode=True,width=100000)
assert yaml.safe_load(b)==d
q=p.with_suffix('.yaml.pending');assert p.read_bytes()==old
with q.open('x',encoding='utf-8',newline='\n') as f:f.write(b)
q.replace(p)
print(len(d['segments']),sum(len(v['translation_ja']) for v in d['segments']),len(d['notes']),hashlib.sha256(p.read_bytes()).hexdigest())
