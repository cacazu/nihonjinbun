from pathlib import Path
import hashlib,yaml,re
p=Path('../drafts/theatre/aubignac-pratique-du-theatre-1657-fr-ja.yaml')
old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='417f76fbcfef8b3d5751e2995ea34905b2387a69cecf40e4e0c5245871d8f7c4'
d=yaml.safe_load(old)
s={v['id']:v for v in d['segments']}
def span(t,exact):
 i=t.index(exact)
 return dict(start=i,end=i+len(exact),exact=exact)
def replace(k,field,a,b):
 u=s[k]
 assert u[field].count(a)==1,(k,a)
 u[field]=u[field].replace(a,b)
replace('aubignac-0267','source_text','Preparation','Préparation')
replace('aubignac-0269','source_text','prévoít','prévoit')
replace('aubignac-0276','source_text','precipitéë','precipitée')
replace('aubignac-0277','translation_ja','一本の指輪','一つの指輪')
for k,phrases in {
 'aubignac-0269':['Qu’il y a','Un evenement prévenu'],
 'aubignac-0270':['Préparation ;','Les semences d’une moisson future'],
 'aubignac-0273':['Medée d’Euripide','Que la catastrophe'],
 'aubignac-0277':['Curcullion','Qu’il n’avoit acheté cette fille que dix mines d’argent','Trinummus'],
}.items():
 for exact in phrases:
  u=s[k]
  if exact.endswith(' ;'):exact=exact[:-2]
  start=u['source_text'].rindex(exact) if exact=='Préparation' else u['source_text'].index(exact)
  u.setdefault('annotations',[]).append(dict(side='source',kind='emphasis',span=dict(start=start,end=start+len(exact),exact=exact)))
for n,k,fr,ja in [
 (57,'aubignac-0270','& tout l’art du Poëte consiste à trouver des apparences si bien pretextées','劇詩人の腕のすべては、もっともな理由でその準備が必要に見えるようにして'),
 (58,'aubignac-0270','Scaliger a reconnu cét artifice necessaire dans le Poëme Epique','スカリゲルは、叙事詩にこの工夫が必要だと認め'),
 (59,'aubignac-0273','Que la catastrophe est defectueuse','この劇には欠点がある'),
]:
 r=next(x for x in d['references'] if x['id']==f'aubignac-ref-{n:02}')
 assert r['from']['segment_id']==k
 r['from']['source_span']=span(s[k]['source_text'],fr)
 r['from']['translation_span']=span(s[k]['translation_ja'],ja)
def add(k,pg,txt,desc,end=None):
 u=s[k]
 loc=dict(source_id='amsterdam-1715',precision='page',printed_page=str(pg),url=f'https://archive.org/details/lapratiqueduth01aubi/page/n{pg+13}/mode/1up')
 if end:loc.update(printed_page_end=str(end))
 if loc not in u['source_locations']:u['source_locations'].append(loc)
 u.setdefault('source_variants',[]).append(dict(kind='comparison',text=txt,source_locations=[loc],description_ja=desc))
add('aubignac-0270',117,'celui-ci','原刊165頁の後筆が覆う「celuy-cy」は読める字形を採り、1715年版117頁「celui-ci」とも照合した。')
u='aubignac-0273'
for pg,txt,desc in [
 (117,'depuis peu de temps, &','原刊166頁では印刷のこの箇所が覆われ、欄外に「long temps」と読める後筆がある。1715年版117頁を角括弧で比較補足し、同じ読みに改変しない。'),
 (117,'certaines connoissances','原刊166頁では印刷のこの箇所が覆われているため、1715年版117頁を角括弧で比較補足した。'),
 (118,'deux, tirez de M. Corneille ; le premier est de sa Rhodogune, & l’autre de sa Theodore. Dans le premier exemple','原刊167頁は「Je pourrois… je m’arresteray seulement à」に続く印刷部が覆われ、後筆「des modernes」「la Rhodogune de Corneille」がある。後筆は採らず1715年版118頁から二作を明示する原文相当箇所を比較補足した。'),
]:add(u,pg,txt,desc)
for k,pg,end in [('aubignac-0275',119,None),('aubignac-0276',119,120)]:
 u=s[k]
 add(k,pg,u['source_text'][1:-1],'初版底本の原刊168頁（PDF173葉）から171頁（PDF174葉）への欠葉と、前後の印刷が覆われた白地に相当する、1715年版の『テオドール』評。比較版のみの出典。原刊169–170頁と一対一に葉割りできない。',end)
add('aubignac-0277',120,'Qui','原刊171頁の「Mais qui」に見える部分は後筆のため設定本文に含めず、1715年版120頁末の「Qui」により括弧で読める続き「voudroit…」につないだ。')
for sc in d['scope']['included']:
 if sc.get('source_id')=='amsterdam-1715':
  sc['description_ja']=sc['description_ja'].rstrip('。')+'。原刊165–167頁で覆われた印刷語句とコルネイユ評の導入は1715年版117–118頁と照合。原刊168頁から171頁へ飛ぶ欠葉と前後の空白に相当する『テオドール』評は、出典を1715年版119–120頁だけとして節中に角括弧で収録した。'
for sc in d['sources']:
 if sc['id']=='amsterdam-1715':
  sc['description_ja']='初版の画像に抹消・不鮮明な字や欠葉がある箇所の比較・補足に用いる再刊。補足は紙面を確認し、初版の可読本文と区別した。'
d['scope']['excluded'].append(dict(source_id='print',description_ja='底本PDF173葉の原刊168頁の次はPDF174葉の原刊171頁で、原刊169–170頁の1葉は底本PDFに含まれない。前後に印刷が覆われた白地もある。1715年版119–120頁の対応箇所は同版出典の比較補足として収録し、未確認の1657年版の文言を確定しない。'))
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
