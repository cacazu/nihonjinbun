from pathlib import Path
from hashlib import sha256
from datetime import date,timedelta
import sys,re,yaml
work=Path(__file__).resolve().parent
p=work.parent/'drafts/baker/dramatic-technique-en-ja.yaml'
fixed=(work/'theater-drama-36580.source').read_bytes()
ls=fixed.decode('latin1').splitlines()
ob=p.read_bytes(); assert sha256(ob).hexdigest()=='5b27ac1c7d8887488103485632574af8f93ae0300370ff02f79d0cb5df7dee03'
d=yaml.safe_load(ob); assert len(d['segments'])==768 and d['segments'][-1]['id']=='dt-c05-p26'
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
compare('houghton-hindle-wakes-1912','Hindle Wakes: A Play in Three Acts','en','https://archive.org/details/hindlewakesplayi00houg','スタンリー・ホートン、ロンドン/ボストン刊。序文の舞台装置に関する注。第5章原注[18]。','劇作家（1881–1913）と早期刊本の保護期間は日米とも満了。')
compare('labiche-petits-oiseaux-calman','Les Petits Oiseaux','fr','https://fr.wikisource.org/wiki/Les_Petits_Oiseaux_(Labiche)','ウジェーヌ・ラビッシュとアルフレッド・ドラクール共作。比較はカルマン＝レヴィ1898年刊『戯曲全集』第2巻179–294頁（ベイカー原注[19]は第1巻と記す）。','フランス語原作の保護期間は日米とも満了。フランス語の人名を保つベイカー所収英語は、ゴールドフィンチ等に改名したグランディの脚色とは異なり、訳出者は未確認。','https://ellenterryarchive.essex.ac.uk/7806')
compare('lillo-barnwell-ward-1906','The London Merchant; or, The History of George Barnwell','en','https://archive.org/details/londonmerchantor00lilluoft','ジョージ・リロ、A・W・ウォード編、D. C. Heath、1906年、Belles-Lettres叢書。第5章原注[10]・[20]。','初出1731年の戯曲と、1906年校訂版の保護期間は日米とも満了。')
ch('p27',5013,5029,'一方、近ごろの劇作家は、使いうる装置を最小限にすることを、やや行きすぎてやってきた。ひと幕のなかの装置の変更には、いつでも理由がいる。しかしわずかに費用を足せば、目に楽しい変化と、劇作家に役立つ場所の変更が得られるときに、三幕から五幕の劇を一組や二組へ押し込めるのは望ましくない。最近は、装置が一組だけの芝居には、私たちの観客が飽きてきた気配がある。とくに、必要に迫られたのではなく、ただ腕前でそこに押し込めたのだろうと思うときはそうだ。確かに、新しい一群の劇作家は、ひと幕の途中でさえ、場を替えることを自分に許している。ゴールズワージーの『銀の箱』［17］の第2幕は、第1場が「マーサー街のジョーンズ一家の下宿」で、第2場は「バースウィック家の食堂」である。スタンリー・ホートンの『ヒンドルの祭り』［18］では第1幕第1場が「ホーソーン家の台所」、第2場は「ジェフコート家の朝食室」である。作家は巻頭の各場の説明に、装置の変更すべてにつきまとう危険、すなわち芝居が現実に見える感覚を壊す待ち時間のことを匂わせる、次のことばを添えた。',['銀の箱','ヒンドルの祭り','ホーソーン','ジェフコート'])
t=ch('houghton-set-note',5031,5034,'注。第1幕第1場の装置は、ジェフコート家の部屋と対照をなす、ごく小さなものにすること。第1幕第1場から第2場へすばやく替えやすいよう、片方の装置の中にもう片方を組んでもよい。',form='stage_direction')
whole(t,'スタンリー・ホートン','Stanley Houghton','『ヒンドルの祭り』の開幕前の舞台指示。ベイカー第5章原注[18]。')
cite(t,'houghton-hindle-wakes-1912')
ch('p28',5036,5040,'何から何まで考えると、すでに述べたことをくり返すのがおそらく一番よい。幕の途中で場を替えるのは、どうしても必要なときだけが望ましい。だが幕ごとに場を替えるのは、現実らしさ、費用、あるいは装置を組むのにかかりすぎる時間が許さない場合を除き、望ましい。')
ch('p29',5042,5050,'しきりにくり返す「場」という語は、正確にはどういう意味なのか。今日の英語圏の演劇用語では、また世界でもますます、「装置の変更」を意味する。ある装置の変更から次の変更までに起きることすべてが、一つの場をなす。ラテン語から来たフランスの用法では、ごく近ごろまで、召使いや従者よりも重要な人物が登場するか退場すると、そのたびに場を区切った。たとえばラビッシュの『小鳥たち』、英語では『一つの眼鏡』として知られた芝居の第1幕では、始めから終わりまで装置が変わらないが、連続する四つの場は次のようになっている。',['小鳥たち','一つの眼鏡'])
rows=[["labiche",5052,5052,"第4場　ブランディネ、アンリエット、レオンス、続いてジョゼフ［召使い］。","stage_direction"],[None,5054,5054,"短いせりふが十四ほど続き、そのあとに、",None],["labiche",5056,5056,"（一同が出ていきかけると、チビュルスが現れる。）","stage_direction"],["labiche",5058,5058,"第5場　同じ人々、チビュルス","stage_direction"],[None,5060,5060,"短いせりふが十一ある場のあと、",None],["labiche",5062,5062,"（ブランディネはレオンスと左手へ移る。）","stage_direction"],["labiche",5064,5064,"第6場　アンリエット、チビュルス","stage_direction"],["labiche",5066,5068,"（チビュルスが入ったあと座って手仕事を再開したアンリエットは、ブランディネの退場と同時に立ち上がり、手仕事をたたむ。）","stage_direction"],["labiche",5070,5072,"チビュルス（ためらいがちに近づいて）　おばさま、もう手をお止めに？　……もうできましたか？\\n（アンリエットは彼に冷ややかに一礼し、右手へ退場。）","dialogue"],["labiche",5074,5074,"第7場　チビュルス、続いてフランソワ［19］","stage_direction"]]
for k,(author,a,b,j,sk) in enumerate(rows,1):
 s=ch(f'petits-oiseaux-{k:02}',a,b,j.replace('\\n','\n'),form=sk,multiline=('\\n' in j))
 if author is None:continue
 w='ラビッシュとドラクールの『小鳥たち』第1幕。グランディの英語脚色と同一視せず、ベイカー掲載の英文と照合。原注[19]。'
 if a in (5052,5074):
  ss,je=('[a servant]','［召使い］') if a==5052 else ('[19]','［19］')
  whole(s,'ウジェーヌ・ラビッシュ／アルフレッド・ドラクール','Eugène Labiche / Alfred Delacour',w,ss,je)
 else:whole(s,'ウジェーヌ・ラビッシュ／アルフレッド・ドラクール','Eugène Labiche / Alfred Delacour',w)
 cite(s,'labiche-petits-oiseaux-calman')
