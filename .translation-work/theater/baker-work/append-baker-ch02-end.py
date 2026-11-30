from pathlib import Path
from hashlib import sha256
import sys,re,yaml
work=Path(__file__).resolve().parent
p=work.parent/'drafts/baker/dramatic-technique-en-ja.yaml'
fixed=(work/'theater-drama-36580.source').read_bytes()
ls=fixed.decode('latin1').splitlines()
ob=p.read_bytes(); assert sha256(ob).hexdigest()=='b401feeaa255fa93b3132f1f974d8cbbad2c4807ebe64e0d396b236e0adb4698'
d=yaml.safe_load(ob); assert len(d['segments'])==318 and d['segments'][-1]['id']=='dt-c02-blind-45'
sid='pg-36580-2011'
assert next(s for s in d['sources'] if s['id']==sid)['sha256']==sha256(fixed).hexdigest()
def span(t,e,start=0):
 a=t.index(e,start);return dict(start=a,end=a+len(e),exact=e)
def seg(i,a,b,j,em=None,section='dt-c02',kind='paragraph'):
 raw=' '.join(l.strip() for l in ls[a-1:b])
 src=raw.replace('_','')
 assert src.strip()
 t=dict(id=i,section_id=section,kind=kind,origin='source',source_text=src,source_languages=['en'],
  source_locations=[dict(source_id=sid,precision='line',line_start=a,line_end=b)],translation_ja=j,translation_status='draft')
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
def att(t,a,b,j,n,en,why):
 q=t['source_text'].split(a,1)[1].split(b,1)[0]
 t.setdefault('attributions',[]).append(dict(voice='quoted_person',name_ja=n,name_original=en,source_span=span(t['source_text'],q),translation_span=span(t['translation_ja'],j),evidence_ja=why))
def cite(t,source,**kw):
 t['source_locations'].append(dict(source_id=source,precision=kw.pop('precision','work'),**kw))
def compare(id_,title,lang,url,edition,reason,ev=None):
 right=dict(status='public_domain',jurisdiction='日本・米国',note_ja=reason)
 if ev:right['evidence_url']=ev
 d['sources'].append(dict(id=id_,role='comparison',title=title,languages=[lang],url=url,edition=edition,work_rights=right,transcription_rights=dict(status='unknown')))
