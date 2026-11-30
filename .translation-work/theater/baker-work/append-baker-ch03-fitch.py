from pathlib import Path
from hashlib import sha256
from datetime import date,timedelta
import sys,re,yaml
work=Path(__file__).resolve().parent
p=work.parent/'drafts/baker/dramatic-technique-en-ja.yaml'
fixed=(work/'theater-drama-36580.source').read_bytes()
ls=fixed.decode('latin1').splitlines()
ob=p.read_bytes(); assert sha256(ob).hexdigest()=='b3423489b4f5cf947622916beab8b1acb1c450d2e9b335ad28d053cbabbb9d25'
d=yaml.safe_load(ob); assert len(d['segments'])==377 and d['segments'][-1]['id']=='dt-c03-p12'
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


from datetime import date,timedelta
limit=date(2001,12,31)+timedelta(days=3794)
assert limit==date(2012,5,21)
for s in d['sources']:
 if s['id']=='ibsen-chater-workshop-1911':
  s['work_rights'].update(status='public_domain',jurisdiction='日本・米国（採用英訳）',evidence_url='https://runeberg.org/authors/chateart.html',note_ja='英訳者アーサー・グローヴナー・チェイター（1866–1951年）。1911年ニューヨーク刊行。日本の旧死後50年の2001年末に最大3794日を加えても2012年5月に満了し、2018年末の延長で復活しない。文化庁「著作物等の保護期間の延長に関するQ&A」問4・8。')
  s['description_ja']='比較本の91・92頁を紙面で確認し、英語版をチェイターに同定。ベイカーから見て原注の巻番号はX、今回確認できる1911年ニューヨーク刊本はXII。ベイカーは例えば of home を収録しない。本文はベイカーの採録形を保持。'
