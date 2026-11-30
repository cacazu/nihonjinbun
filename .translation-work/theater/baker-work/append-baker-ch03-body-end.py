from pathlib import Path
from hashlib import sha256
from datetime import date,timedelta
import sys,re,yaml
work=Path(__file__).resolve().parent
p=work.parent/'drafts/baker/dramatic-technique-en-ja.yaml'
fixed=(work/'theater-drama-36580.source').read_bytes()
ls=fixed.decode('latin1').splitlines()
ob=p.read_bytes(); assert sha256(ob).hexdigest()=='179931991e854eac08d8abe64b392cb0495749e88087c3e17e0677cf744a13cb'
d=yaml.safe_load(ob); assert len(d['segments'])==393 and d['segments'][-1]['id']=='dt-c03-sharp-04'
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


seg('dt-c03-p18',2608,2615,'だから演劇は、同じ種類の感情を幾度も幾度も扱い続けなければならない。本当の新しさは、考え方、習慣、服装、言葉、環境のどれを取ってもはっきりその時代に属する男女に、その感情がどう働くかを見せるところから生まれる。古くからある根源の感情を彼らが表すとき、本当の新しさが生まれる。ふつう、いかにも劇的な事件や挿話によってではなく、そこにかかわる人物を通して、劇的なもののどこが新しいかを理解し、それを示せるのである。そう強く感じるから、ゴールズワージー氏は「人物こそ筋立てである」と断言する［26］。')
seg('dt-c03-p19',2617,2646,'人物も着想も扱い方も新鮮に思えるかぎり、観客は前に聞いた物語にすら心を引かれる。アイスキュロス、ソポクレス、エウリピデスの演劇を思い出してほしい。劇作家は、教育を受け、同時代の劇作家が繰り返し扱うのに親しむなかで身につけた神々の物語の知識を、観客と共有していた。その観衆が求めたのは新しい物語ではなかった。劇作家にとってほとんど定まった題材となっていた古い物語に、一人ひとり違った扱いを与えることから生まれる、新しい効果だった。少し意味は異なるが、エリザベス朝の観客にもこれは当てはまる。『ロミオとジュリエット』『リア王』、おそらく『タイタス・アンドロニカス』も、ひょっとすると『ジュリアス・シーザー』も、ロンドンの人々には人気が薄れかけていた芝居として知られていた。それをシェイクスピアが作り直したのである。ここでも観客をシェイクスピアに引き寄せたのは、物語を新しく作ることではなく、よりすぐれた人物描写、より豊かな詩、より繊細な技法によって扱い方を新しくしたことである。このような観客の態度は過去のものではない。今の観客が、次々と現れる人気のミュージカル・コメディーで、古い筋立ての材料を手品のように組み替えるのをどれほど楽しみ、出来上がったものに少しでも新しさがあれば喜ぶか、考えてみるがよい。『ペグ・オー・マイ・ハート』や『バンティは糸を引く』の人気を得たのは、物語だったのか。それとも人物描写や舞台となる場所、実に物語の扱い方に伴うもの一切だったのか。だから、新しさを求めるなら、新しい物語を何か考え出そうとするのではなく、着想、舞台となる場所、技法の用い方、とりわけ人物のうちに求めよ。人物をよく考えると、最初に想像に浮かんだ物語が作り直され、本当に新しいものになることが多い。『十二夜』の公爵、オリヴィア、ヴァイオラの物語には新鮮さがある。これはバーナビー・リッチの本［27］にあった、シェイクスピアが見いだした物語のおかげだろうか。それとも、物語から示唆を得た人物たちをシェイクスピアが描き、作り上げた人物の性格が、もとの物語に働きかけたおかげだろうか。きっと後のほうだ。',['ロミオとジュリエット','リア王','タイタス・アンドロニカス','ジュリアス・シーザー','ペグ・オー・マイ・ハート','バンティは糸を引く','十二夜'])
q='アリストテレスはずっと昔、悲劇の詩人が歴史の正確さをどこまで気にかける必要があるかを決めた。詩人がある出来事を用いるのは、それが実際に起こったからではない。起こったことにあまりに説得力があり、いまの目的にこれ以上説得力のある事情を作り出せないからである。'
t=seg('dt-c03-p20',2648,2674,'若い劇作家の間にもう一つよくある誤りは、現実にあったことは想像したことより劇の題材に向くと考えることだ。だが劇作家の心がけるべき、言い古された格言の一つに、「事実はしばしば小説より奇なり」とある。幾つかの出発点から選ぶとき、劇作志望者が試すべきなのは、「本当にあったことか」ではない。「観客は見たとたんに、あるいは私にできる扱い方によって、ありうることだと信じるだろうか」である。「'+q+'」［28］。草稿の戯曲を読む人なら、あるところがまったくありそうにないと指摘して、「いや、そこは認めてもらわなくては困る。友人のスミスに、ちょうどそのとおりのことがあったのだから」と憤然と言われることが何度もあるのを知っている。一方、シャイロックが肉一ポンドを取り立てること自体に無理があるからと、『ヴェニスの商人』を見ない人がいるだろうか。じつにありそうにないことではある。しかしシェイクスピアは、そのほかの点では実に人間らしい人物にこの要求をさせるので、私たちは受け入れる。題材は、事実だから、あるいは事実でないからといって捨てるものではない。どんな劇の題材も、観客が経験していそうな人間の事柄、観客の倫理観、想像力を念頭に置いて示さなければならない。どんな題材も劇作家には扱いうる。選んだ題材と長く格闘した末、もとが事実でも作り事でも、観客にありうると思わせることはできないと認めざるをえない時までは。もちろん事実は劇で大いに役立つ。しかし劇場の観客を納得させるには、観客が人生について知っていると思っていることに全面から逆らわないよう、劇作家が見せ方を工夫しなければならない。',['ヴェニスの商人'])
att(t,'it?\" \"','\"[28]',q,'ゴットホルト・エフライム・レッシング（アリストテレスについて）','Gotthold Ephraim Lessing','ベイカー原注[28]はボーン版『ハンブルク演劇論』279頁。')
cite(t,'lessing-zimmern-bohn-1890',279)
seg('dt-c03-p21',2676,2690,'また、劇場のことを何一つ知らない人は戯曲を書こうとすべきでない。ふつう上演は幕間を入れてどれほど続くか、たとえば二時間半から二時間四十五分だと分かるまで、いくつも芝居を見にいくべきである。一幕を上演するのに大体どれだけ時間がかかるか、手書きや印刷の一頁が上演時間にしてどれほどに当たるか、ふつうは大人数より少人数の配役のほうがよいこと、舞台は場所が限られ、ある効果は出すのが難しすぎるので避けたほうがよいこと。それが分かるまでである。これが劇場についてのふつうの常識というものだ。さもなければ、書いたものはまずその場で断られる。作者が劇場に足を運んだことがないか、運んだとしても何一つ注意して見なかったことが、原稿で分かるからである。次に引く言葉は、ほとんど作り話のようにも見える。しかし戯曲の原稿を読んできた私の経験は、それをすっかり裏づけている。')
t=seg('dt-c03-savage-excerpt',2692,2714,'ニューヨークの劇場支配人のもとに送られる原稿の中には、説明を読んでも本当だと思う人はほとんどいないだろうというほど、途方もなく奇妙なものが多い。私は幸い、このところ幾つかの劇場の事務所に郵送されてきた「戯曲」をまとめて目にする機会があった。そのうち十二本ほどが、それぞれ十五頁から二十頁ほどだった。舞台の説明やト書きも含めての長さである。こうした「芝居」を上演すれば、二時間十五分どころか、十分か十一分ほどで終わるだろう。九十人から百人の人物、九つから十四の違った場面を求める原稿が三本あった。八本は一つずつ九幕に分かれ、厚みからすると、中国の芝居のように何日も続いただろう。一本の「芝居」は西暦二二〇〇年を舞台とし、十二人の俳優で「新しい人類」を表し、全員、身長が少なくとも七フィート必要だった。しかもみな、登場も退場も飛行船ですることになっていた。私が調べた原稿のいくつかは、数人の俳優に割り当てられた力技が難しすぎて、演じるには怪力芸を職業にする人が要っただろう。数多くの「現代劇」には山ほどの口語表現と時代錯誤があり、ルイ十五世時代の状況と入り交じっていた。「あらゆる時代の恋」と題した原稿では、十二の違った幕があり、幕ごとに、体つきの違う九人の俳優を新たにそろえる必要があった。［29］')
cite(t,'bookman-1909-09')
d['groups'].append(dict(id='dt-c03-savage-quote',kind='quotation',members=[dict(segment_id=t['id'])],separator='\n'))
seg('dt-c03-p22',2716,2721,'私の経験でもっとも無邪気なト書きは、こういうものだった。「機関車や大聖堂などの萌芽が、なぜか壁から離れて、軽やかに楽しげに部屋の中を漂う」。不可能だろうか。天才的な舞台監督なら、ひょっとすると不可能ではない。だが、見知らぬ作者の劇の感覚を原稿から判断しようとしている劇場支配人に、この戯曲を薦める役に立ちそうか。まず無理である。')
q='思いつきがあるたび、サルドゥはすぐそれを書き留めた。書きつけは分類して綴じ込んだ。たとえば『テルミドール』の上演より何年も前から、いずれそういう芝居を書くことを考えていた。ファビエンヌの人物像がしだいに姿をとり、コクランに合わせ、後でラビュシエールを考え出した。フランス革命のその時期について読んだものは何もかも、その読書から思いついたこととともに、粗いメモにして書きとめた。その時代の版画、地図、刷り物、その他の資料を丹念に集めた。回想録や歴史書には書き込みを加えて索引を作り、参照先の索引を資料箱の綴り、つまりドシエにしまった。サルドゥが亡くなった時には、新旧のこうした綴りが何百もあった。古いものの中には、すでに戯曲になったものもあり、新しい方には将来の戯曲の素材でしかないものもあった。一つの戯曲の着想が頭の中でかなり形になったとき、筋立ての骨組みを書き出し、その綴りに加えた。そのままいつまで置かれるか分からない。『テルミドール』はこの形で二十年近く、『テオドラ』は十年置かれた。書きかけの戯曲にそろそろ時機が来たと思うと、サルドゥはその綴りを取り出し、資料を読み返し、またしまった。しばらく頭の中で発酵したあと、着想に突き動かされるようなら、場面の筋立てを書き出した。その後に、いよいよ戯曲そのものを書き始めたのである。'
t=seg('dt-c03-p23',2723,2762,'では劇作志望者が劇場についてふつうの常識を身につけ、出発点も得ているとして、そこからどう筋立てへ進むのか。第一に、時間を十分にかけ、急がないことだ。よい戯曲は一気に書かれる、という思い込みを、劇作を志す者は早く捨てよ。確かに書く作業だけなら、驚くほど短い期間でなされた例が多い。数週間、数日、時には数時間である。だが、たとえばシェリダンの『恋がたき』は実に短い時間で書き上げられたが、短時間で書いた例を見れば、どれも作者が材料を長い間考えあぐねていたか、書く時点では細かく考える必要がないほど材料をよく知っていたのである。『恋がたき』でシェリダンは、バースの飲泉場に集まる人々とそこでの噂話を、長年よく知っていたことを用いた。H・A・ジョーンズ氏は一度ならず言っている。「筋立ては長い間考え抜く。時には一年かかる。だがそれが決まれば、あとはただ書き出すだけで、たやすい」。サルドゥは実に多くの戯曲を書いた。しかも彼の劇は一見、思想の劇や、出来事より人物描写に頼る劇ほど、丹念な準備を要するものではない。しかし彼は、出発点から最終稿まで、どの段階でもひどく丹念に作業した。「'+q+'」［30］。',['恋がたき','恋がたき','テルミドール','テルミドール','テオドラ'])
att(t,'draft. "','\"[30]',q,'ジェローム・A・ハート','Jerome A. Hart','サルドゥに関する記述。ベイカー原注[30]の掲出順はそのままにするが、ハート書誌は次の原注[31]にあり、内容はそれに対応するとみられる。')
cite(t,'hart-sardou-1913',125)
seg('dt-c03-p24',2764,2772,'十七世紀後半、英国でもっとも多作な劇作家の一人だったジョン・ドライデンは、年に四本の戯曲を書く契約をした。その約束を果たすことはまったくできなかった。ずっと最近の劇作家にも、失敗を重ねることや、初めは成功しても次第に観客の心をつかめなくなったことを、戯曲を急いで書き上げてきたせいだと考えるべき者がいる。劇作家は誰でも、フランスの古いことわざをいつも心にとどめておくべきだ。「時間を惜しんで作ったものを、時は容赦しない」。時間、また時間、なおも時間。戯曲をうまく書くための第一の要素である。')
q='材料の核心に届かなくてはならない。順序とまとまりを考えなくてはならない。どの時点で行動が始まるべきか、はっきり見極めなくてはならない。観客の理解を助ける状況を見抜き、言わずにおくほうがよいことを知らなくてはならない。難しい場面や長い労苦にひるんではならない。はじめから終わりまで、豊かな想像力の助けがなくてはならない。'
t=seg('dt-c03-p25',2774,2785,'劇作家には、気まぐれに道をさまようことは許されない。すでに十八世紀に、ディドロは筋立てをうまく組む劇作家にどんな力が必要か、みごとに言い表した。「'+q+'」［31］。取捨選択、釣り合い、強調、動き。すべては明晰さに向かう。ディドロの言葉が示唆するように、題材から物語を経て筋立てへと戯曲を作り上げていくとき、劇作家が学ぶのはこれらのことである。')
att(t,'well. "','\"[31]',q,'ドニ・ディドロ','Denis Diderot','ベイカー本文が明示。原注[31]の書誌はハート。原注[30]にディドロの原著書誌があり、内容は逆に対応するように見える。')


