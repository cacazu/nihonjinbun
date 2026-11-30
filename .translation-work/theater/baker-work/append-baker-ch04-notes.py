from pathlib import Path
from hashlib import sha256
from datetime import date,timedelta
import sys,re,yaml
work=Path(__file__).resolve().parent
p=work.parent/'drafts/baker/dramatic-technique-en-ja.yaml'
fixed=(work/'theater-drama-36580.source').read_bytes()
ls=fixed.decode('latin1').splitlines()
ob=p.read_bytes(); assert sha256(ob).hexdigest()=='61d38910db7ebb28ccea1dbcf9fc777d3827dd46323d015915ca407635a1fc65'
d=yaml.safe_load(ob); assert len(d['segments'])==674 and d['segments'][-1]['id']=='dt-c04-p56'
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
compare('curel-clark-false-saint-1916','A False Saint','en','https://ead-pdfs.library.yale.edu/1665.pdf','F. de Curel、B. H. Clark英訳、ドラマ・リーグ叢書、Doubleday, Page & Co.。イェール大学クラーク文書の略歴は1916年と記録。','戯曲と1916年のクラーク英訳は日米とも保護期間満了。第4章原注[10]は作品の案内で、前後の引用はクラーク訳の舞台せりふではなく別の資料。','https://www.marxists.org/history/usa/pubs/masses/issues/hathitrust/v08n03-w55-jan-1916-u-mich-masses.pdf')
sec='dt-c04-notes'
d['sections'].append(dict(id=sec,parent_id='dt-c04',kind='section',origin='source',heading_segment_ids=['dt-c04-notes-heading']))
seg('dt-c04-notes-heading',4466,4466,'原注',section=sec,kind='heading')
rows=[[4468,4468,"サミュエル・フレンチ社、ニューヨーク。"],[4470,4470,"チャールズ・スクリブナーズ・サンズ社、ニューヨーク。"],[4472,4472,"ドラマ・リーグ叢書。ダブルデイ・ペイジ社、ニューヨーク。"],[4474,4474,"ブレンターノ社、ニューヨーク。"],[4476,4476,"『揺り籠』。P・V・ストック社、パリ。",["揺り籠"]],[4478,4479,"アレクサンドル・デュマ・フィス『ジョルジュ公妃』の序「公衆へ」。『全集』第5巻、79頁。カルマン＝レヴィ社、パリ。",["ジョルジュ公妃","公衆へ","全集"],"dumas-princesse-georges-authority",79],[4481,4482,"ディドロ「劇詩について」。『全集』第7巻、321–322頁。ガルニエ兄弟社、パリ。",["劇詩について","全集"],"diderot-poesie-garnier",321,322],[4484,4485,"「劇作家たち。F・ド・キュレル」、『心理学年報』、1874年、121頁。",["劇作家たち。F・ド・キュレル","心理学年報"],"binet-curel-1894",121],[4487,4489,"『ブルワー＝リットンからマクレディへの書簡』35頁。ブランダー・マシューズ序。カータレット・ブック・クラブ私家版、ニュージャージー州ニューアーク、1911年。",["ブルワー＝リットンからマクレディへの書簡"],"lytton-macready-letters-1911",35],[4491,4492,"F・ド・キュレル『偽の聖女』。B・H・クラーク訳。ドラマ・リーグ叢書、ダブルデイ・ペイジ社、ニューヨーク。",["偽の聖女"],"curel-clark-false-saint-1916"],[4494,4495,"「劇作家たち。F・ド・キュレル」、『心理学年報』、1894年、121–123頁。",["劇作家たち。F・ド・キュレル","心理学年報"],"binet-curel-1894",121,123],[4497,4498,"ウィリアム・アーチャー『戯曲の書き方』、58–59頁の注。スモール・メイナード社、ボストン。",["戯曲の書き方"],"archer-play-making-1912",58,59],[4500,4500,"第10章「劇作家とその観客」を参照。"],[4502,4502,"第9章を参照。"],[4504,4505,"エドガー・セルウィン「私の最良の芝居」。『グリーン・ブック・マガジン』1911年3月号、536–537頁。",["私の最良の芝居","グリーン・ブック・マガジン"],"selwyn-my-best-play-1911",536,537],[4507,4507,"同上。",["同上"],"selwyn-my-best-play-1911",536,537],[4509,4510,"エドモン・アロクール『オベルレ家』。『リリュストラシオン・テアトラル』1905年12月9日、5頁。",["オベルレ家","リリュストラシオン・テアトラル"],"haraucourt-oberle-1905",5],[4512,4512,"『オベルレ家』7頁。",["オベルレ家"],"haraucourt-oberle-1905",7],[4514,4515,"『トマス・ミドルトン戯曲集』。マーメイド叢書、チャールズ・スクリブナーズ・サンズ社、ニューヨーク。",["トマス・ミドルトン戯曲集"],"middleton-mermaid-1887"],[4517,4518,"『A・N・オストロフスキー戯曲傑作集』。E・デュラン＝グレヴィル。E・プロン・ヌリ社、パリ。",["A・N・オストロフスキー戯曲傑作集"],"ostrovsky-durand-greville-1889"],[4520,4521,"アルフレッド・テニスン卿『ベケット』第1幕第4場。マクミラン社、ニューヨーク。",["ベケット"],"tennyson-irving-becket-1893"],[4523,4523,"『ブルワー＝リットン書簡』38頁、ブランダー・マシューズ編。",["ブルワー＝リットン書簡"],"lytton-macready-letters-1911",38],[4525,4526,"『トマス・デッカー戯曲集』。マーメイド叢書、チャールズ・スクリブナーズ・サンズ社、ニューヨーク。",["トマス・デッカー戯曲集"],"dekker-shoemakers-holiday-mermaid"],[4528,4528,"A・F・ランゲ編。マイヤー・ウント・ミュラー社、ベルリン。",[],"deloney-gentle-craft-lange-1903"],[4530,4530,"『ブルワー＝リットン書簡』36–37頁、ブランダー・マシューズ編。",["ブルワー＝リットン書簡"],"lytton-macready-letters-1911",36,37],[4532,4533,"『ジョルジュ公妃』の序「公衆へ」。『全集』第5巻、78頁。カルマン＝レヴィ社、パリ。",["ジョルジュ公妃","公衆へ","全集"],"dumas-princesse-georges-authority",78],[4535,4536,"『ある女の責め苦』の序。『全集』第5巻。カルマン＝レヴィ社、パリ。",["ある女の責め苦","全集"],"dumas-princesse-georges-authority"],[4538,4538,"ウォルター・H・ベイカー社、ボストン。W・ハイネマン社、ロンドン。",[],"pinero-magistrate-heinemann"],[4540,4540,"マクミラン社、ニューヨーク。"],[4542,4542,"『短い戯曲七篇』。モーンセル社、ダブリン。",["短い戯曲七篇"]],[4544,4544,"J・W・ルース社、ボストン。シジウィック・アンド・ジャクソン社、ロンドン。"],[4546,4546,"J・W・ルース社、ボストン。シジウィック・アンド・ジャクソン社、ロンドン。"],[4548,4548,"ハーパー・アンド・ブラザーズ社、ニューヨーク。"],[4550,4550,"ハースト・アンド・ブラケット社、ロンドン。"],[4552,4552,"ダブルデイ・アンド・マクルーア社、ニューヨーク。"],[4554,4554,"マクミラン社、ニューヨーク。"],[4556,4556,"マクミラン社、ニューヨーク。"],[4558,4559,"『トマス・ミドルトン戯曲集』。マーメイド叢書、チャールズ・スクリブナーズ・サンズ社、ニューヨーク。",["トマス・ミドルトン戯曲集"],"middleton-mermaid-1887"],[4561,4562,"『ボーモントとフレッチャー全集』第4巻。ホエリーおよびコールマン編、1811年。",["ボーモントとフレッチャー全集"]],[4564,4565,"H・H・デイヴィス『軟体動物』。ウォルター・H・ベイカー社、ボストン。W・ハイネマン社、ロンドン。",["軟体動物"]],[4567,4568,"『イングランド書簡』第19信「喜劇について」170頁。バーゼル刊の銘、1734年。",["イングランド書簡","喜劇について"],"voltaire-lettres-basle-1734",170],[4570,4570,"『ハンブルク演劇論』265頁。ボーン叢書版。",["ハンブルク演劇論"],"lessing-zimmern-bohn-1890",265]]
paper='https://archive.org/details/dramatictechniqu00bakeuoft'
ps=['dt-c04-p05','dt-c04-p06']
assert all(x in [s['id'] for s in d['segments']] for x in ps)
for n,row in enumerate(rows,1):
 a,b,j,*ex=row; em,bib,pg,last=(ex+[None,None,None,None])[:4]
 key=f'dt-c04-note-{n}'
 label=f'[{n}]'
 body=seg(key+'-text',a,b,j,em,section=sec,kind='note_body')
 if bib:cite(body,bib,pg,last)
 more={}
 if n in (8,11,12):
  pp=76 if n==8 else 78
  cite(body,'houghton-mifflin-1919',pp)
  body['source_locations'][-1]['url']=paper+f'/page/{pp}/mode/1up'
 if n==8:more['description_ja']='1919年本76頁脚注に1874年と印字。そのまま訳出した。ビネの実際の巻年と同書78頁（原注11）では1894年。'
 match=[s for s in d['segments'] if s['section_id']=='dt-c04' and label in s['source_text']]
 assert len(match)==1,(n,[v['id'] for v in match])
 target=match[0]
 d['notes'].append(dict(id=key,origin='author',form='footnote',label=str(n),body=[dict(segment_id=body['id'])],source_locations=body['source_locations'],**more))
 d['references'].append(dict(id=f'dt-c04-ref-{n}',kind='note',origin='source',status='verified',**{'from':dict(segment_id=target['id'],source_span=span(target['source_text'],label),translation_span=span(target['translation_ja'],f'［{n}］')),'to':dict(type='note',id=key)}))
