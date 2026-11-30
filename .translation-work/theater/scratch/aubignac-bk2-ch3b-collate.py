from pathlib import Path
import hashlib, yaml
p=Path('../drafts/theatre/aubignac-pratique-du-theatre-1657-fr-ja.yaml')
old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='c97b88b5a5cb274d8a8642c703f72eb38dc90fe538bd87564c6900a668aadacf'
d=yaml.safe_load(old)
s={v['id']:v for v in d['segments']}
ia='https://archive.org/details/lapratiqueduth01aubi'
def compare(u, paper, terms, detail):
 loc=dict(source_id='amsterdam-1715',precision='page',printed_page=str(paper),url=f'{ia}/page/n{paper+13}/mode/1up')
 u['source_locations'].append(loc)
 u['source_variants']=[dict(kind='comparison',text=terms,source_locations=[loc],description_ja=detail)]
u=s['aubignac-0184']
a=u['source_text'].split('[',1)[1].split(']',1)[0]
b=u['source_text'].rsplit('[',1)[1].split(']',1)[0]
compare(u,77,a+'\n\n'+b,'底本の初版印刷109頁（PDF112葉）に2箇所の空白があり、1715年再刊第1冊77頁の対応する本文を角括弧で補った。補記の原文は再刊の綴りによる。')
u=s['aubignac-0185']
compare(u,78,'M. du Ryer','底本の初版印刷110頁（PDF113葉）では作者名の印刷位置に手書きの Du ryer, があり、1715年再刊第1冊78頁の印刷 M. du Ryer を角括弧で補った。')
for key, phrases in {'aubignac-0184':['des Horaces','la Cleopatre','la Mort de Pompée'],'aubignac-0185':['l’Alcionée']}.items():
 u=s[key]
 for exact in phrases:
  i=u['source_text'].index(exact)
  u.setdefault('annotations',[]).append(dict(side='source',kind='emphasis', span=dict(start=i,end=i+len(exact),exact=exact)))
q=d['scope']['included'][1]
assert '同60頁。' in q['description_ja']
q['description_ja']=q['description_ja'].replace('同60頁。','同60頁、原刊109–110頁＝同77–78頁。')
class D(yaml.SafeDumper):
 def ignore_aliases(self,x):return True
D.add_representer(str,lambda d,s:d.represent_scalar('tag:yaml.org,2002:str',s,style=('|' if '\n' in s else '"')))
b=yaml.dump(d,Dumper=D,sort_keys=False,allow_unicode=True,width=100000)
assert yaml.safe_load(b)==d
q=p.with_suffix('.yaml.pending');assert p.read_bytes()==old
with q.open('x',encoding='utf-8',newline='\n') as f:f.write(b)
q.replace(p)
print(len(d['segments']),sum(len(v['translation_ja']) for v in d['segments']),len(d['notes']),hashlib.sha256(p.read_bytes()).hexdigest())