ch('p30',5076,5078,'このフランス風の「場」の用法を理屈どおり押し進め、召使いの出入りでさえ場を作るとどうなるか。『ジョージ・バーンウェル』第4幕の次のくだりで分かる。',['ジョージ・バーンウェル'])
for k,(a,b,j,sk) in enumerate([[5080,5080,"第5場　前の人々に、召使いが加わる。","stage_direction"],[5082,5084,"サログッド　馬丁に一番速い馬へ鞍を置かせ、すぐに飛び出せるよう支度をさせなさい！　命にかかわる用件だから、ぐずぐずさせるな。（召使い退場。）","dialogue"],[5086,5086,"第6場　サログッド、トゥルーマン、ルーシー","stage_direction"],[5088,5091,"サログッド　この際のあなたの振る舞いは、しかるべく褒める暇もないが、もう少し力を借りなくてはならない。戻って、私が行くまで、あのミルウッドの様子を見ていてくれ。どこへ行くかは聞いたから、すぐあとを追おう。（ルーシー退場。）","dialogue"],[5093,5093,"第7場　サログッド、トゥルーマン","stage_direction"],[5095,5096,"サログッド　トゥルーマン、こんなとききみは、じっとしてはいないだろう。（退場。）","dialogue"],[5098,5098,"第8場","stage_direction"],[5100,5101,"トゥルーマン　友でなければ、私の苦しみは分かるまい。（退場。）［20］","dialogue"]],1):
 s=ch(f'lillo-barnwell-{k:02}',a,b,j,form=sk)
 ev='ジョージ・リロ『ジョージ・バーンウェル』第4幕、ウォード1906年版。ベイカー原注[20]。'
 if a==5100:whole(s,'ジョージ・リロ','George Lillo',ev,'[20]','［20］')
 else:whole(s,'ジョージ・リロ','George Lillo',ev)
 cite(s,'lillo-barnwell-ward-1906')
