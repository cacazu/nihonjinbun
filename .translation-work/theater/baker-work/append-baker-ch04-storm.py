from pathlib import Path
from hashlib import sha256
from datetime import date,timedelta
import sys,re,yaml
work=Path(__file__).resolve().parent
p=work.parent/'drafts/baker/dramatic-technique-en-ja.yaml'
fixed=(work/'theater-drama-36580.source').read_bytes()
ls=fixed.decode('latin1').splitlines()
ob=p.read_bytes(); assert sha256(ob).hexdigest()=='27cb43d317834d2f6840d8b9a0e57a619df74ad2de4db8fa488834f3b32a90e6'
d=yaml.safe_load(ob); assert len(d['segments'])==528 and d['segments'][-1]['id']=='dt-c04-oberle-2-43'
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
compare('middleton-mermaid-1887','Thomas Middleton: The Changeling','en','https://archive.org/details/thomasmiddleton02swingoog','ハヴロック・エリス編、マーメイド叢書（1887年ロンドン版を参照、原注はChas. Scribner’s Sons版）。','トマス・ミドルトンとウィリアム・ローリーの共作。ベイカーはミドルトンのみを本文に挙げる。両作者と1887年版編者（1859–1939）の保護期間は日米で満了。','https://ci.nii.ac.jp/ncid/BA29064326')
compare('ostrovsky-durand-greville-1889','Chefs-d’œuvres dramatiques de A. N. Ostrovsky : L’Orage','fr','https://catalogue.bnf.fr/affiner.do?index=AUT3&numNotice=12221581&triResultParPage=14','E・デュラン＝グレヴィル仏訳、E. Plon, Nourrit et Cie、パリ1889年。ベイカー第4章原注[20]。','露語原作・1889年仏訳とは別に、ベイカー所収英語の訳出者・他媒体既刊の有無は調査中。','https://www.persee.fr/doc/russe_1161-0557_2021_num_56_1_3066')
compare('deloney-gentle-craft-lange-1903','The Gentle Craft','en','https://archive.org/details/gentlecraft00delorich','Thomas Deloney。A・F・ランゲ編、Mayer & Müller、ベルリン1903年。','近世原作、および1903年校訂版は保護期間満了。第4章原注[24]が参照するノンフィクションの書誌。')
compare('dekker-shoemakers-holiday-mermaid','Thomas Dekker: The Shoemaker’s Holiday','en','https://www.gutenberg.org/ebooks/45357','アーネスト・リース編、マーメイド叢書ロンドン版（原注はChas. Scribner’s Sons版）。','劇はエリザベス朝の作品。ここではベイカーの材料取捨の説明を訳し、電子版本文を転載しない。')
seg('dt-c04-p15',3374,3379,'トマス・ミドルトンの『取り替え子』の第1場の初め、ベアトリスは、デ・フローレスを生理的に嫌悪していることを、はっきりと、しかも一度ならず口にする。だがミドルトンは、事情を示す行動が劇で持つ力をよく知っていた。そこで、場面の終わりをこう扱った。ベアトリスが部屋を出ようと振り向き、すぐそばにデ・フローレスがいるのを見てはっとする。',['取り替え子'])
midd=[
(3381,3381,'ベアトリス（傍白）　まだいたの、この蛇は？（手袋を落とす。）',None),
(3383,3385,'ヴェルマンデロ　おい娘、手袋が落ちたぞ。\n待て、待て！　デ・フローレス、ちょっと手を貸せ。\n（ヴェルマンデロ、アルセメロ、召使い退場。）',None),
(3387,3387,'デ・フローレス　お嬢さま、どうぞ。（手袋を差し出す。）',None),
(3389,3394,'ベアトリス　出しゃばりの親切なんか、まっぴら！\n誰が拾ってくれと言ったの？　もうどちらも私の手にはめないわ。\nほら！　あれの道連れに、こちらも捨てるわ。\n（もう片方の手袋を外して投げ捨てる。）\n持っていきなさい。自分の皮でも脱がせばいい。\n（ディアファンタ、召使いたちとともに退場。）',None),
(3396,3399,'デ・フローレス　こりゃまた、ありがたい贈り物だ！　あの方は\n俺が指をこの手袋に通すくらいなら、俺の皮をなめして\n舞踏靴に仕立て、履くほうが\nよっぽどお望みだろうさ。［19］','verse')]
for n,(a,b,j,form) in enumerate(midd,1):
 t=seg(f'dt-c04-changeling-{n:02}',a,b,j,form=form,multiline=('\n' in j))
 whole(t,'トマス・ミドルトン／ウィリアム・ローリー','Thomas Middleton / William Rowley','共作『取り替え子』第1幕第1場。本文はミドルトンのみを挙げる。原注[19]マーメイド叢書。')
 cite(t,'middleton-mermaid-1887')
