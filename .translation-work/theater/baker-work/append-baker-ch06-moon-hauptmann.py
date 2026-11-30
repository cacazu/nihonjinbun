from pathlib import Path
w=Path(__file__).resolve().parent
t=(w/'append-baker-ch05-tables.py').read_text(encoding='utf8')
pre=t.split("compare('aitken-life")[0].replace('2a15ac5f99e69677409437c64ac555a570c46bf9b941f6b1f4d00eed3f7311e3','47ce86c9523f0d5229d73d575757890f17c20027a53ba05eba8194bdbca1ee5e').replace("==839 and d['segments'][-1]['id']=='dt-c05-p55'","==1023 and d['segments'][-1]['id']=='dt-c06-p09'").replace("sec='dt-c05'","sec='dt-c06'").replace("seg('dt-c05-'+i","seg('dt-c06-'+i")
exec(pre)
compare('dickinson-chief-contemporary-1915','Chief Contemporary Dramatists','en','https://archive.org/details/aet3431.0001.001.umich.edu','T. H. Dickinson編、Houghton Mifflin、ボストンほか、1915年。レディ・グレゴリー「The Rising of the Moon」所収。','1915年米国刊、グレゴリー1932年没。引用劇の著作権の期間は日米で経過。')
compare('gregory-seven-short-plays-1909','Seven Short Plays','en','https://catalogue.nli.ie/Record/vtls000134835/TOC','Lady Gregory、初版1909年6月。資料は1910年1月再刷の国立アイルランド図書館蔵本。','1909年刊、グレゴリー（1932年没）の原著。')
compare('sardou-moreau-madame-original','Madame Sans-Gêne','fr','https://catalogue.bnf.fr/ark:/12148/cb148682584','ヴィクトリアン・サルドゥ／エミール・モロー。原劇の初演は1893年10月27日、パリ、ヴォードヴィル座。','原劇の権利資料。ベイカーの英語引用を原劇の権利と同一視しない。',jurisdiction='日本・フランス・米国')
compare('madame-sans-gene-meltzer-french','Madame Sans-Gene (Madame Devil-May-Care)','en','https://research.hrc.utexas.edu/fasearch/pdf/00154.pdf','ベイカー原注[4]はSamuel French刊、前口上第1場。Harry Ransom Centerの蔵本は同社小冊No.49。1929年米国更新台帳はCharles Henry Meltzerの英訳を明記。','同書名・英訳・出版社の有力証拠はあるが、ベイカーの引用と収録小冊の各語一致は未確認。更新登録とベイカーへの旧版許諾を、本稿への新規許諾とはしない。',ev='https://upload.wikimedia.org/wikipedia/commons/e/e6/Catalog_of_Copyright_Entries%2C_1929_Dramatic_Compositions_Motion_Pictures_Vol_2_Part_1_%28IA_catalogofcopyrig21libr%29.pdf',status='unknown',jurisdiction='英訳本文は個別照合中')
compare('hauptmann-domestic-v3-1914','The Dramatic Works of Gerhart Hauptmann, vol. III: Domestic Dramas','en','https://onlinebooks.library.upenn.edu/webbin/metabook?id=hauptmanndrama','Ludwig Lewisohn編、B. W. Huebsch、ニューヨーク、1914年。Mary Morison英訳 “Lonely Lives”、第4幕265頁。','1914年米国刊の英訳。ドイツ語原作のハウプトマン（1946年没）と英訳者の寄与を区別。モリソンの没年と日本での訳の利用条件は別途精査。',status='unknown',jurisdiction='米国で刊行後の期間満了、日本は英訳権要確認')
def g(prefix,rows,who,org,why,source=None,pg=None,note=None):
 ms=[]
 for i,(a,b,j,k) in enumerate(rows,1):
  q=ch(f'{prefix}-{i:02}',a,b,j,form=k)
  for cmp in source or []:cite(q,cmp,pg)
  endnote=str(note) if note and i==len(rows) else None
  whole(q,who,org,why,('['+endnote+']') if endnote else None,('［'+endnote+'］') if endnote else None)
  ms.append(dict(segment_id=q['id']))
 d['groups'].append(dict(id='dt-c06-'+prefix,kind='quotation',members=ms,separator='\n',description_ja=why))