ch('p31',5103,5112,'むろんフランス風に場を区切るのは、劇作家が書くときと、読者が読むときの便宜のためであって、俳優や観客のためではない。かつてはイングランドの作家たちもいくらかまねたが、今ではたいていの舞台が採らない。フランスの劇作家たちも離れつつある。しかし、このフランスでの用法の記憶は、まだ日常語に影響する。一幕のうち二人以上が舞台にいる部分について話すと、装置が替わってから入ったかどうかにかかわらず、私たちはすぐその人たちの「場」といいがちである。「場」を「装置」に対応させるなら、古いフランスの「場」に当たるものは自分たちの演劇でも別の語で呼ばなければならないのは明らかだ。',['場','装置','場'])
ch('p32',5114,5140,'材料を幕に分け、各幕のなかで配分するのをむずかしくするのは、どうしても必要な装置の変更だけではない。時間も多くの問題を起こす。それは幕の途中でも、幕と幕のあいだでも、また芝居の始まりにも難題になりうる。『フォースタス博士』の最後の独白（35頁）では、三十行ほどのあいだに一時間たったことになっている。エリザベス朝の観客なら、こういう場合、劇作家に進んで手を貸した。ところが今の私たちは時間の間隔をとてもよく意識するので、見せかけと本当の時間との差がはっきり出すぎないよう、舞台の時計はおよそどれも、いまだけ故障中である［21］。小説家は数行で、かなり長いあいだの多くの出来事を語る。あるいは「こうしてとりとめもなく話すうち、まる一時間がたった」と書く。私たちは、それだけ時間がたったことを疑わない。だが舞台で、話し好きの一人が相手に「行かなくちゃ。少しだけ立ち寄るつもりが、一時間もしゃべってしまった」といえば、二人が十分も話していないとよく分かる観客は、あざ笑いかねない。すでに指摘されたとおり［22］、この時間の難しさのせいで、スティーヴンソンの『マレトロワ卿の扉』を申し分なく劇にすることは、ほとんど不可能になった。素早く進む単純な物語は一幕の形を求める。しかし感情に起きるある大きな変化は、強い感情が十時間から十二時間続いた後に起きたといえば十分納得できるのに、二十分から一時間の後に起きるのを目の当たりにすれば、納得できなくなる。中心の状況は使える。ただ、舞台で成功させるには、感情の大きな変化を目の当たりにしても納得できるよう、物語を語り直す必要がある。ここで板挟みになる。時間の経過は、一幕より三幕か四幕で容易に扱える。ところが『マレトロワ卿の扉』を三幕か四幕に作り直すとすぐ、内容をあまりに水増しする必要が出て、原作の価値をほとんどすべて失う。',['フォースタス博士','マレトロワ卿の扉','マレトロワ卿の扉'])
ch('p33',5142,5148,'現実にはその場の出来事と同じ時間内には経過しえないだけの時間を、舞台で表さなくてはならないとき、劇作家は、（a）感情が複雑で人を引きつける長い場を使って、観客を催眠術にかけるように、必要な時間がたったと思わせるか、（b）感情がすばやく変わることを説明できる、十分な動機を見つけるか、（c）その人物を一人なり何人かなり舞台から退場させ、時間の空白を埋める「時間をつなぐ場」を書かなくてはならない。',['a','b','c'])
ch('p34',5150,5165,'強く心を揺さぶられる経験に導かれた観客は、過ぎる時間を正確には意識しない。引き込まれるだけでなく、ある程度長く続く経験にすれば、無理のないかぎり、どれだけ時間がたったと暗示しても、あるいは言い切ってもよい。フォースタスの恐ろしい苦しみは聴き手をとらえ、せりふにかかる時間を忘れさせる。少なくとも、不運にも実際の時刻を強調する箇所、「ああ、半時が過ぎた、じきに全部過ぎてしまう」「時計が十二時を打つ」がなければ、そうなるだろう。『ハムレット』の第4幕は、ハムレットがイングランド行きで不在のあいだに起こる。そこに心を強く揺さぶる出来事が数多くあるため、実際には舞台に現れたときから半時間しかたっていないのに、長く不在だったと観客は受け入れやすくなる。時間を埋めるこうした部分は、むろん一場面の一部分でも、一場面全部でも、ひと幕全部でもよい。たいがい、現実に必要な時間と舞台の行動の時間とは、とうてい重なり合わない。時間がたったと観客に感じさせ、時間の錯覚を起こすのが、劇作家の仕事である。',['フォースタス','ハムレット'])
ch('p35',5167,5169,'時間の難しさに対処する第二の方法は、人物や事情が大きく変わるとき、舞台で見るほどすばやく変わってもよいと納得させる動機を見つけることだ。これは次の章で扱うのが一番よい。')
d['scope']['included'][0]['description_ja']='標題・献辞・著者序文、第1～4章本文・原注全92件、第5章の「場」の語義、装置転換および劇中時間の錯覚（電子翻刻5169行）まで初稿収録。'
d['scope']['known_gaps'][0]['description_ja']='第5章の続き（電子翻刻5171行、「時間をつなぐ場」の例）以降と索引は未収録。第5章原注[1]～[22]は呼出しを保持し、定義とリンクは章末収録予定。所収英訳者と複数の編集者の関わる所収引用の利用根拠は調査中。完稿後の全文対照、扉・反復飾り・図案・索引の照合は未実施。'

ranges={}
for s in d['segments']:
 if s['section_id'] =='dt-c05':
  a=s['source_locations'][0]['line_start']; b=s['source_locations'][0]['line_end']
  for i in range(a,b+1):assert i not in ranges; ranges[i]=s['id']
assert not [(i,ls[i-1]) for i in range(4575,5170) if ls[i-1].strip() and i not in ranges]
class Dumper(yaml.SafeDumper):
 def ignore_aliases(self,data):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
def scalar(dr,s):return dr.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s and not any(l.endswith(' ') for l in s.splitlines()) else '"')
Dumper.add_representer(str,scalar)
rv=yaml.dump(d,Dumper=Dumper,allow_unicode=True,sort_keys=False,width=168).encode('utf-8')
assert yaml.safe_load(rv)==d and len(d['segments'])==796
sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')))
from translation_yaml import validate_document
err=validate_document(d,p.parent)
if err:raise ValueError(err)
assert p.read_bytes()==ob
tmp=p.with_suffix('.yaml.new');assert not tmp.exists();tmp.write_bytes(rv);tmp.replace(p)
print('Baker',len(d['segments']),'through line 5169; next 5171',sha256(rv).hexdigest())