seg('dt-c04-p16',3401,3406,'ここで作者は、感情のこもった行動で嫌悪をはっきり示すので、私たちはその女自身に強い共感を抱くか、または強い反感を抱く。だから劇でいう事情を示す行動は、着想や人物像を伝えるだけではない。劇中人物の感情を映し出すか、見る人のうちにその感情を生むものでなければならない。')
seg('dt-c04-p17',3408,3422,'事情を示す行動と劇的状況は、どう関係するのか。前者は後者の本質である。劇的な一くだりでは、一人ないし何人かが、見る人のうちに応える感情を呼び起こすほど心を動かされる。その土台にあるのが、一人ひとり、あるいは全員で事情を示す行動だ。『取り替え子』の手袋の出来事には、ベアトリスとデ・フローレスの両方がかかわる。彼が手を触れた手袋から身を引くとき、彼女は行動で気持ちを示す。彼は彼女が拒んだ手袋に口づけし、いとおしそうに撫でることで気持ちを示す。二人の行動がそろって手袋をめぐる劇的な一くだりをなし、それが今度は、この芝居の第1幕第1場の一部をなす。戯曲、幕、場、劇的な一くだり、事情を示す行動、という区分である。一つのくだりを展開して一場にすることがあるように、また一場だけで一幕になることもあるように、事情を示すただ一つの行動が劇的な一くだりになる場合もある。オストロフスキーの『雷雨』第2幕の終わりがその例である。',['取り替え子','雷雨'])
seg('dt-c04-p18',3424,3429,'いま出ていったワルワーラが、生垣の木戸の鍵をカテリーナの手に握らせた。ワルワーラは母に無断でこれを取ってきた。母はカテリーナにとっては姑である。出ていくとき、カテリーナの恋人ボリスに会ったら木戸まで来るように言っておく、とワルワーラは言った。カテリーナは恐ろしくなって、はじめ鍵を受け取るまいとする。だがワルワーラは、どうしても置いていくと言って聞かない。')
t=seg('dt-c04-storm-01',3431,3464,'カテリーナ（一人で、手に鍵を持って）　ああ、あの子は何をする気なの？　あの子にできないことなんてあるのかしら。ああ、どうかしてる、ええ、どうかしてる。これで私は身を滅ぼす。間違いないわ！　この鍵は捨てなくちゃ。遠くへ、誰にも見つからないように川へ捨てなくちゃ。炭火みたいに手が焼ける。（思いに沈んで）私みたいな者は、こうして身を滅ぼすのね。人に縛られて暮らすなんて、誰にとっても楽しいことじゃない。どれだけいろんな考えが頭に浮かぶことか。ほかの人なら、私に起きたことに大喜びして、まっしぐらに飛び込むでしょう。どうして、よく考えもせず、わけもなく、そんなことができるの？　不幸はあっという間に来て、あとは残りの生涯ずっと、泣いて、思い悩み、人に縛られる暮らしはなおさら苦くなる。（沈黙）なんて苦いの、人に縛られる暮らしは！　ああ、なんて苦いの！　それで苦しまない人なんているかしら？　私たち女は、ほかの誰より苦しむの。こうして今も自分の心とむだに闘って、光ひとすじ見えない。これからも見えないでしょう。先へ行くほどつらくなる。なのに、そのうえまた一つ、罪を背負い込もうとしている。（しばらく思いに沈む）お義母さえいなかったら。あの人が私を打ちのめした。私がこの家を憎むようにしたのは、あの人よ。壁まで憎い。（物思いに沈んで鍵を見つめる）捨てるべきかしら？　もちろん捨てるべきだわ。どうして私の手に入ったの？　私を誘い出して身を滅ぼさせるため。（耳をすます）誰か来る！　気が遠くなりそう。（鍵をポケットに入れる）いいえ、誰もいない。どうしてあんなにおびえたの？　鍵を隠したわ。いいわ、これで決まりね。運命がそう望んでいるんだわ。それに、ただ一度、遠くからあの人を見るだけなら、どんな罪になるの？　たとえ少し言葉を交わしても、どんな悪いことがあるというの？　でも夫は……そう、いけないとはあの人自身が言わなかったわ！　こんな機会は、もう一生ないかもしれない。そうしたら泣いて、自分にこう言うのよ。「あの人に会える機会があったのに、何もできなかった」って。何を言っているんだろう。どうして自分に嘘をつくの？　たとえ死ぬことになっても、あの人に会うわ。ここで誰をだますつもりなの？　鍵を捨てる？　いいえ、どんなことがあっても。持っているわ。何が起ころうと、ボリスに会う。ああ、早く夜になってくれたら！')
whole(t,'アレクサンドル・オストロフスキー','Alexander Ostrovsky','『雷雨』第2幕終端。原注[20]はデュラン＝グレヴィルの仏語版。ベイカー所収英訳の訳者は原注で明記されない。')
cite(t,'ostrovsky-durand-greville-1889')
t=seg('dt-c04-storm-02',3466,3466,'（幕。）［20］',['幕。'])
whole(t,'アレクサンドル・オストロフスキー','Alexander Ostrovsky','同じ第2幕末のト書き。')
cite(t,'ostrovsky-durand-greville-1889')
seg('dt-c04-p19',3468,3496,'相当経験を積んだ劇作家でさえ、頭に劇の材料がいっぱいあるのに、筋立てが行き詰まることがある。思い描く目的を使って、材料をふるいにかけていないのだ。そうすれば、舞台の細部、人物描写の一部や人物そのもの、場面の一部や全部、それ自体よくても本題に結びつくとは限らない数々の着想は落ちる。近代写実劇の多くは、舞台の細部や人物、さらにさほど要らない場面を盛り込みすぎている。近ごろのブルターニュの暮らしを描いたある芝居では、洞窟の舞台で、船首に付ける像がひときわ目立っていた。この目を引く細部を見落としても、せりふが念を押す。ところが船首像は物語やその展開に何の関係もなく、この像の添える独特の色合いのためにも、とくに必要ではなかった。それなら取り除くべきだったのである。不要な人物を出すことほどよくある過ちはない。グレゴリー夫人は自分の版の『救貧院の病室』を書くとき、賢明にも寮母と門番、それに二人を除くすべての入所者を削った。三人で演じる夫人の芝居は傑作になっている。五人の俳優に舞台裏からの声まで加わる、ハイド博士のゲール語版はそうではない。スペイン語から翻案したある一幕物には、十二人ほどかそれ以上の個別の役と、少なくとも四十人の群衆が出た。結局、小さな舞台で、個別の役の数を半分に、群衆を二十人以下に削っても筋立ては存分に生きた。人違いを扱ったある愉快な芝居には、主人公の娘のおばが、若いころの知り合いから求婚される、すてきな場面があった。その場面で劇作家は、見事な人物描写を通じて、多くの中年女性が結婚をどう考えるかを描き出した。しかし場面全体は、主人公の物語と少しも関係しなかった。だから結局削られた。劇の着想をふるいにかけなければならないことは、75頁の、一見建築事務所の図面引きが題材に見えた芝居で示したとおりである。',['救貧院の病室'])
seg('dt-c04-p20',3498,3511,'場面やひとくだりのせりふ、その他の細部がすっかり人物にふさわしくても、常に残せるとは限らない。細部や一くだりを入れるには人物にふさわしくなければならないが、残すには戯曲の目的そのものに必要でなければならない。劇作家にとって、時間がすべてに限りを設ける。二時間半たてば必ず終幕が迫る。これが劇作家の頭上に垂れる「ダモクレスの剣」である。芝居において「何の足しにもならないものは、ないより始末が悪い」と思い出させる。代わりに入れていれば効果を上げたかもしれないものを閉め出すからだ。テニスンの『ベケット』には、大司教が物乞いたちの足を洗う、すぐれた場面がある［21］。当時の習わしとベケットの人柄の一面を示すが、戯曲の中心の目的に欠かせないものは含まれていなかった。そこで、上演のために縮めなければならないため、サー・ヘンリー・アーヴィングは場面をそっくり削った。',['ベケット'])
seg('dt-c04-p21',3513,3526,'こうした時間の制限があるので、劇作家は、ほかの点では同じ価値の二つのくだりから選ぶとき、短い尺でより多くを成し遂げるほうを選ぶか、できれば双方の望ましい部分を合わせることになる。テニスンの『ベケット』では、第2幕第1場と第3幕第1場が、どちらもロザマンドの東屋で起こる。両方ともヘンリーとロザマンドがおもに話す。テニスンはそのあいだにモンミライユの「両王の会見」を置いたが、二つの場の前後でさして時はたっていない。そのため、短くする必要に迫られたとき、アーヴィングが大胆に削って二つの場を一つにし、自分の上演版の第2幕にしたのは、自然なことだった。時間を省いただけでなく、効果にもまとまりをもたらした。同じように、第2幕第2場「両王の会見」と第3幕第3場「フレトヴァル、裏切者の野」の肝心な部分をまとめ、自分の版の第3幕第1場にした。',['ベケット'])
seg('dt-c04-p22',3528,3531,'雑然とした芝居は、例外なく悪い芝居である。舞台や人物描写や着想の細部、さらには人物や場面を丸ごと、本当は要らないのに入れると、とかく雑然とする。目的をはっきり頭に置いて取捨選択することが、そこから抜け出す道である。')
q='五幕物の芝居の大まかな構想をまとめました。お聞きになればお喜びと思います。お気に召すとよいのですが。題材にはリシュリューを取りました。ほかにこれほど独創的で効果的なものが見つからなかったので、以前お知らせした物語をいくらか使っていますが、簡明にし、一続きにしました。リシュリューを演じるのはあなたです。だからリシュリューは明るい中心の天体で、ほかの者がそのまわりを衛星のように回る。大がかりな歴史喜劇という構想で書きました。あの時代の情熱と事件、陰謀と野心とを、身近な角度から、一枚の目を引く絵に凝縮しようと努めました。'
t=seg('dt-c04-p23',3533,3552,'だが書き手が劇のくだりをどれほど丹念に選び、その一つずつが主題に関係し、人物にもすっかりふさわしい、事情を示す行動を一つないし幾つか持っていたとしても、物語が足りないことはある。でたらめに進めては、人の興味を呼び覚まし、つなぎとめることはできない。中心の着想は、初め、中ほど、終わりとつながりができるよう順をつけ、興味が次第に高まって前へ進むように強調した、劇的なくだりの中に現れなければならない。行動に統一がなければ、よい物語はできない。ブルワー＝リットンはマクレディに、マリヤックの芝居のつもりで考え始めて、リシュリューこそが中心だと気づいたと書いた。結果として簡明に、統一が取れたと言っているのに注目してほしい。「'+q+'」［22］。',['あなた'])
att(t,'resulting: "','"[22]',q,'エドワード・ブルワー＝リットン','Edward Bulwer-Lytton','マクレディ宛書簡。第4章原注[22]。')
cite(t,'lytton-macready-letters-1911',38)
t=seg('dt-c04-p24',3554,3585,'トマス・デッカーは『靴屋の休日』［23］の材料を、トマス・デロニーの小冊子『靴職のこころよく気高い歴史』［24］に見つけた。締まりのないこの冊子は、靴屋の名誉を高めるはずの三つの話を、一冊にまとめようとしたものだ。ヒュー王子がウィニフレッドを愛する話。クリスピンとクリスピニアヌスの話で、後者がフランスの戦で武功を挙げるもの。最後が、靴屋の親方からロンドン市長にまで上ったサイモン・エアーと妻、徒弟たちの話である。この冊子で明らかにデッカーを引きつけたのは、三番目の話だった。リーデンホール界隈の靴屋を知っていたので、そこに十分な写実味を与えられると分かったからだ。残念ながら、サイモン・エアーの話は楽しい人物には事欠かないが、事件の変化に乏しい。今なら劇作家は、靴屋仲間の描写だけで、ほとんど芝居を持たせられるかもしれない。しかしエリザベス朝の観客は、変化に富む行動が織りなす、入り組んだ物語を求めた。クリスピンとクリスピニアヌスの話には、デッカーにとって申し分ないロマンスの材料がある。ところが一方はロマン風に、他方は写実的に扱う必要があるため、比較的近い時代に実在したエアーの話に編み込むのはむずかしい。行き詰まりである。ところがデッカーは、王女に恋をして、王女を妻にするため靴屋に身をやつしたクリスピンのことを考えながら、1588年の戦争と、それに巻き込まれたユグノー派へのイングランドの同情を思い出した。そこでクリスピンを、その時代の青年レイシーに変えた。レイシーは王子ではない。リンカン伯爵の親類で、どこか頼りない若者であり、市長の娘ローズに恋をしている。ロンドンの部隊の「総隊長」としての務めを果たし、フランスの戦場に赴けば、娘を失うと恐れる。そこで自分の代わりにアスキューを送り、エアーのところの靴屋の徒弟に身をやつして、ロンドンに残る。入り組んだ筋を持つ写実劇を作るという目的があったので、デッカーは材料の形を変えることができ、『田舎から来た青年』の場合と同じく、二つの話を一つにした。一見両立しないロマンスと写実という材料に、まとまりが現れたのだ。',['靴屋の休日','靴職のこころよく気高い歴史','田舎から来た青年'])
cite(t,'deloney-gentle-craft-lange-1903')
cite(t,'dekker-shoemakers-holiday-mermaid')
seg('dt-c04-p25',3587,3605,'だが、こうして形を得た話には、弱いところが二つある。ローズとレイシーは戦争を背景に登場するとはいえ、徒弟たちと徴兵を結びつけず、とりたてて劇的な力を持つ場面もそう多くはもたらさない。徒弟たちを戦争ともっと結びつける、感情の強い場面が一つ二つ欲しかったデッカーは、ラルフとジェインとハモンを作り出す。ラルフは靴屋の一人で、徴募され、異を唱える妻や徒弟仲間から引き離される。ラルフの留守中、市民のハモンがジェインに恋をする。ラルフは死んだと信じ込ませ、ジェインと結婚したいのだ。戦場から帰ってエアーのもとの仕事に戻ったラルフは、ジェインの足取りをつかめない。ジェインはマーガリー・エアーと軽く言い争ったあと、姿を消したのである。ある日、召使いがラルフに一足の靴を持ってくる。結婚の贈り物に、同じものを作れという。ラルフは、手本の靴が自分からジェインへの別れの贈り物だったと見て取る。徒弟仲間を助けに呼び、婚礼を行うはずの場所に向かって、ジェインを助け出す。こうして、ごくふつうの人のものながら、見事な感情が現れる幾つかの場面が得られた。夫婦の愛はローズとレイシーの恋、それにハモンの求婚とも対照をなし、ラルフを通じて徒弟たちは戦争に深く結びつく。')

ranges={}
for s in d['segments']:
 if s['section_id']=='dt-c04':
  a=s['source_locations'][0]['line_start']; b=s['source_locations'][0]['line_end']
  for i in range(a,b+1):assert i not in ranges; ranges[i]=s['id']
assert not [(i,ls[i-1]) for i in range(2933,3606) if ls[i-1].strip() and i not in ranges]
class Dumper(yaml.SafeDumper):
 def ignore_aliases(self,data):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
def scalar(dr,s):return dr.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s and not any(l.endswith(' ') for l in s.splitlines()) else '"')
Dumper.add_representer(str,scalar)
rv=yaml.dump(d,Dumper=Dumper,allow_unicode=True,sort_keys=False,width=168).encode('utf-8')
assert yaml.safe_load(rv)==d and len(d['segments'])==546
sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')))
from translation_yaml import validate_document
err=validate_document(d,p.parent)
if err:raise ValueError(err)
assert p.read_bytes()==ob
tmp=p.with_suffix('.yaml.new');assert not tmp.exists();tmp.write_bytes(rv);tmp.replace(p)
print('Baker',len(d['segments']),'through line 3605; next 3607',sha256(rv).hexdigest())


