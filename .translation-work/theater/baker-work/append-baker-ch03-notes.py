from pathlib import Path
from hashlib import sha256
from datetime import date,timedelta
import sys,re,yaml
work=Path(__file__).resolve().parent
p=work.parent/'drafts/baker/dramatic-technique-en-ja.yaml'
fixed=(work/'theater-drama-36580.source').read_bytes()
ls=fixed.decode('latin1').splitlines()
ob=p.read_bytes(); assert sha256(ob).hexdigest()=='fa2e869fc96be522a2b93601d128df405b6350015014ab9d303637527c99e8e4'
d=yaml.safe_load(ob); assert len(d['segments'])==402 and d['segments'][-1]['id']=='dt-c03-p25'
sid='pg-36580-2011'
assert next(s for s in d['sources'] if s['id']==sid)['sha256']==sha256(fixed).hexdigest()
def span(t,e,start=0):
 a=t.index(e,start);return dict(start=a,end=a+len(e),exact=e)
def seg(i,a,b,j,em=None,section='dt-c03',kind='paragraph',form=None,multiline=False):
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
def compare(id_,title,lang,url,edition,reason,ev=None,status='public_domain',jurisdiction='日本・米国'):
 right=dict(status=status,jurisdiction=jurisdiction,note_ja=reason)
 if ev:right['evidence_url']=ev
 d['sources'].append(dict(id=id_,role='comparison',title=title,languages=[lang],url=url,edition=edition,work_rights=right,transcription_rights=dict(status='unknown')))


poem=[
 ('初秋の晴れた、あの朝のこと。','リーが山の障壁を越えてきた。'),
 ('曲がる山道を下ってくる。','馬の兵、歩く兵、フレデリックの町へ。'),
 ('銀の星がついた四十本の旗。','真紅の縞が入った四十本の旗。'),
 ('朝の風にひるがえっていた。','真昼の日が見下ろすと、もう一本もなかった。'),
 ('そのとき老いたバーバラ・フリーチーが立ち上がった。','九十年を重ね、背は曲がっていた。'),
 ('フレデリックの町で一番勇ましく、','男たちが引き下ろした旗を取り上げた。'),
 ('屋根裏の窓に旗竿を立てた。','今も忠節を守る心が一つあると示すため。'),
 ('反乱軍の足音が通りを上ってきた。','先頭には馬に乗ったストーンウォール・ジャクソン。'),
 ('つばが垂れた帽子の下から左右を、','ちらりと見る。古い旗が目に入った。'),
 ('「止まれ！」土ぼこりで茶色の隊列がぴたりと止まる。','「撃て！」銃声が火を吐いた。'),
 ('窓はガラスも枠も砕け散った。','旗には幾筋も深い裂け目が走った。'),
 ('折れた旗竿から落ちると見るや、','バーバラ婆さんは絹の旗をひっつかんだ。'),
 ('窓の敷居から大きく身を乗り出し、','女王のように気高くそれを振った。'),
 ('「撃つなら、この老いた白髪の頭を撃ちなさい。','でも、あなたの国の旗は助けてください」と言った。'),
 ('悲しみの影と恥じらいの赤みが、','司令官の顔をよぎった。'),
 ('その女の行いと言葉に触れ、','彼の内に眠っていた高潔な心が目を覚ました。'),
 ('「あの白髪に指一本でも触れた者は、','犬同然に死ぬぞ。進め！」と彼は言った。'),
 ('フレデリックの通りには終日、','行軍する兵の足音が鳴り響いた。'),
 ('自由の旗は一日じゅう翻った。','反乱軍の大軍の頭上を。'),
]
compare('whittier-frietchie-1863','Barbara Frietchie','en','https://tile.loc.gov/storage-services/service/ll/usrep/usrep491/usrep491397/usrep491397.pdf','ジョン・グリーンリーフ・ホイッティアの詩。ベイカーの原注[17]に収めた19連が訳出範囲であり、詩の刊本全体を再録しない。','著者1807–1892年の詩。引用詩は刊行から長期経過。リンクは米連邦最高裁判所判例に再引用された一節の印刷資料であり、本書はPGのベイカー採録範囲を使う。')
di='https://fr.wikisource.org/wiki/Page:Diderot_-_%C5%92uvres_compl%C3%A8tes,_%C3%A9d._Ass%C3%A9zat,_VII.djvu/331'
compare('diderot-poesie-garnier','De la Poésie dramatique','fr',di,'ドニ・ディドロ著、アセザ編『ディドロ全集』第7巻、パリ、ガルニエ兄弟、1875年版321頁。','十八世紀フランス原著。比較する刊本も十九世紀刊。','https://catalogue.bnf.fr/ark:/12148/cb303406262')
paper='https://archive.org/details/dramatictechniqu00bakeuoft'
smap={s['id']:s for s in d['segments']}
for i,name,x in [('dt-c03-p23','ハートの著書125頁','71'),('dt-c03-p25','ディドロの『劇詩について』321頁','72')]:
 cite(smap[i],'houghton-mifflin-1919',x)
 smap[i]['attributions'][0]['evidence_ja']=f'1919年刊原版{x}頁の脚注1の文献は{name}。PGは巻末集約時に第3章の原注30・31の内容を入れ違えたため、ここでは紙原刊の実物で対応を回復。'