d['scope']['included'][0]['description_ja']='原書の標題・献辞・著者序文、第1章・第2章全文（原注19件）、第3章本文全体。全体は初稿。'
d['scope']['known_gaps'][0]['description_ja']='第3章原注（電子翻刻2788行）から巻末まで未訳。第3章原注[1]～[31]は参照番号を保持、定義とリンクは別の保存点で収録する。デュマ『ジョルジュ公妃』の採録英訳は利用根拠未確定。完稿後の全文見直しは未実施。'
d['provenance']['chapter_3_progress'].update(first_waiting_id='dt-c03-notes-heading',next_source_line=2788,coverage_end_source_line=2785)

ranges={}
for s in d['segments']:
 if s['section_id']=='dt-c03':
  a=s['source_locations'][0]['line_start']; b=s['source_locations'][0]['line_end']
  for i in range(a,b+1):assert i not in ranges; ranges[i]=s['id']
assert not [(i,ls[i-1]) for i in range(2034,2786) if ls[i-1].strip() and i not in ranges]
class Dumper(yaml.SafeDumper):
 def ignore_aliases(self,data):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
def scalar(dr,s):return dr.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s and not any(l.endswith(' ') for l in s.splitlines()) else '"')
Dumper.add_representer(str,scalar)
rv=yaml.dump(d,Dumper=Dumper,allow_unicode=True,sort_keys=False,width=168).encode('utf-8')
assert yaml.safe_load(rv)==d and len(d['segments'])==402
sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')))
from translation_yaml import validate_document
err=validate_document(d,p.parent)
if err:raise ValueError(err)
assert p.read_bytes()==ob
tmp=p.with_suffix('.yaml.new');assert not tmp.exists();tmp.write_bytes(rv);tmp.replace(p)
print('Baker',len(d['segments']),'through line 2785; next 2788',sha256(rv).hexdigest())