compare('maeterlinck-sutro-treasure','The Treasure of the Humble: The Tragical in Daily Life','en','https://www.gutenberg.org/cache/epub/48217/pg48217-images.html#THE_TRAGICAL_IN_DAILY_LIFE','モーリス・メーテルリンク著、アルフレッド・ストロー英訳。初版ロンドン／ニューヨーク、1897年。本文の比較用電子版はロンドン1905年刷。','英訳者1863–1933年。1897年ニューヨークおよびロンドンで公刊。著者1862–1949年。米・日とも両著作の保護期間満了。','https://catalogue.nli.ie/Record/vtls000447425/StaffViewMARC')
compare('archer-play-making-1912','Play-Making: A Manual of Craftsmanship','en','https://archive.org/details/playmakingmanual00archiala','ウィリアム・アーチャー著、1912年ボストン、Small, Maynard & Co.。原注[15]が指す版。','1912年米国刊、著者1856–1924年。日本・米国の保護期間満了。')
q='老人が一人、肘掛け椅子に腰かけ、傍らにランプを置いて、辛抱強く待っている。頭を垂れ、自分の魂と運命を前にして、黙って身をゆだねる。動かずにいるが、実のところ彼は、愛人を絞め殺す男や、戦に勝つ隊長や、「名誉を取り戻すために復讐する」夫よりも深く、より人間らしく、より普遍的な生を生きている。'
t=seg('dt-c02-p24',1795,1803,'経験の浅い劇作家には、メーテルリンクの次の言葉の重みが分からないことが多い。「'+q+'」この動かぬ人物の、激しくも抑えられた感情を観客に感じ取らせ、その意味を理解させることができれば、この老人は豊かな劇の題材になる。')
att(t,'Maeterlinck: "','\" If an audience',q,'モーリス・メーテルリンク','Maurice Maeterlinck','『謙虚な人々の宝』所収「日常の悲劇」のアルフレッド・ストロー英訳に照合。アーチャー『Play-Making』にもほぼ同じ短縮引用があるが、ベイカーがそこから引いたとまでは断定しない。日本語はベイカーの引用範囲に従う。')
cite(t,'maeterlinck-sutro-treasure')
cite(t,'archer-play-making-1912')
seg('dt-c02-p25',1805,1819,'『ジョルジュ公妃』『フォースタス博士』『ロマネスク』『盲人たち』の抜粋、先に触れたハムレットの独白、そしてメーテルリンクから引いた例。私たちを動かすのはいずれも、外に現れる身体の動きではなく、ありありと眼前に浮かぶ心のありさまだ。こうした例からして、「劇的」という言葉を定義するには、身体の活動だけでなく心の活動も含めなくてはならない。登場人物の一人ないし数人の心の高ぶりを観客に伝えられるなら、その心の動きはまさに劇的である。つまり身体の活動であれ心の活動であれ、それだけで劇的なのではない。自然に観客の感情を呼び起こすか、作者が感情を呼び起こすようにできるかで決まる。おのずと感情を引き起こす身体の行動に、筋を進め、あるいは人物を描き出すために感情を引き起こす身体の行動を加えたのと同じように、今度は身体ではなく心の行動を加えなければならない。',['ジョルジュ公妃','フォースタス博士','ロマネスク','盲人たち','劇的'])
seg('dt-c02-p26',1821,1839,'さらにもう一つ、混同しやすいことがある。思いを凝らしているからではなく、頭が空っぽだから動かずに座っている人物でも、劇的になりうる。舞台上の人物の身体も心もまったく動かないからといって、その人物が必ずしも劇的でないとはいえない。この静まり返って何も考えていない人物について、ありえた姿と現実の姿との落差がもつ痛ましい悲劇を観客に感じ取らせれば、劇作家は観客の感情を呼び起こし、それによってこの題材を劇的にする。あるいは、表情のないその人物が、観客の心を強くつかんだ登場人物の大切な老父か老母だとしよう。家が火事になり、火の手はそれに気づかないその人に刻々と迫る。その場にいれば身を引き裂かれるほどつらい思いをするはずの子や親族。その人の目を通してこの状況を見せられるや、その人物は描き方によって、たちまち劇的になる。ただしここでも、その人物がかつてどんな人だったか、あるいはどんな人でありえたか、または私たちの同情を引いた子や親族がどんな人かが描かれていなければ、観客の感情を呼び起こすことはまずできまい。こうした人物描写を成功させるには、ここでも言葉の選び方が大いにものをいう。')
seg('dt-c02-p27',1841,1874,'やや立ち入って分析してきたが、三つの点は明らかになったはずだ。第一に、純粋に身体の行動だけでも観客の感情を呼び起こせる。筋を進めたり人物を描き出したり、その両方を果たしたりする身体の行動でもよい。身体ではなく心の行動でも、明瞭に、正確に伝わればよい。他の人物を通じた人物描写とせりふがすぐれていれば、何も起こらないことによってさえ感情を呼び起こせる。第二に、さまざまな例を見ていくにつれて、一般には行動こそ劇の中心とされるが、本当に欠かせないのは感情であることが、いよいよはっきりしたはずだ。身体の行動はもっとも分かりやすい感情表現であるため、人物の内を照らす描写やせりふがなければ感情の世界の一部分しか表せないのに、舞台が表しうる感情のすべてを担うものとして、あまりにもしばしば受け入れられてきた。第三に、ある物語や人物、とりわけある種の有名な本は本質的に劇にならないという、演劇の本であまりにもよく見かける言い分は、少なくとも疑わしい。物語や人物や着想を普通どおりに示そうとすると、分析や描写が多く必要に見え、それを分からせる行動などほとんど入り込めないように見える。そこからこの思い込みが生まれる。しかし近年、心の状態を描く劇や、見かけの上で、あるいは実際に何も起こらないことの中に感情の意味を見いだす劇によって、人間にかかわることは「何一つ演劇と無縁ではない」と分かってきた。いわゆる劇にならない題材に、劇作家が感情を動かす力を見いだすこともある。その場合、その物語や人物や着想が物語の形で与えうるのと同じだけの満足を観客に与える技法を考え出すだろう。もちろん、読まれるためではなく聞かれるために書くのであり、個人の感情でなく、大勢の人を一つの集団としてとらえ、その感情に働きかけるのだから、扱い方は多くの点で異なってくる。ある物語、人物、着想に、観客のうちに同じ感情、あるいは別の感情を引き起こす可能性がないと、入念に分析して分かるまでは、これは劇的だ、あれは劇的でないとは言えない。言えるのは、「これを舞台で劇的にするには、まったく別の示し方が要る。鋭い洞察を持ち、観客をよく知り、新しい技法を生み出せる人でなければ、効果的には示せない」ということだけだ。')
seg('dt-c02-p28',1876,1886,'今見てきた誤解の原因は、劇にとって欠くことができないのは感情ではなく行動だという思い込みだけではない。「劇的」という言葉を不用意に使うことにも、大きな原因がある。普通この言葉は、「劇の題材になる」「感情の反応を引き起こす」「劇場の条件のもとで上演するのにうってつけである」のいずれかを指す。本章を踏まえて戯曲の性質と目的を少し考えれば、「劇的」は最初の二つに限り、第三の意味には「舞台向き」を使うべきだと分かる。「劇の題材になる」という曖昧な定義を避け、「劇的」を「感情の反応を引き起こす」という意味にだけ使えば、混乱はなくなる。',['劇的','劇の題材になる','感情の反応を引き起こす','劇場の条件のもとで上演するのにうってつけである','劇的','舞台向き','劇の題材になる','劇的','感情の反応を引き起こす'])
seg('dt-c02-p29',1888,1908,'芝居は、観客に感情の反応を引き起こすためにある。観客は登場人物の感情に反応することもあれば、彼らを見つめる作者の感情に反応することもある。登場人物が劇作家に引き起こすおかしみ、侮り、軽蔑、義憤を観客が分かち合わず、登場人物の愚行や悪意にまったく同じ気持ちで応じたとしたら、風刺喜劇はどうなるだろう。倫理を問う劇はどれも、作者が登場人物に抱く感情を観客にも起こさせることで、力を得る。デュマ・フィス、イプセン、ブリユーの作品を見れば分かる。風刺劇や倫理劇を書く人は、ベン・ジョンソンのように自分を押し出しても、コングリーヴやモリエールのように自分の色を巧みに消しても、自分の感情を私たちのものにする。ここから当然、観客のうちに呼び起こされる感情は、舞台上の人々の感情と同じでなくてよい。まるで正反対のこともある。演劇の経験がある人なら、人物が大真面目に振る舞う時にこそ、もっともおかしくなることが多いと知っている。『町人貴族』第1幕第2場では、ジュルダン氏の朝の応接がその例である。衣装を試し、剣術を習い、踊りや言葉の稽古をする。ジュルダン氏にはどれも大真面目なことであるが、モリエールの見せ方では、私たちにはこの上なくおかしい。要するに、劇的なものは、それを見る人に同じ感情、似た感情、さらには正反対の感情さえ呼び起こす。',['町人貴族'])
seg('dt-c02-p30',1910,1919,'また、俳優や作者が観客のうちに起こす感情は、その強さまでまったく同じでなくてよい。演じている役の感情に身をまかせきった女優は、たちまち気力を使い果たす。悲劇を聞いている観客も、物語の人々と同じくらい切実にその場面を感じるままに任されたら、同じことになるだろう。逆に、笑って声も出ない観客と同じくらい、舞台の人物が自分をおかしいと感じるとしたら、演じ続けられず、その場面はだめになる場合もある。いずれにせよ、劇作家の意図しだいで、登場人物より強い感情を観客に抱かせることも、弱い感情を抱かせることもできる。')
q='劇とは、私たちを制限し小さなものにする自然の力、その神秘的な力に対する人間の意志を描くものである。私たちの一人が生身のまま舞台に放り出され、そこで宿命と闘い、社会の掟と闘い、同じ人間の誰かと闘い、必要なら自分自身と、周りの人々の感情、利害、偏見、愚かさ、悪意と闘うのである。'
t=seg('dt-c02-p31',1921,1936,'同じ強さの感情、あるいは弱いか強い感情を呼び起こすか、正反対の感情を生み出すこと。それがメロドラマやどたばた喜劇、さらにはバーレスクから上質の喜劇や悲劇まで、あらゆる劇の土台にある。「劇的」の定義は幾つもあり、紛らわしい。それらにまどわされないためには、劇作家を志す人はこのことをしっかりつかんでいなければならない。たとえばブリュンティエールは言った。「'+q+'」［14］。つまりこの定義では、対立が劇の中心にある。しかし近年の演劇ではとりわけ、自分の生き方を決められず流される人物が、いくたびも私たちの同情を誘っている。無気力、無為、愚鈍、さらには心を閉ざした無反応でさえ、観客の感情を呼び起こすように描けるはずだ。対立は劇の大きな領域を占めるが、そのすべてではない。',['劇的'])
att(t,'Brunetière said, "','\"[14]',q,'フェルディナン・ブリュンティエール','Ferdinand Brunetière','原注[14]のフランス語文献を出典とするベイカー所収英語引用。アーチャーの類似引用は、語句の違いを保って別扱いする。')
cite(t,'archer-play-making-1912')
q='架空の人物を描くことによって、劇場に集まった普通の観客の関心を引くことができる'
t=seg('dt-c02-p32',1938,1946,'ウィリアム・アーチャー氏は『戯曲の作り方』で、「危機」が劇の中心だと宣言する。しかし何をもって危機とするのか、たちまち知りたくなる。これでは定義したことにならない。別のところで、「'+q+'」ものが劇的である［15］と言うとき、アーチャーはほとんど真実を言い当てている。「架空の人物を描くことによって、劇場に集まった普通の観客の感情に訴え、その関心を引くものが劇的である」と言い換えれば、吟味にもっとよく耐える定義になる。',['戯曲の作り方'])
att(t,'which \"','\"[15]',q,'ウィリアム・アーチャー','William Archer','ベイカーの原注[15]によると『Play-Making』48頁。原文の文をベイカーが構文に合わせて引き直しており、その形を訳す。')
cite(t,'archer-play-making-1912',precision='page',printed_page='48')
seg('dt-c02-p33',1948,1973,'劇的な題材はすべて舞台向きだろうか。そうではない。ここでいう「舞台向き」は、必ずしも「扇情的で、メロドラマめいていて、作り物めく」ということではない。「劇場で上演する目的に適する」を意味するべきで、本書ではそういう意味で用いる。感情を呼び起こす、あるいは呼び起こすようにできるものが劇的な題材だが、劇作家の手に渡ったとき、すでに劇場で使えるとは限らない。たしかに、ムーディー、J・B・ゴフ、ビリー・サンデーのような有名な信仰復興の説教師は、感情をもって感情に働きかけた。つまり劇的だった。目的を果たしたのだからそれでよいと考え、わざと、通俗的な悪い意味で「舞台がかり」にもなった。つまり「誇張し、メロドラマめき、扇情的」だった。だが聴衆をすっかり我を忘れるほどにさせたこの感情豊かな弁士たちも、よい意味で「舞台向き」ではなかった。彼らは弁士であって、劇作家として仕事をしたのではない。時には見事な演技もしたが、見せたものはどんな意味でも芝居ではなかった。弁士として成し遂げたことを芝居の形で成し遂げるためには、つまり題材を本当に舞台に適するものにするには、初めから作り直さなければならなかったはずだ。したがって、それ自体が感情に強く訴え、真に劇的な題材でも、芝居としてうまくいくようにするには、つまり本当に「舞台向き」にするには、入念な手直しが必要なことがある。演劇とは、人間一人またはその集まりを描き、劇作家が望む種類と強さの感情を、反応として観客のうちに起こさせることである。この反応は劇作家が劇場で出会う条件か、自らそこで整える条件のもとで引き起こさなければならない。つまり、劇的な題材は本当の意味で舞台向きにしてはじめて、劇になる。',['舞台向き','舞台向き','扇情的で、メロドラマめいていて、作り物めく','劇場で上演する目的に適する','舞台がかり','誇張し、メロドラマめき、扇情的','舞台向き','舞台向き'])
seg('dt-c02-p34',1975,1986,'まとめよう。良い劇の根本にあるのは、正確に伝わる感情である。感情は行動、人物描写、せりふによって伝える。ふつう二時間半を超えない時間のうちに、舞台の現にある物理的条件、または劇作家がそれに手を加えて作り出す条件のもとで伝えなくてはならない。作者から直接ではなく、俳優を通して間接的に伝える必要がある。劇的なものを本当の意味で舞台向きにするためには、劇的なものを作り替え、これらすべての条件を満たさせなければならない。その条件は行動、人物描写、せりふのすべてに影響する。劇作家はこれまでどうやって劇的なものを舞台向きにしてきたか、今後どうできるかを学ばなければならない。技法とはそれをいう。')