cite(smap['dt-c03-p25'],'diderot-poesie-garnier',321)
sec='dt-c03-notes'
d['sections'].append(dict(id=sec,parent_id='dt-c03',kind='section',origin='source',heading_segment_ids=['dt-c03-notes-heading']))
seg('dt-c03-notes-heading',2788,2788,'原注',section=sec,kind='heading')
rows=[
 (2790,2791,'A・ビネ、J・パッシー「劇作家、パイユロン」『心理学年報』、一八九四年、98～99頁。',['劇作家、パイユロン','心理学年報'],'binet-passy-1894',98,99),
 (2793,2794,'ジェローム・A・ハート『サルドゥとその戯曲』127頁。J・B・リッピンコット社、フィラデルフィア。',['サルドゥとその戯曲'],'hart-sardou-1913',127,None),
 (2796,2796,'「劇作家、デュマ・フィス」77頁。',['劇作家、デュマ・フィス'],'binet-passy-1894',77,None),
 (2798,2798,'ダンセイニ卿『五つの戯曲』86頁。ミッチェル・ケナリー、ニューヨーク。',['五つの戯曲'],'dunsany-five-plays-1914',86,None),
 (2800,2801,'「劇作家、サルドゥ」『心理学年報』、一八九四年、66頁。',['劇作家、サルドゥ','心理学年報'],'binet-passy-1894',66,None),
 (2803,2804,'ウィリアム・アーチャー『戯曲の書き方』18～19頁、注。スモール・メイナード社、ボストン。',['戯曲の書き方'],'archer-play-making-1912',18,19),
 (2806,2806,'「劇作家、サルドゥ」66頁。',['劇作家、サルドゥ'],'binet-passy-1894',66,None),
 (2808,2808,'「劇作家、ド・キュレル氏」121頁。',['劇作家、ド・キュレル氏'],'binet-curel-1894',121,None),
 (2810,2811,'『イプセンの仕事場から』から。『著作集』第10巻、91～92頁。チャールズ・スクリブナーズ・サンズ、ニューヨーク。',['イプセンの仕事場から','著作集'],'ibsen-chater-workshop-1911',91,92),
 (2813,2814,'証拠はW・C・ハズリットの『シェイクスピア文庫』を参照。シェイクスピアの戯曲の典拠を集めた本である。',['シェイクスピア文庫'],None,None,None),
 (2816,2817,'ベル・レットル叢書。F・E・シェリング編。D・C・ヒース社、ボストンおよびニューヨーク。',[],None,None,None),
 (2819,2819,'マーメイド叢書、またはエヴリマンズ・ライブラリー。',[],None,None,None),
 (2821,2823,'英訳はブレンターノ刊。トーマス・H・ディキンソン編『現代主要劇作家集』にも収録。ホートン・ミフリン社、ボストン。',['現代主要劇作家集'],None,None,None),
 (2825,2825,'49頁の注。',['注'],'archer-play-making-1912',49,None),
 (2827,2827,'J・W・ルース社、ボストン。シジウィック・アンド・ジャクソン社、ロンドン。',[],None,None,None),
 (2829,2830,'『戯曲集』第1巻、ルートヴィヒ・ルイソーン編。B・ヒューバッハ、ニューヨーク。',['戯曲集'],None,None,None),
 (2832,2833,'比較の助けとなるよう、フィッチ氏に題材を思いつかせたホイッティアの詩句を、以下に添えた。',[],'whittier-frietchie-1863',None,None),
 (2892,2893,'ノーマン・ハプグッド『アメリカの舞台』90頁。マクミラン社、ニューヨーク。',['アメリカの舞台'],'hapgood-stage-america-1901',90,None),
 (2895,2896,'クライド・フィッチ『バーバラ・フリーチー』126頁。ライフ・パブリッシング社、ニューヨーク。',['バーバラ・フリーチー'],'fitch-frietchie-1900',126,None),
 (2898,2899,'ウィリアム・アーチャー『戯曲の書き方』24～25頁。スモール・メイナード社、ボストン。',['戯曲の書き方'],'archer-play-making-1912',24,25),
 (2901,2902,'ジョルジュ・ポルティ『劇的状況の三十六類型』。メルキュール・ド・フランス社版、一八九五年、1頁。',['劇的状況の三十六類型','メルキュール・ド・フランス'],'polti-1895',1,None),
 (2904,2905,'『無頓着な夫』と『腹を立てた夫』はどちらもコリー・シバー作。本文は一七七七年刊『著作集』第2巻、第4巻を参照。',['無頓着な夫','腹を立てた夫','著作集'],None,None,None),
 (2907,2907,'メシュエン社、ロンドン。',[],None,None,None),
 (2909,2909,'未翻訳。フランス語版はP・V・ストック、パリ。',[],None,None,None),
 (2911,2912,'フィオナ・マクラウド『ウスナの一族』序。トマス・B・モッシャー刊、メイン州ポートランド、一九〇三年。',['ウスナの一族'],'sharp-usna-1903',None,None),
 (2914,2915,'ジョン・ゴールズワージー「演劇をめぐる幾つかの常識」『アトランティック・マンスリー』一九〇九年十二月号。',['演劇をめぐる幾つかの常識','アトランティック・マンスリー'],None,None,None),
 (2917,2917,'W・C・ハズリット編『シェイクスピア文庫』第1巻、387～412頁。',['シェイクスピア文庫'],None,None,None),
 (2919,2919,'レッシング『ハンブルク演劇論』279頁。ボーン版。',['ハンブルク演劇論'],'lessing-zimmern-bohn-1890',279,None),
 (2921,2922,'ヘンリー・サヴィッジ「劇作家たちの合衆国」『ブックマン』一九〇九年九月号。',['劇作家たちの合衆国','ブックマン'],'bookman-1909-09',None,None),
 (2927,2928,'J・A・ハート『サルドゥとその戯曲』125頁。J・B・リッピンコット社、フィラデルフィア。',['サルドゥとその戯曲'],'hart-sardou-1913',125,None),
 (2924,2925,'ディドロ「劇詩について」『全集』第7巻、321頁。ガルニエ兄弟、パリ。',['劇詩について','全集'],'diderot-poesie-garnier',321,None),
]
for n,(a,b,j,em,bib,pp,last) in enumerate(rows,1):
 key=f'dt-c03-note-{n}'
 body=seg(key+'-text',a,b,j,em,section=sec,kind='note_body')
 bodylist=[dict(segment_id=body['id'])]
 if n==17:
  stanza=[]
  for k,(l1,l2) in enumerate(poem,1):
   start=2835+3*(k-1)
   s=seg(f'dt-c03-whittier-{k:02d}',start,start+1,l1+'\n'+l2,section=sec,kind='note_body',form='verse',multiline=True)
   cite(s,'whittier-frietchie-1863')
   stanza.append(dict(segment_id=s['id']))
  d['groups'].append(dict(id='dt-c03-whittier-note-poem',kind='poem',members=stanza,separator='\n\n'))
  bodylist+=stanza
 if n in (30,31):
  printed=str(71+(n-30))
  cite(body,'houghton-mifflin-1919',printed)
 if bib:cite(body,bib,pp,last)
 mark=f'[{n}]'; ja_mark=f'［{n}］'
 hits=[s for s in d['segments'] if s['section_id']=='dt-c03' and mark in s['source_text']]
 assert len(hits)==1,(n,[s['id'] for s in hits])
 target=hits[0]
 d['notes'].append(dict(id=key,origin='author',form='footnote',label=str(n),body=bodylist,source_locations=body['source_locations']))
 d['references'].append(dict(id=f'dt-c03-ref-{n}',kind='note',origin='source',status='verified',**{'from':dict(segment_id=target['id'],source_span=span(target['source_text'],mark),translation_span=span(target['translation_ja'],ja_mark)),'to':dict(type='note',id=key)}))