assert len(rows)==42
d['provenance']['chapter_4_progress']=dict(coverage_end_source_line=4570,next_source_line=4575,first_waiting_id='dt-c05-number',chapter_4_notes=42,source_note_ja='表記の1874年は転写誤りではなく原刊76頁に印字（原注8）。原注11の原刊78頁および実際の出典巻年は1894年。原注13・14から先の第10・9章への内部リンクは各章の収録後に接続する。',physical_pages=[paper+'/page/76/mode/1up',paper+'/page/78/mode/1up'])
d['scope']['included'][0]['description_ja']='標題・献辞・著者序文、第1～4章本文と原注全92件を、原文に沿って初稿収録。第4章の原注42件は全呼出しからのリンク付き。'
d['scope']['known_gaps'][0]['description_ja']='第5章（電子翻刻4575行、材料の配分／幕の数と長さ）以降および索引まで未収録。『ジョルジュ公妃』『オベルレ家』『雷雨』のベイカー所収英訳の訳者・利用根拠は調査中。完稿後の全文対照、標題紙の意匠・反復区切り飾り・図案・巻末索引の照合は未実施。'

ranges={}
for s in d['segments']:
 if s['section_id'] in ('dt-c04','dt-c04-notes'):
  a=s['source_locations'][0]['line_start']; b=s['source_locations'][0]['line_end']
  for i in range(a,b+1):assert i not in ranges; ranges[i]=s['id']
assert not [(i,ls[i-1]) for i in range(2933,4571) if ls[i-1].strip() and i not in ranges]
class Dumper(yaml.SafeDumper):
 def ignore_aliases(self,data):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
def scalar(dr,s):return dr.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s and not any(l.endswith(' ') for l in s.splitlines()) else '"')
Dumper.add_representer(str,scalar)
rv=yaml.dump(d,Dumper=Dumper,allow_unicode=True,sort_keys=False,width=168).encode('utf-8')
assert yaml.safe_load(rv)==d and len(d['segments'])==717
sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')))
from translation_yaml import validate_document
err=validate_document(d,p.parent)
if err:raise ValueError(err)
assert p.read_bytes()==ob
tmp=p.with_suffix('.yaml.new');assert not tmp.exists();tmp.write_bytes(rv);tmp.replace(p)
print('Baker',len(d['segments']),'through line 4570; next 4575',sha256(rv).hexdigest())








