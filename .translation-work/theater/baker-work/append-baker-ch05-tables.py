from pathlib import Path
from hashlib import sha256
from datetime import date,timedelta
import sys,re,yaml
work=Path(__file__).resolve().parent
p=work.parent/'drafts/baker/dramatic-technique-en-ja.yaml'
fixed=(work/'theater-drama-36580.source').read_bytes()
ls=fixed.decode('latin1').splitlines()
ob=p.read_bytes(); assert sha256(ob).hexdigest()=='2a15ac5f99e69677409437c64ac555a570c46bf9b941f6b1f4d00eed3f7311e3'
d=yaml.safe_load(ob); assert len(d['segments'])==839 and d['segments'][-1]['id']=='dt-c05-p55'
sid='pg-36580-2011'
assert next(s for s in d['sources'] if s['id']==sid)['sha256']==sha256(fixed).hexdigest()
def span(t,e,start=0):
 a=t.index(e,start);return dict(start=a,end=a+len(e),exact=e)
def seg(i,a,b,j,em=None,section='dt-c04',kind='paragraph',form=None,multiline=False):
 sep='\n' if multiline else ' '
 raw=sep.join(l.strip() for l in ls[a-1:b])
 src=raw.replace('_','')
 assert src.strip()
 t=dict(id=i,section_id=section,kind=kind,origin='source',source_text=src,source_languages=['en'],
  source_locations=[dict(source_id=sid,precision='line',line_start=a,line_end=b)],translation_ja=j,translation_status='draft')
 if form:t['source_kind']=form
 enh=[]
 for m in re.finditer(r'_([^_]+)_',raw):
  start=len(raw[:m.start()].replace('_',''))
  enh.append(dict(side='source',kind='emphasis',span=span(src,m[1],start)))
 rend=0
 for phrase in (em or []):
  x=span(j,phrase,rend);rend=x['end']
  enh.append(dict(side='translation',kind='emphasis',span=x))
 if enh:t['annotations']=enh
 d['segments'].append(t);return t
def cite(t,source,pp=None,last=None):
 x=dict(source_id=source,precision='page' if pp else 'work')
 if pp:x['printed_page']=str(pp)
 if last:x['printed_page_end']=str(last)
 t['source_locations'].append(x)
def att(t,a,b,j,n,en,why):
 q=t['source_text'].split(a,1)[1].split(b,1)[0]
 t.setdefault('attributions',[]).append(dict(voice='quoted_person',name_ja=n,name_original=en,source_span=span(t['source_text'],q),translation_span=span(t['translation_ja'],j),evidence_ja=why))
def compare(id_,title,lang,url,edition,reason,ev=None,status='public_domain',jurisdiction='���{�E�č�'):
 right=dict(status=status,jurisdiction=jurisdiction,note_ja=reason)
 if ev:right['evidence_url']=ev
 d['sources'].append(dict(id=id_,role='comparison',title=title,languages=[lang],url=url,edition=edition,work_rights=right,transcription_rights=dict(status='unknown')))


def whole(t,ja,en,why,se=None,je=None):
 s=t['source_text']; j=t['translation_ja']
 x=span(s,s if se is None else s[:s.index(se)].rstrip())
 y=span(j,j if je is None else j[:j.index(je)].rstrip())
 t.setdefault('attributions',[]).append(dict(voice='quoted_person',name_ja=ja,name_original=en,source_span=x,translation_span=y,evidence_ja=why))
sec='dt-c05'
def ch(i,a,b,j,em=None,kind='paragraph',form=None,multiline=False):
 return seg('dt-c05-'+i,a,b,j,em,section=sec,kind=kind,form=form,multiline=multiline)
compare('aitken-life-of-steele-1889-v2','The Life of Richard Steele, Volume II','en','https://books.google.com/books?id=88ewrhUi18wC','George Atherton Aitken、Wm. Isbister、ロンドン1889年。第2巻368頁、ベイカー第5章原注[41]。','伝記（1889年）と所収の18世紀台本データは日米の保護期間満了。')
paper='https://archive.org/details/dramatictechniqu00bakeuoft/page/149/mode/1up'
ordinal={'I':1,'II':2,'III':3,'IV':4,'V':5}
acts=lambda n:f'第{ordinal[n]}幕'
def cells(lf,tx):
 z=ls[lf-1].strip()
 parts=re.split(r' {2,}',z)
 if tx in ('steele','comp') and parts[0].startswith('Act '):
  parts=[' '.join(k.split()) for k in re.findall(r'Act [IVX]+ +[0-9]+ +(?:min\.|pages)',z)]
 return parts