compare('fitch-frietchie-1900','Barbara Frietchie, the Frederick Girl: A Play in Four Acts','en','https://archive.org/details/barbarafrietchie00fitcrich','クライド・フィッチ、Life Publishing Company、ニューヨーク、1900年。','1900年米国刊。同年の資料は議会図書館所蔵、フィッチ1865–1909年。米・日の著作権保護期間満了。','https://findingaids.loc.gov/exist_collections/ead3pdf/music/2017/mu017012.pdf')
q='北部の男が南部の娘を愛する。娘は父にそむいて家を飛び出し、男と結婚しようとする。急に戦闘が起こり、式は挙げられない。南軍が牧師館を占領し、兵を配置する。そこに残ったバーバラは、連隊とともに通りかかる恋人を南軍の狙撃兵が撃とうとしているのを見て、ひざまずき、手に取った銃をゆっくり向け、その南軍兵を撃つ。恋人は負傷しており、彼女は父や兄や南軍側の求婚者から、また彼の命を奪いかねないわずかな物音からも彼を守ろうと力を尽くす。男は死ぬ。北部の大義とすっかり一つになった彼女は、ホイッティアの詩の老女と同じように南軍に向かって旗を振り、気の狂った南軍側の求婚者に撃たれる。'
t=seg('dt-c03-p13',2352,2379,'では、物語と筋立ては何が違うのか。劇を論じるとき「物語」が指すべきなのは、何についての芝居かを友人にできるだけ手短に語ろうとして、煮詰めた末に残るものである。ノブロック氏が、芝居の生きて動く部分、つまり芝居の「動詞」と呼ぶものだ。クライド・フィッチの心の中で、ホイッティアの詩から新たな姿をとった戯曲『バーバラ・フリーチー』の物語はこうである［17］。「'+q+'」［18］。このあらましで物語ははっきりするが、戯曲の場面の順序も、先を気にさせるところも、頂点も、少しも示されないことに注意してほしい。これは『バーバラ・フリーチー』の物語であって、筋立てではない。演劇でいう筋立ては、劇作家が劇場で狙いどおりの感情の反応を得られるように形を整えた物語である。関心を生み、保つために、劇作家は適当だと思う単純あるいは複雑な構成を物語に与え、その中に先を気にさせるもの、驚きをもたらすもの、頂点をなすものを見いだし、自分の目的に必要なところまで示す。筋立ては、劇場での条件のもとで劇作家の目的を果たすよう、配分と強調を加えた物語である。では、『バーバラ・フリーチー』の筋立てを物語と比べてみよう。',['バーバラ・フリーチー','バーバラ・フリーチー','バーバラ・フリーチー'])
cite(t,'fitch-frietchie-1900')
fig=[
 ('dt-c03-fitch-01',2381,2402,'第1幕。憎いヤンキーの手に落ちた町フレデリック。フリーチー家の玄関前に、通りに面して階段がある。その段に座った南部の娘たちの感傷的な話で、バーバラ・フリーチーが、腹を立てる家族や友人や恋人のジャック・ネグリーの目の前で、北軍の士官トランブル大尉といちゃついていることが分かる。短いやりとりのあと、バーバラはジャックをはねつける。激高したジャックが去り、夕闇の中に彼女は一人になる。兄のアーサー・フリーチーが傷を負い、家の角から忍び寄る。バーバラが彼を中へ入れ、まだ二人に声が届くうちに、トランブル大尉が彼女を訪ねてやってきて、隣家のネグリー大佐をたいそう怒らせる。北軍の恋人はバーバラを呼び、フリーチー家には反乱兵はいないと名誉にかけて誓い、北軍の捜索隊を立ち去らせる。彼女が感謝したことから二人の恋の場面になる。南北それぞれに寄せる二人の思いがぶつかり、場面は荒れ、最後に彼女は妻になると約束する。ところが婚約の言葉を交わすや、老ネグリー大佐にけしかけられて激怒したバーバラの父は北軍の男に、この家へ来ることと娘との結婚を許さないと告げる。二人を引き離す決め手になるのは、伝令が駆け込んできて、トランブル大尉の中隊は早朝ヘイガーズタウンへ発つと告げることだ。二階のバルコニーから身を乗り出し、バーバラは明日の正午にヘイガーズタウンの牧師館に行くと恋人に告げる。'),
 ('dt-c03-fitch-02',2404,2420,'第2幕。ヘイガーズタウン、ルーテル派の牧師館。バーバラと友人のスー・ロイスは胸を躍らせて現れ、牧師夫人のハンター夫人とともに、花婿と牧師が来るのを待つ。南軍が町へ押し寄せるという知らせが届き、トランブル大尉が部屋へ飛び込んでくる。激しい恋の場面が続き、バーバラの心が変わりつつあると分かる。恋人が胸のすぐそばに着けられるよう、古い北軍旗を贈るほどに。中隊に合流せよという命令で、バーバラとトランブルは別れる。大尉が家を出ると、南軍が通りをやってくる音がする。兄のアーサーが踏み込み、バーバラが抗議する中、トランブル大尉の中隊から脱走して怒りに燃える二人の狙撃兵を窓辺に立たせる。アーサーが用事に取りかかると、恋人をもっとも深く恨む脱走兵ゲルウェックスが、通りをやってくる彼を撃つ手柄を譲られたと、バーバラは知る。彼女も銃を手にする。窓の外からトランブル大尉の興奮した声が聞こえる。脱走兵はしっかり狙いをつけ、引き金に指をかける。そのときバーバラが背後から彼を撃つ。'),
 ('dt-c03-fitch-03',2422,2440,'第3幕。二日後。フリーチー家の玄関広間。南軍が町を奪い返した。バーバラは絶望し、父は得意になっている。父が娘に口をきくのは、北軍の士官とは結婚していないと娘が言ってからである。愛する人のことを教えてくれと懇願するが、父からはほとんど分からない。父がちょうど二階へ上がったとき、自ら撃った、傷を負い熱に浮かされる男を支えながら、アーサーが入ってくる。トランブル大尉だ。バーバラは自分の部屋へ連れていく。負傷者の名を聞いた父が、通りへ放り出せと命ずると、彼女はあらん限りの力をふりしぼって、手もとに置かせてくれと頼む。老人は折れ、南軍の捜索隊が家に踏み込むと、この家は南軍に忠実だと誓う。バーバラは、恋人の敵に砦を渡すまいと心に決め、階段の下に立つ。医者は大尉には絶対の安静が必要だと言い張った。物音が命取りになりうる。捜索隊を追い返すと、勝ったとわめきながら入ってきた正気でないジャック・ネグリーを静めるため、新たに力をふりしぼる。ジャックは自分と結婚しろと迫り、拳銃を手に、恋でも戦でも敵に当たる男の寝床まで、バーバラを押しのけて進もうとする。意志の力だけで彼を押さえたバーバラは、その脇を抜けて、恋人のいる部屋の扉へ駆け寄る。'),
 ('dt-c03-fitch-04',2442,2446,'第4幕、第1場。翌朝。バーバラの部屋。トランブル大尉は寝床に安らかに横たわる。バーバラが入ると、黒人の乳母マミー・ルーはまどろんでいる。二人は病人の息に耳を澄ます。聞こえず、死んでいることが分かる。半ば狂乱したバーバラは、血に染まった旗を胸からひったくる。場面が変わる。'),
 ('dt-c03-fitch-05',2448,2453,'第2場。家の前のバルコニー付きの玄関。ストーンウォール・ジャクソン率いる南軍の兵士たちを、大勢の群衆が迎える。バルコニーに北軍旗を掲げるバーバラを見つけると、群衆は石を投げ始め、誰か撃てとはやし立てる。クライド・フィッチが作った状況に合わせ、ホイッティアの詩の一節はいまやこうなる。'),
 ('dt-c03-fitch-06',2455,2456,'撃ちなさい！　私自身の命より大切な命を、あなたたちはもう奪った。撃ちなさい。お礼を言うわ！　でも、あなたたちの旗だけは傷つけないで！［19］'),
 ('dt-c03-fitch-07',2458,2460,'ジャクソン将軍は、撃った者は死刑にすると命じる。正気を失った求婚者ネグリーは通りから彼女を撃ち倒し、ネグリーの実の父が、刑を執行せよと命じる。'),
]
for i,a,b,j in fig:
 t=seg(i,a,b,j,['お礼','傷つけないで'] if i.endswith('06') else None)
 cite(t,'fitch-frietchie-1900')