compare('brunetiere-tragedie-1901','L’Évolution d’un genre. — La Tragédie','fr','https://fr.wikisource.org/wiki/L%E2%80%99%C3%89volution_d%E2%80%99un_genre._%E2%80%94_La_Trag%C3%A9die','フェルディナン・ブリュンティエール著『二世界評論』第5期、第6巻、1901年、123～155頁。同論考は『フランス文学史批評研究』第7巻に収録。','1901年フランス刊、著者1849–1906年。日・米ともフランス語原著の保護期間満了。','https://catalogue.nli.ie/Record/vtls000482197/StaffViewMARC')
smap={s['id']:s for s in d['segments']}
cite(smap['dt-c02-p31'],'brunetiere-tragedie-1901')
smap['dt-c02-p31']['attributions'][0]['evidence_ja']+=' 「悲劇」という論考の1901年雑誌版第1節で該当箇所を確認。ベイカー原注の巻頁は別版の記載であり、今回特定した雑誌版には適用しない。'
sec='dt-c02-notes'
d['sections'].append(dict(id=sec,parent_id='dt-c02',kind='section',origin='source',heading_segment_ids=['dt-c02-notes-heading']))
seg('dt-c02-notes-heading',1989,1989,'原注',section=sec,kind='heading')
for n,a,b,j,em,compare_id,pg in [
 (1,1991,1992,'C・G・チャイルド編『初期の戯曲』5～6頁。リヴァーサイド文学叢書。ホートン・ミフリン社、ボストン。',['初期の戯曲'],'child-riverside-1910','5'),
 (2,1994,1995,'R・G・モールトン『古代古典劇』3～4頁。クラレンドン・プレス、オックスフォード。',['古代古典劇'],'moulton-classical-drama-1890','3'),
 (3,1997,1998,'ブランダー・マシューズ『演劇の発達』10～11頁からの引用。著作権1903年、ブランダー・マシューズ。チャールズ・スクリブナーズ・サンズ、ニューヨーク。',['演劇の発達'],'matthews-development-1903','10'),
 (4,2000,2001,'この二作はC・G・チャイルド編『初期の戯曲』参照。リヴァーサイド文学叢書。ホートン・ミフリン社、ボストン。',['初期の戯曲'],'child-riverside-1910',None),
 (5,2003,2003,'『著作集』全6巻。ピアソン、ロンドン。',['著作集'],None,None),
 (6,2005,2005,'『シンベリン』第1幕第1場。',['シンベリン'],None,None),
 (7,2007,2008,'テニスン卿『ベケット：悲劇』。ヘンリー・アーヴィングが上演用に構成。マクミラン社、ロンドンおよびニューヨーク。',['ベケット：悲劇'],'tennyson-irving-becket-1893',None),
 (8,2010,2011,'R・L・スティーヴンソン、W・E・ヘンリー作『マケール』。チャールズ・スクリブナーズ・サンズ、ニューヨーク。著作権1895年、ストーン・アンド・キンボール、シカゴ。',['マケール'],'stevenson-henley-macaire-1895',None),
 (9,2013,2013,'R・M・デウィット、ニューヨーク市。',[],'robertson-home-de-witt',None),
 (10,2015,2015,'デュマ・フィス『戯曲全集』第5巻。カルマン・レヴィ、パリ。',['戯曲全集'],'dumas-princesse-georges-authority',None),
 (11,2017,2018,'マーロウ『フォースタス博士』第5幕。マーメイド叢書、またはエヴリマンズ・ライブラリー。',['フォースタス博士'],None,None),
 (12,2020,2021,'『ロマネスク』。メアリー・ヘンディ英訳。ダブルデイ・アンド・マクルーア社、ニューヨーク。',['ロマネスク'],'rostand-hendee-romancers-1898',None),
 (13,2023,2024,'『盲人たち』。リチャード・ホーヴィー英訳。著作権1894年および1896年、ストーン・アンド・キンボール、シカゴ。',['盲人たち'],'maeterlinck-hovey-blind-us',None),
 (14,2026,2026,'『批評研究』第7巻207頁。',['批評研究'],'brunetiere-tragedie-1901',None),
 (15,2028,2029,'ウィリアム・アーチャー『戯曲の作り方』48頁。スモール・メイナード社、ボストン。',['戯曲の作り方'],'archer-play-making-1912','48'),
]:
 body=seg(f'dt-c02-note-{n}-text',a,b,j,em,section=sec,kind='note_body')
 mark=f'[{n}]'; markja=f'［{n}］'
 choices=[s for s in d['segments'] if s['section_id']=='dt-c02' and mark in s['source_text']]
 assert len(choices)==1,(n,[s['id'] for s in choices])
 target=choices[0]; ss=span(target['source_text'],mark); js=span(target['translation_ja'],markja)
 notesid=f'dt-c02-note-{n}'
 sl=body['source_locations'].copy()
 if compare_id:
  loc=dict(source_id=compare_id,precision='page' if pg else 'work')
  if pg:loc['printed_page']=pg
  if n in (1,2,3):loc['printed_page_end']=str(int(pg)+1)
  sl.append(loc)
 d['notes'].append(dict(id=notesid,origin='author',form='footnote',label=str(n),body=[dict(segment_id=body['id'])],source_locations=sl))
 d['references'].append(dict(id=f'dt-c02-ref-{n}',kind='note',origin='source',status='verified',**{'from':dict(segment_id=target['id'],source_span=ss,translation_span=js),'to':dict(type='note',id=notesid)}))