d['provenance']['chapter_3_note_order']=dict(note_ja='紙原刊は頁ごとに脚注を置く。Project Gutenbergのみ、章末へ集約して[30]サルドゥ・[31]ディドロの呼出しの順と、注本文ディドロ・ハートの順との食い違いが生じている。訳稿は原刊p71・72を確認し、原刊と同じ組に戻した。PGの注本文・行番号は変更せず、それぞれのsource_locationに保持。',physical_pages=[paper+'/page/71/mode/1up',paper+'/page/72/mode/1up'])
d['scope']['included'][0]['description_ja']='原書の標題・献辞・著者序文、第1～3章の本文と原注全50件。第3章原注[17]はホイッティア詩のベイカー採録19連すべてを含む。全体は初稿。'
d['scope']['known_gaps'][0]['description_ja']='第4章（電子翻刻2933行）から巻末まで未訳。デュマ『ジョルジュ公妃』の採録英訳は利用根拠未確定。完稿後の全文見直し、標題紙の意匠・反復区切り飾り・図案・巻末索引の照合は未実施。'
d['provenance']['chapter_3_progress'].update(first_waiting_id='dt-c04-number',next_source_line=2933,coverage_end_source_line=2928,chapter_3_notes=31)

ranges={}
for s in d['segments']:
 if s['section_id'] in ('dt-c03','dt-c03-notes'):
  a=s['source_locations'][0]['line_start']; b=s['source_locations'][0]['line_end']
  for i in range(a,b+1):assert i not in ranges; ranges[i]=s['id']
assert not [(i,ls[i-1]) for i in range(2034,2929) if ls[i-1].strip() and i not in ranges]
class Dumper(yaml.SafeDumper):
 def ignore_aliases(self,data):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
def scalar(dr,s):return dr.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s and not any(l.endswith(' ') for l in s.splitlines()) else '"')
Dumper.add_representer(str,scalar)
rv=yaml.dump(d,Dumper=Dumper,allow_unicode=True,sort_keys=False,width=168).encode('utf-8')
assert yaml.safe_load(rv)==d and len(d['segments'])==453
sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')))
from translation_yaml import validate_document
err=validate_document(d,p.parent)
if err:raise ValueError(err)
assert p.read_bytes()==ob
tmp=p.with_suffix('.yaml.new');assert not tmp.exists();tmp.write_bytes(rv);tmp.replace(p)
print('Baker',len(d['segments']),'through line 2928; next 2933',sha256(rv).hexdigest())

