from pathlib import Path
import hashlib,yaml
p=Path('../drafts/theatre/aubignac-pratique-du-theatre-1657-fr-ja.yaml')
old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='08f936f5f212ce72f9312617db79a4707b4838328c2095f8fa8dd546baab145f'
d=yaml.safe_load(old)
s={v['id']:v for v in d['segments']}
def span(t,exact):
 i=t.index(exact)
 return dict(start=i,end=i+len(exact),exact=exact)
s['aubignac-0255']['source_languages']=['it']
s['aubignac-0258']['source_languages']=['grc','la']
u=s['aubignac-0259']
assert 'Lusin[u]s' in u['source_text']
u['source_text']=u['source_text'].replace('Lusin[u]s','Lusinus')
for k,phrases in {
 'aubignac-0255':['Tale Poëma reppresenta una attione fatta in otto o dieci hore al più.'],
 'aubignac-0256':['Scenicum negotium totum sex octove horis peragitur'],
 'aubignac-0257':['Que la Tragédie s’efforce toûjours de renfermer son action dans le tour d’un Soleil, ou de changer un peu ce temps','le Rhesus','l’Electre','l’Amphitryon','changer pour exceder'],
 'aubignac-0263':['l’Ion','l’Amphitryon','l’Andrienne'],
 'aubignac-0266':['le jour','devoit accoucher','Suppliantes','Captifs','Que la Tragédie s’efforce de se renfermer toute entiere dans le tour d’un Soleil'],
}.items():
 u=s[k]
 for exact in phrases:
  u.setdefault('annotations',[]).append(dict(side='source',kind='emphasis',span=span(u['source_text'],exact)))
for n,k,fr,ja in [
 (52,'aubignac-0254','Rossy ne porte point l’action du Theatre au delà de 8. ou dix heures','ロッシは、劇の行為に八時間ないし十時間以上を割かない'),
 (53,'aubignac-0254','Scaliger plus rigoureusement, mais aussi plus raisonnablement veut qu’elle s’achéve dans l’espace de six heures','スカリゲルは、もっと厳しいがそれだけ理にかなった仕方で、六時間以内に終えることを求めている'),
 (54,'aubignac-0257','ou de changer un peu ce temps','あるいはその時間を少しずらすよう努める'),
 (55,'aubignac-0259','les Anciens en jouoient quatre par jour','古代の人々が公の競演で一日に四本を上演した'),
 (56,'aubignac-0264','le Poëte en suite doit s’étudier à assembler tous ses incidens si adroittement en un même jour','劇詩人は、いかにも作為的にも、無理にまとめたようにも見えないよう、すべての出来事を巧みに同じ一日に集めること'),
]:
 r=next(x for x in d['references'] if x['id']==f'aubignac-ref-{n:02}')
 assert r['from']['segment_id']==k
 r['from']['source_span']=span(s[k]['source_text'],fr)
 r['from']['translation_span']=span(s[k]['translation_ja'],ja)
def add(k,pg,txt,desc,paired=True):
 u=s[k]
 loc=dict(source_id='amsterdam-1715',precision='page',printed_page=str(pg),url=f'https://archive.org/details/lapratiqueduth01aubi/page/n{pg+13}/mode/1up')
 if paired and loc not in u['source_locations']:
  u['source_locations'].append(loc)
 u.setdefault('source_variants',[]).append(dict(kind='comparison',text=txt,source_locations=[loc],description_ja=desc))
add('aubignac-0257',111,'le coucher','原刊157頁で不鮮明な「le coucher」の字形を1715年版111頁で照合し角括弧で補った。直後の夜間の説明は原刊で「entre le coucher & le lever」と読めるため、後版が前文と同じ語順に変えた誤りは採らない。')
add('aubignac-0257',112,s['aubignac-0257']['source_text'].split('[')[-1][:-1],'1657年底本158頁のコルネイユ近作の部分は後から紙を貼ったように見える白地で読めず、行頭の印刷の痕跡が残る。1715年版112頁の対応文を括弧で比較補足した。現時点では1657年未抹消冊子の同文を直接確認できない。')
for k,info in {
 'aubignac-0261':'原刊159頁では白地に行の一部のみ残る。1715年版113頁から『ポンペイウスの死』と『シンナ』の例を比較補足。底本の可読印刷と区別した。',
 'aubignac-0262':'原刊160頁では巧みな準備の次に抹消の痕跡がある。1715年版113頁の対応する一節を比較補足。後版のつながりに合わせて原刊可読部の句点を変更してはいない。',
 'aubignac-0263':'原刊160頁では古代三作の例のあと、白地に僅かな黒い痕跡がある。1715年版113頁のコルネイユの例を比較補足。後版の段落区分はここでは採らない。',
}.items(): 
 add(k,113,s[k]['source_text'].split('[')[-1][:-1],info)
add('aubignac-0266',114,'la nuit même qu’Alcméne étoit accouchée d’Hercules','原刊161頁で判読できる語句は「le jour même qu’Alcméne devoit accoucher d’Hercules」。後版114頁の「その夜に出産した」とは昼夜と時制が異なるため、原刊を訳した。',False)
for sc in d['scope'].get('included',[]):
 if sc.get('source_id')=='amsterdam-1715':
  a=sc['description_ja']
  sc['description_ja']=a.rstrip('。')+'。加えて原刊157頁の不鮮明語句と158～160頁の覆われた部分4箇所に、1715年版111～113頁の明示的な比較補足を付けた（原刊の文言と確認できた箇所と区別）。原刊161頁と1715年版114頁の異同を記録したが、当該本文は原刊の読み。'
  break
else: raise RuntimeError('no comparison scope')
class D(yaml.SafeDumper):
 def ignore_aliases(self,x):return True
D.add_representer(str,lambda d,s:d.represent_scalar('tag:yaml.org,2002:str',s,style=('|' if '\n' in s else '"')))
b=yaml.dump(d,Dumper=D,sort_keys=False,allow_unicode=True,width=100000)
assert yaml.safe_load(b)==d
q=p.with_suffix('.yaml.pending');assert p.read_bytes()==old
with q.open('x',encoding='utf-8',newline='\n') as f:f.write(b)
q.replace(p)
print(len(d['segments']),sum(len(v['translation_ja']) for v in d['segments']),len(d['notes']),hashlib.sha256(p.read_bytes()).hexdigest())