def group(tx,sz,items,about,bib=None):
 m=[]
 for r,(line,jp) in enumerate(items,1):
  parts=cells(line,tx)
  assert len(parts)==len(jp)==sz,(line,parts,jp)
  assert ' '.join(' '.join(parts).split())==' '.join(ls[line-1].split())
  for c,(raw,ja) in enumerate(zip(parts,jp),1):
   key=f'dt-c05-table-{tx}-r{r}-c{c}'
   t=dict(id=key,section_id='dt-c05',kind='table_cell',origin='source',source_text=raw.replace('_',''),source_languages=['en'],source_locations=[dict(source_id=sid,precision='line',line_start=line,line_end=line),dict(source_id='houghton-mifflin-1919',precision='page',printed_page='149',url=paper)],translation_ja=ja,translation_status='draft')
   if raw.startswith('_') and raw.endswith('_'):
    t['annotations']=[dict(side='source',kind='emphasis',span=span(t['source_text'],t['source_text'])),dict(side='translation',kind='emphasis',span=span(ja,ja))]
   if bib:cite(t,bib,368)
   d['segments'].append(t)
   m.append(dict(segment_id=key,row=r,column=c))
 assert len(m)==sz*len(items)
 d['groups'].append(dict(id='dt-c05-table-'+tx,kind='table',members=m,separator='\n',description_ja=about))