g('gregory-moon',[
(6272,6273,'場面　港町の埠頭の一角。杭がいくつかと鎖。大樽が一つ。巡査が三人入る。月明かり。','stage_direction'),
(6275,6277,'ほかの二人より年長の巡査部長は舞台を右へ横切り、階段を見下ろす。二人は糊の壺を置き、巻いた貼り紙の束をほどく。','stage_direction'),
(6279,6280,'巡査B　お触れを貼るならここがよさそうですね。（樽を指さす。）','dialogue'),
(6282,6283,'巡査X　部長に聞いたらいい。（巡査部長に声をかける。）貼り紙をするならここがよさそうですか？（返事なし。）','dialogue'),
(6285,6286,'巡査B　この樽にお触れを貼りましょうか？（返事なし。）','dialogue'),
(6288,6291,'巡査部長　ここに水際まで降りる階段がある。よく見張っておくべき場所だな。あいつがここまで降りれば、仲間が迎えに船を出しているかもしれない。沖からここへ回すことだってできる。','dialogue'),
(6293,6293,'巡査B　お触れを貼るのは、樽でよいでしょうか？','dialogue'),
(6295,6296,'巡査部長　そうだな、そこに貼っていい。（二人がお触れを貼る。）','dialogue'),
(6298,6303,'巡査部長　（読み上げる。）黒っぽい髪、黒っぽい目、ひげのない顔、身長五フィート五インチ。これじゃ手がかりにもならん。牢を破る前に顔を見ていればよかったがな。大したやつだそうだ。組織全体の計画を立てるのは、あいつなんだと。あんなふうに脱獄できるやつはアイルランド中でほかにいない。看守の中に仲間がいるに違いない。','dialogue'),
(6305,6307,'巡査B　政府が掛けた懸賞はたった百ポンドですよ。でも、我々のうち誰があいつを捕らえても、昇進は間違いないでしょう。','dialogue'),
(6309,6314,'巡査部長　ここは私が見張ろう。あいつがこっちへ来ても少しも驚かん。あそこをこっそり伝って来るかもしれんし（埠頭の端を指す）、仲間があそこで待っているかもしれん（階段の下を指す）。一度逃げられれば見つかる見込みはほとんどない。漁船の積荷の昆布にでも隠れてるだろうし、女房持ちにはありがたい懸賞だってのに、誰も手伝っちゃくれんだろうな。［3］','dialogue')
],'レディ・グレゴリー','Lady Gregory','T. H. Dickinson編に拠る『月の出』冒頭。原注[3]。その比較用抄録の科白・ト書きを訳す。',['dickinson-chief-contemporary-1915','gregory-seven-short-plays-1909'],None,3)
ch('p10',6316,6319,'劇の想定する時代が行為にとって重要なら、それも念入りに示す必要がある。次の例では、舞台装置と衣装にも助けられて、フランス革命期に起こる芝居だとわかる。')
g('madame-sans-gene',[
(6321,6322,'幕が上がるとき、遠くから太鼓を打つ音と、突撃を告げるラッパの音が聞こえる。幕が上がるなか、大砲が一発とどろく。','stage_direction'),
(6324,6325,'ジェニー　（右。中央の扉へ奥に進む。）聞こえた？　もうエシェル通りのあたりでしょう。','dialogue'),
(6327,6327,'ジュリー　（左から右へ横切る。）まあ！　怖くて死にそう。','dialogue'),
(6329,6330,'マリー　（あだ名は「ニンジン」。中央奥。）まさか私たちの通りまで戦いに来ないといいけど。','dialogue'),
(6332,6332,'ジュリー　（ひざまずいて。）どうかお守りください！','dialogue'),
(6334,6335,'ジェニー　（中央奥。）この通りにですって。何の用があってここに来るの？　目当てはテュイルリー宮殿と国王よ。（左の窓へ行く。）','dialogue'),
(6337,6338,'隣人一・ほか一同　（奥で。）そりゃもちろん。そうだとも。','dialogue'),
(6340,6341,'女一　（中央奥。）カルーゼルにいるってば。（大砲の音。）','dialogue'),
(6343,6344,'マリー　店の窓ガラスを一枚残らず割られずに済んだら、ありがたいわね。','dialogue'),
(6346,6346,'ジュリー　まあ、この八月十日のことは、そう簡単には忘れないでしょうね。','dialogue'),
(6348,6350,'（奥で、脚を負傷した国民衛兵が仲間の二人に支えられて左から入り、薬屋に運び込まれる。人々はみな店のほうへ動く。）［4］','stage_direction')
],'ヴィクトリアン・サルドゥ、エミール・モロー（英訳版）','Victorien Sardou and Émile Moreau','原注[4]のサミュエル・フレンチ版『マダム・サン＝ジェーヌ』序幕第1場。C. H. Meltzer英訳系とみられるが、該当刷の台詞は要照合。',['sardou-moreau-madame-original','madame-sans-gene-meltzer-french'],None,4)
ch('p11',6352,6359,'二幕の間に経った時間が筋の展開に重要なら、それも明示しなければならない。こうした情報をプログラムに任せたがる劇作家もいるが、印刷されたその注を見ない観客が多いおそれがある。ハウプトマンの『寂しい人々』第4幕の初めにあるト書きの「時刻、午後四時から五時の間」は、もちろんプログラムに載るだろう。だが時間が早く進むことが筋の展開にたいへん重要なので、その六、七頁先に次の台詞がある。',['寂しい人々'])
g('haup-lonely',[
(6361,6362,'ブラウン　（電報を見る。）フォッケラートさんは六時の列車でいらっしゃるんですね。いま何時ですか。','dialogue'),
(6364,6364,'フォッケラート夫人　まだ四時半になっていません。','dialogue'),
(6366,6367,'ブラウン　（少し考えてから。）この一週間の間に何も変わったことはありませんでしたか。','dialogue'),
(6369,6369,'フォッケラート夫人　（力なく首を振って。）何も。','dialogue'),
(6371,6371,'ブラウン　彼女は出ていくつもりだと、少しもほのめかしませんでしたか。［5］','dialogue')
],'ゲアハルト・ハウプトマン（メアリー・モリソン英訳）','Gerhart Hauptmann; Mary Morison (English translation)','『寂しい人々』第4幕。原注[5]のLudwig Lewisohn編英訳選集第3巻265頁に拠る。',['hauptmann-domestic-v3-1914'],265,5)
d['scope']['included'][0]['description_ja']='標題・刊記・著者序文、第1～5章本文・原注全141件、第6章の『蘭』『アン』『月の出』『マダム・サン＝ジェーヌ』『寂しい人々』の引用・解説（電子翻刻6371行まで）を連続して初稿収録。第5章原刊4表および第6章『蘭』比較枠を含む。'
d['scope']['known_gaps'][0]['description_ja']='第6章のリチャード・ハーディング・デイヴィスの戯曲例（電子翻刻6373行）以降と後付は未収録。原刊目次・図・引用の利用条件と全稿対照は未完。'
end=t[t.index('ranges={}'):].replace("s['section_id'] =='dt-c05'","s['section_id']=='dt-c06'").replace("ranges[i].startswith('dt-c05-table-')","ranges[i].startswith('dt-c06-orchids-r')").replace('range(4575,5729)','range(5955,6372)').replace('==890','==1052').replace('through line 5728; next 5730','through line 6371; next 6373')
exec(end)
