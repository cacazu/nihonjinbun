from pathlib import Path
import hashlib,yaml
p=Path('../drafts/theatre/aubignac-pratique-du-theatre-1657-fr-ja.yaml')
old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='55d7a144b4ab5f7046fa7f0c138db51618a145d80a859f6c45f770a4fa398e0a'
d=yaml.safe_load(old)
s={v['id']:v for v in d['segments']}
def span(t,exact):
 i=t.index(exact)
 return dict(start=i,end=i+len(exact),exact=exact)
u=s['aubignac-0233']
u['source_text']=u['source_text'].replace('faire connoître','faire connoitre')
u['translation_ja']=u['translation_ja'].replace('十分に［分かるようにする］理由は大いにある','十分に［分かってもらうために］努める理由は大いにある')
u['translation_ja']=u['translation_ja'].replace('わたしが労をとって十分に','わたしが十分に')
s['aubignac-0244']['source_languages']=['grc','la']
for key,phrases in {
 'aubignac-0236':['Pastor Fido'],
 'aubignac-0239':['les Mimes','Pantomimes'],
 'aubignac-0240':['l’Agamemnon'],
 'aubignac-0241':['la Maniere de reciter'],
}.items():
 u=s[key]
 for exact in phrases:
  u.setdefault('annotations',[]).append(dict(side='source',kind='emphasis',span=span(u['source_text'],exact)))
ia='https://archive.org/details/lapratiqueduth01aubi'
for key,paper,parts,detail in [
 ('aubignac-0233',101,['faire connoitre'],'初版底本143頁（PDF148葉）の本文末を覆う抹消筆に対し、1715年再刊第1冊101頁の紙面を確認し角括弧で補った。右欄の手書き expliquer を初版印刷本文に混入しない。'),
 ('aubignac-0236',102,['consumer','été divertis'],'初版底本144頁（PDF149葉）の空白 consumer と抹消部分 été divertis を1715年再刊第1冊で確認。前者は再刊101頁、後者は同102頁の紙面。両方とも再刊の綴りで補った。'),
]:
 u=s[key]
 for term in parts:assert '['+term+']' in u['source_text']
 loc=dict(source_id='amsterdam-1715',precision='page',printed_page=str(paper),url=f'{ia}/page/n{paper+13}/mode/1up')
 if paper==102:
  locs=[dict(source_id='amsterdam-1715',precision='page',printed_page='101',url=f'{ia}/page/n114/mode/1up'),loc]
 else:locs=[loc]
 u['source_locations'].extend(locs)
 u['source_variants']=[dict(kind='comparison',text=' ; '.join(parts),source_locations=locs,description_ja=detail)]
for no,key,fr,ja in [
 (48,'aubignac-0236','les Comedies ne peuvent durer plus de trois heures','芝居は三時間を越えれば'),
 (49,'aubignac-0243','la Tragedie doit estre renfermée dans le tour d’un Soleil','悲劇は太陽が一巡するうちに収めなければならない'),
]:
 r=next(x for x in d['references'] if x['id']==f'aubignac-ref-{no:02}')
 assert r['from']['segment_id']==key
 r['from']['source_span']=span(s[key]['source_text'],fr)
 r['from']['translation_span']=span(s[key]['translation_ja'],ja)
q=d['scope']['included'][1]
assert '同99頁。' in q['description_ja']
q['description_ja']=q['description_ja'].replace('同99頁。','同99頁、原刊143–144頁＝同101–102頁。')
class D(yaml.SafeDumper):
 def ignore_aliases(self,x):return True
D.add_representer(str,lambda d,s:d.represent_scalar('tag:yaml.org,2002:str',s,style=('|' if '\n' in s else '"')))
b=yaml.dump(d,Dumper=D,sort_keys=False,allow_unicode=True,width=100000)
assert yaml.safe_load(b)==d
q=p.with_suffix('.yaml.pending');assert p.read_bytes()==old
with q.open('x',encoding='utf-8',newline='\n') as f:f.write(b)
q.replace(p)
print(len(d['segments']),sum(len(v['translation_ja']) for v in d['segments']),len(d['notes']),hashlib.sha256(p.read_bytes()).hexdigest())