ch('p56',5656,5672,'一幕の長さはどうあるべきだろう。規則はありえない。むろん最初と最後の幕の仕事は、あいだにある幕が一つであれ三つであれ、それらの仕事とは少し違う。あいだの幕の主な仕事が、それまで生まれた興味を保ち、高めることである一方、最初の幕はできるだけ早く興味を起こし、最後の幕はその興味を頂点に達せさせて終えなくてはならないのは明らかだ。最初の幕では登場人物を紹介し、必要な過去の経緯を告げ、物語を確かに動き出させるので、ほかの幕より長くなることが多い。ふつう最後の幕では初めから頂点まで遠くなく、頂点にたどり着きしだい、できるだけ早く幕を下ろすべきなので、最後の幕はたいてい最短である。とはいえ、時代を異にする幾つかの名高い芝居を一目見れば、一幕の長さを左右するのは、決まりきった規則ではなく、その幕がしなければならないと劇作家が決めたことを、どれだけうまく成し遂げるかだと分かる。細かい活字を二段組にしたケンブリッジ版のシェイクスピア『リア王』では、各幕は次の長さである。',['リア王'])
group('lear',2,[(5674+i,['第'+str(i+1)+'幕',v+'頁']) for i,v in enumerate(('9½','7','6½','6¼','5¼'))],'原刊149頁：ケンブリッジ版『リア王』の幕別頁数。')
ch('p57',5680,5680,'エリザベス朝の芝居を手本にした『キスメット』は、次のように分かれる。',['キスメット'])
group('kismet',2,[(5682+i,['第'+str(i+1)+'幕',v+'頁']) for i,v in enumerate(('48','33','22½'))],'原刊149頁：『キスメット』の幕別頁数。')
ch('p58',5686,5687,'リチャード・スティールの戯曲三作については、正確な上演時間を示せる［41］。')
t3=[(5689,['葬儀','思慮ある恋人たち','情のこまやかな夫'])]
times=[[30,33,25],[36,28,22],[20,24,14],[20,28,15],[20,31,18]]
total=[sum(z) for z in zip(*times)]
assert total==[126,144,94]
for i,t in enumerate(times,1):t3.append((5689+i,[f'第{i}幕　{m}分' for m in t]))
t3.append((5696,['計2時間6分','計2時間24分','計1時間34分']))
group('steele',3,t3,'原刊149頁：スティールの3作品。各列内の幕番号と時間を1対として、全5幕と総計を各作品の見出しの下に収録。','aitken-life-of-steele-1889-v2')
ch('p59',5698,5698,'近ごろの二作では、次のように分かれる。')
t4=[(5700,['カンディダ','銀の箱'])]
for i,t in enumerate([[27,27],[24,27],[21,21]],1):t4.append((5700+i,[f'第{i}幕　{m}頁' for m in t]))
group('comp',2,t4,'原刊149頁：ショー『カンディダ』とゴールズワージー『銀の箱』を幕別に対照。')
ch('p60',5705,5714,'はじめに挙げた芝居には、とても長さの違うものがある。『キスメット』［42］は上演で三時間近くかかった。『カンディダ』［43］と『銀の箱』［44］はあまりに短いので、劇場主がふつうの長さの出し物を出すには、上演を遅く始めるか、幕と幕のあいだに長く待たせるか、長いほうの芝居に一幕物を添えるか、選ばざるをえない。それでも注目されるのは、スティールの劇を除くすべてで、第1幕がほかのどの幕よりも少なくとも同じだけ長く、最終幕がもっとも短いことだ。ただ確実な原則は、すでに引いたデュマ・ペールの言葉に尽きる。「第1幕は明快に、最終幕は短く、どこも面白く」。',['キスメット','カンディダ','銀の箱','ペール'])
ch('p61',5716,5728,'全体の材料を各幕に割り振るときは、むろん劇の上演に許される時間が二時間から二時間四十五分であることを忘れてはいけない。舞台機構で通常の待ち時間を省くのでなければ、一回の幕間に五分から十五分を見込むべきだ。行間を二倍に取ってタイプで打った一頁の台本は、演じるのに一分強かかると見積もるとよい。だが、劇のために必要な間や所作があるので、どの頁も正確な上演時間は見積もりにくい。おおよそ言えば、タイプ原稿で百二十頁の三幕物は、幕間も入れて、少なくとも二時間半を満たす。だから物語を各幕に割り振るうえで最初の要件は、幕と幕のあいだにやむをえず待つ時間を入れても、観客の注意を引き止められる長さを、全体が超えないことだ。',['幕間','幕間'])
d['scope']['included'][0]['description_ja']='標題・献辞・著者序文、第1～4章本文・原注全92件、第5章の幕の数／長さと原刊149頁の全4表（電子翻刻5728行）まで初稿収録。'
d['scope']['known_gaps'][0]['description_ja']='第5章の続き（電子翻刻5730行、各幕の仕事）以降と索引は未収録。第5章原注[1]～[44]は呼出しを保持し、注定義とリンクは章末収録予定。所収の英訳・編集序の利用根拠、扉・反復飾り・図案・索引の照合、完稿後の全文対照も未了。'

ranges={}
for s in d['segments']:
 if s['section_id'] =='dt-c05':
  a=s['source_locations'][0]['line_start']; b=s['source_locations'][0]['line_end']
  for i in range(a,b+1):
   assert i not in ranges or (s['kind']=='table_cell' and ranges[i].startswith('dt-c05-table-')); ranges[i]=s['id']
assert not [(i,ls[i-1]) for i in range(4575,5729) if ls[i-1].strip() and i not in ranges]
class Dumper(yaml.SafeDumper):
 def ignore_aliases(self,data):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
def scalar(dr,s):return dr.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s and not any(l.endswith(' ') for l in s.splitlines()) else '"')
Dumper.add_representer(str,scalar)
rv=yaml.dump(d,Dumper=Dumper,allow_unicode=True,sort_keys=False,width=168).encode('utf-8')
assert yaml.safe_load(rv)==d and len(d['segments'])==890
sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')))
from translation_yaml import validate_document
err=validate_document(d,p.parent)
if err:raise ValueError(err)
assert p.read_bytes()==ob
tmp=p.with_suffix('.yaml.new');assert not tmp.exists();tmp.write_bytes(rv);tmp.replace(p)
print('Baker',len(d['segments']),'through line 5728; next 5730',sha256(rv).hexdigest())
