d['scope']['included'][0]['description_ja']='原書の標題・献辞・著者序文・第1章・第2章の全体。第1章原注4件・第2章原注15件を収録。全体は初稿。'
d['scope']['known_gaps'][0]['description_ja']='第3章（電子翻刻2034行）から巻末まで未訳。第2章の『ジョルジュ公妃』引用に使われた英訳の訳者・初出は未確定であり、全体は非公開初稿。完稿後の全文見直しは未実施。'
d['provenance']['chapter_2_progress'].update(first_waiting_id='dt-c03-number',next_source_line=2034,coverage_end_source_line=2029,chapter2_notes_complete=True,chapter2_notes=15)
lines_check={}
for s in d['segments']:
 if s['section_id'] in ('dt-c02','dt-c02-notes'):
  a=s['source_locations'][0]['line_start'];b=s['source_locations'][0]['line_end']
  for i in range(a,b+1):
   assert i not in lines_check,(s['id'],i,lines_check[i])
   lines_check[i]=s['id']
unrepresented=[(i,ls[i-1]) for i in range(716,2030) if ls[i-1].strip() and i not in lines_check]
print('Unrepresented nonempty lines from body through note text',unrepresented)
class Dumper(yaml.SafeDumper):
 def ignore_aliases(self,data):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
def scalar(dr,s):return dr.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s and not any(l.endswith(' ') for l in s.splitlines()) else '"')
Dumper.add_representer(str,scalar)
rv=yaml.dump(d,Dumper=Dumper,allow_unicode=True,sort_keys=False,width=168).encode('utf-8')
assert yaml.safe_load(rv)==d and len(d['segments'])==345
sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')))
from translation_yaml import validate_document
err=validate_document(d,p.parent)
if err:raise ValueError(err)
assert p.read_bytes()==ob
tmp=p.with_suffix('.yaml.new');assert not tmp.exists();tmp.write_bytes(rv);tmp.replace(p)
print('Baker',len(d['segments']),'chapter 2 with 15 notes through line 2029; next 2034',sha256(rv).hexdigest())