d['groups'].append(dict(id='dt-c03-fitch-plot',kind='quotation',members=[dict(segment_id=x[0]) for x in fig],separator='\n'))


d['scope']['included'][0]['description_ja']='原書の標題・献辞・著者序文、第1章・第2章全文（原注19件）、第3章冒頭から「物語」と「筋立て」を区別するフィッチ作『バーバラ・フリーチー』の例全体まで。全体は初稿。'
d['scope']['known_gaps'][0]['description_ja']='第3章の続き（電子翻刻2462行、ウィリアム・アーチャーの題材探しから巻末）から未訳。第3章原注[1]～[19]は参照番号を保持、定義とリンクは章末で収録する。デュマ『ジョルジュ公妃』の採録英訳は利用根拠未確定。完稿後の全文見直しは未実施。'
d['provenance']['chapter_3_progress'].update(first_waiting_id='dt-c03-p14',next_source_line=2462,coverage_end_source_line=2460)

ranges={}
for s in d['segments']:
 if s['section_id']=='dt-c03':
  a=s['source_locations'][0]['line_start']; b=s['source_locations'][0]['line_end']
  for i in range(a,b+1):assert i not in ranges; ranges[i]=s['id']
assert not [(i,ls[i-1]) for i in range(2034,2461) if ls[i-1].strip() and i not in ranges]
class Dumper(yaml.SafeDumper):
 def ignore_aliases(self,data):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
def scalar(dr,s):return dr.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s and not any(l.endswith(' ') for l in s.splitlines()) else '"')
Dumper.add_representer(str,scalar)
rv=yaml.dump(d,Dumper=Dumper,allow_unicode=True,sort_keys=False,width=168).encode('utf-8')
assert yaml.safe_load(rv)==d and len(d['segments'])==385
sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')))
from translation_yaml import validate_document
err=validate_document(d,p.parent)
if err:raise ValueError(err)
assert p.read_bytes()==ob
tmp=p.with_suffix('.yaml.new');assert not tmp.exists();tmp.write_bytes(rv);tmp.replace(p)
print('Baker',len(d['segments']),'through line 2460; next 2462',sha256(rv).hexdigest())

