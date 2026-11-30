
from pathlib import Path
from lxml import etree,html
w=Path(__file__).resolve().parent
tt=(w/'append-baker-ch06-chains-rostand-fritz.py').read_text(encoding='utf8')
exec(tt[:tt.index("cs='baker")].replace('cf8b7042cac83e3b9ef088ba1aefc649ad7a3f5c2599495679dd2d4623032d49','dc4c967920cb8e1fe03750f982745e812de0276904fa4f30f0c3ddaee5e2d8c2').replace("==1538 and d['segments'][-1]['id']=='dt-c06-p109'","==1711 and d['segments'][-1]['id']=='dt-c07-p007'").replace('dt-c06','dt-c07'))
sources={x['id'] for x in d['sources']}
hams='hamlet-devonshire-timmins-1860';rls='stevenson-letters-colvin';hz='hazlitt-dramatic-essays';gg='galsworthy-atlantic-1909'
if hams not in sources: compare(hams,'The Devonshire Hamlets','en','https://catalog.freelibrary.org/Record/272181','Samuel Timmins編、Sampson Low, Son & Co.、ロンドン、1860年刊。1603年版・1604年版の対向頁復刻、ベイカー原注[10]は9～10頁。','17世紀の戯曲本文。ベイカーが示した二本の旧綴りを保持し、現代の校訂を混ぜない。',jurisdiction='日本・英国・米国')
if rls not in sources: compare(rls,'The Letters of Robert Louis Stevenson, Volume II','en','https://www.gutenberg.org/ebooks/637','Robert Louis Stevenson書簡、Sidney Colvin編。ベイカー自身の原注[12]はNorman Hapgood, The Stage in America, pp.81–82。','スティーヴンソン1894年没。比較書簡とベイカーの引用形の語句・末尾には異同があるので後者を採る。',jurisdiction='日本・英国・米国')
if hz not in sources: compare(hz,'Dramatic Essays','en','https://archive.org/details/dramaticessays00hazl','William Hazlitt、ベイカー第7章原注[11]が示す書名。William Charles MacreadyによるBentevole役の批評。','ハズリット1830年没。ベイカーの引用を採用し、転載元の刷は別途詰める。',jurisdiction='日本・英国・米国')
if gg not in sources: compare(gg,'Some Platitudes Concerning Drama','en','https://archive.org/details/TheAtlanticMonthlyVolume104','John Galsworthy、The Atlantic Monthly 1909年12月号。ベイカー第7章原注[9]・[13]。','ゴールズワージー1933年没。1909年米国公表。引用形はベイカーを底本とする。',jurisdiction='日本・英国・米国')
tree=html.parse(str(w/'theater-drama-36580.htm')); tab=tree.xpath('/html/body/table')[15]; hrs=tab.xpath('./tr')
hs='https://www.gutenberg.org/files/36580/36580-h/36580-h.htm'
assert len(hrs)==11 and hrs[0][0].get('rowspan')=='5'
cells=[
(1,1,9568,9582,241,241,'王　さて王子ハムレット、わが息子よ。\n何なのだ、その悲しげに塞ぎ込んだ様子は。\nお前がヴィッテンベルクへ行くつもりだというが、\nそれははなはだふさわしくなく、都合も悪い、とわしは思う。\nお前は母上の喜び、心の片割れなのだから。\nだから宮廷にとどまってくれと頼みたい。\n全デンマークの希望よ、わが甥にして最愛の息子よ。'),
(1,2,9568,9569,241,241,'王　さてわが甥ハムレットよ、わが息子よ。'),
(2,2,9571,9572,241,241,'ハムレット　親類にしては近すぎる、親しみにしては足りない。'),
(3,2,9574,9575,241,241,'王　どうしてまだ雲がお前の上にかかっているのだ。'),
(4,2,9577,9578,241,241,'ハムレット　とんでもない、陛下。日を受けすぎております。'),
(5,2,9580,9591,241,241,'王妃　ねえ、ハムレット、夜の色の服をお脱ぎなさい。\n友に向けるような目でデンマークを見て。\nいつまでも、まぶたを伏せたまま、\n土の中に尊い父上をさがし求めないで。\n生けるものが死ぬのは、誰にもあること。\nこの世を通り、永遠へ向かうのですよ。'),
(6,2,9593,9593,241,241,'ハムレット　はい、母上、誰にもあることです。'),
(7,2,9595,9598,241,242,'王妃　そうならば、\nなぜお前にかぎって、さほど特別に思えるのです。'),
(8,1,9602,9615,242,242,'ハムレット　陛下、私が着る漆黒の衣でもなく、\nいまも目に残る涙でもなく、\n顔に現れる乱れた様子でもなく、\nそれらのすべてが混ざった外見でも、\n心の悲しみにはかないません。\n父を失い、私には諦めるほかありませんが、\nこれらは悲しみの飾りと装いでしかないのです。'),
(8,2,9600,9621,242,242,'ハムレット　思える、母上。いいえ、そうなのです。「見える」は知りません。\nこの墨色の外套、冷たい母上よ、それだけではなく、\nいかめしい黒の月並みな衣でもなく、\nしぼり出すような息の、風にも似たため息でも、\nいいえ、目から豊かに流れ出る川でも、\n気落ちした面もちでも、\n悲しみの、あらゆる表れ、気分、かたちを合わせても、\n本当の私を示すことはできない。これらは確かに「見える」だけ。\n人が芝居してできる振る舞いですから。\n私の内には見せられるものを超えたものがある。\nこれらは悲しみの飾りと装いでしかない。'),
(9,1,9623,9637,242,242,'王　それは実に愛情のしるしだ、息子ハムレットよ。\nだがお前の父も父を失ったことを思わねばならぬ。\nその亡き父も父を失った。世の\n終わりまでそうであろう。だから嘆きをやめよ。\n嘆きは天にそむく過ち、死者に対する過ち、\n自然に対する過ち。道理の\n通常の運びでは、きわめて確かなことだ、\n地上に生きる者は、死ぬために生まれる。'),
(9,2,9623,9638,242,242,'王　心根の優しい、ほめるべきことだ、\nハムレット、\n父上にそうして喪の務めを果たすとは。\nだが知っておくがよい。\nお前の父上も父を失い、\nその亡き父も父を失った。残る者には\n子としてしばらくのあいだ、\n孝心から正しく悲しむ務めがある。だが\nかたくなに哀悼を続けるのは、\n不敬な意地を張ることだ……以下略。'),
(10,1,9640,9643,243,243,'王妃　母の願いをむだにしないで、ハムレット。\nここに私たちといて。ヴィッテンベルクへは行かないで。'),
(10,2,9640,9643,243,243,'王妃　母の願いをむだにしないで、ハムレット。\nお願いですから私たちといて。ヴィッテンベルクへは行かないで。'),
(11,1,9645,9646,243,243,'ハムレット　できるかぎりお言葉に従います、母上。'),
(11,2,9645,9646,243,243,'ハムレット　できるかぎりお言葉に従います、母上。［10］')
]
def cmp(s):return ' '.join(re.sub('[,_.]','',s).split())
def col(a,b,c):
 parts=[]
 for st in ls[a-1:b]:
  st=st.replace('ending.  Therefore','ending. Therefore')
  z=re.match(r'^(.+?\S) {2,}(\S.*)$',st)
  if z: x=z.group(c)
  elif len(st)-len(st.lstrip())>10: x=st if c==2 else ''
  else: x=st if c==1 else ''
  if x.strip():parts.append(x.strip())
 return ' '.join(parts)
ms=[]
for r,c,a,b,p1,p2,j in cells:
 td=hrs[r-1].xpath('./td')[c-1 if r not in (2,3,4,5) else 0]
 copy=html.fragment_fromstring(etree.tostring(td,encoding='unicode'))
 for close in copy.xpath('.//span[contains(@class,"pagenum")]'):close.drop_tree()
 for mark in copy.xpath('.//a[starts-with(@href,"#ft")]'):
  mark.text='['+mark.text_content()+']'
  for child in list(mark):mark.remove(child)
 src_html='\n'.join(' '.join(ll.split()) for ll in copy.text_content().splitlines() if ll.strip())
 norms=[' '.join(x.split()) for x in src_html.split('\n')]
 src=col(a,b,c)
 if cmp(src)!=cmp(src_html):
  assert r==9 and c==2 and cmp(src.replace('In fillial obligation','In filliall obligation'))==cmp(src_html),(r,c,[(i,j) for i,j in zip(cmp(src).split(),cmp(src_html).split()) if i!=j],cmp(src),cmp(src_html))
 assert src
 # Use the electronic HTML's explicit linebreaks for verse while preserving the plain-text reading.
 if td.xpath('.//br'):
  toks=src.replace('_','').split(); off=0; bits=[]
  for ll in norms:
   le=len(ll.split());bits.append(' '.join(toks[off:off+le]));off+=le
  assert off==len(toks),(r,c,off,len(toks))
  src_text='\n'.join(bits)
 else:src_text=src.replace('_','')
 iid=f'dt-c07-hamlet-table-r{r:02}-c{c}'
 z=dict(id=iid,section_id=sec,kind='table_cell',source_kind='verse',origin='source',source_text=src_text,source_languages=['en'],source_locations=[dict(source_id=sid,precision='line',line_start=a,line_end=b),dict(source_id='pg-36580-html',precision='block',xpath=tree.getpath(td),url=hs+f'#page{p1}'),dict(source_id='houghton-mifflin-1919',precision='page',printed_page=str(p1),url=f'https://archive.org/details/dramatictechniqu00bake/page/{p1}/mode/1up')],translation_ja=j,translation_status='draft')
 if p2!=p1:z['source_locations'][-1]['printed_page_end']=str(p2)
 cite(z,hams,9 if c==1 else 10)
 whole(z,'ウィリアム・シェイクスピア','William Shakespeare','ベイカーの比較掲載。左欄は初期の本文、右欄は後の本文。','[10]' if '[10]' in src_text else None,'［10］' if '［10］' in j else None)
 d['segments'].append(z);ms.append(dict(segment_id=iid,row=r,column=c))
d['groups'].append(dict(id='dt-c07-hamlet-table',kind='table',members=ms,separator='\n',description_ja='原刊241–243頁、『ハムレット』の初期版（左）と後版（右）の比較。左欄の冒頭の王の台詞は刊本で縦に5行分。左右の台詞量が異なる箇所の空欄は訳文単位に数えない。'))
ch('p008',9648,9649,'経験の浅い劇作家は、場面の数人のうちの一人にすぎない人物が、一人きりのときと同じ振る舞いをするとは限らないのを、あまりにしばしば忘れる。')
q=ch('hazlitt-macready',9651,9660,'マクレディ氏のベンテヴォーレ役は、それ自体としてまことに見事だ。自然で、力まず、力強い。いや、ところによっては自然すぎたのではなかろうか。つまり、その状況なら自分の感情にどう促されるかを考えすぎ、状況そのものがその人物にどういう振る舞いを迫ったはずかを、あまり考えなかったということである。とりわけ、罪の証拠が明るみに出たとき、彼を殺人者と告発する者たちに目を向け、半ば意味ありげで半ばヒステリックに笑い、冗談めかして顔をゆがめたところを言っている。作者は、この人物にそんな振る舞いをさせる気がなかったか、さもなければその場のほかの者に、自分で罪を認めた犯人として、その振る舞いを遮らせたはずなのである。［11］',form='quotation')
cite(q,hz);whole(q,'ウィリアム・ハズリット','William Hazlitt','ベイカー原注[11]が示す批評。','[11]','［11］')
ch('p009',9662,9662,'スティーヴンソンは、このことをはっきり認めていた。')
q=ch('stevenson-braxfield',9664,9673,'私もブラックスフィールドの話で、同じようにずいぶん良心のとがめる問題を抱えました。ブラックスフィールド、ただし名はハーミストンとしていますが、彼の息子が死刑になります。なるほど実にふさわしく、心を誘うなりゆきで、私は絞首刑にするつもりでした。しかしここへきて脇の人物たちを考えてみると、牢を破り、息子を助けようとするだろう、ある意味ではそうせずにいられない者が五人いるとわかったのです。その人々は腕も度胸もあり、やれば大いに成功しうる。それならなぜ成功してはいけないのでしょう。なぜ若いハーミストンは国外まで逃げ延び、できることなら彼の……と一緒に幸せになってはいけないのでしょう。おっと、待った！　秘密か、女主人公を明かしてしまう。［12］',form='quotation')
cite(q,rls);whole(q,'ロバート・ルイス・スティーヴンソン','Robert Louis Stevenson','ベイカーの原注[12]はノーマン・ハプグッドを経由。書簡集では末尾に異同がある。','[12]','［12］')
q=ch('p010',9675,9689,'場面が行き詰まったとき、筆を持ったまま書きたい気が起こるのを待ってはいけない。いっそ書こうとしないことだ。状況そのもののためではなく、その場にいる人物のために状況を調べてほしい。「人物を筋に従属させる劇作家は」とゴールズワージー氏は言う。「筋を人物に従属させないのなら、自分自身が吊るされるべきである」。［13］　その場面の人物をよく知っても解決しないなら、場面に先立って人物描写でどうしても示さなければならないことと結びつけて、人物を考えるとよい。重要な人物一人、あるいは何人かの、それまでの来歴を丹念に書いて初めて、うまく書けなかった場面が書けた、という劇作家は一人や二人ではない。こうして得た細かな知識から、その人物が望んだ状況に入ってよいかどうか、よいならどうやって入るかが見えてきたのである。『退屈の技法』の作者パイユロンによると、初めの草稿ではいつも、登場人物について最後に使った材料の三倍、四倍の材料があったという。',['退屈の技法','登場人物'])
cite(q,gg)
g='筋を人物に従属させるのでなく、人物を筋に従属させる劇作家というものは、自分自身が吊るされるべきである'
for pre in ('"The Dramatist','"instead of'):
 assert pre in q['source_text']
g1='The Dramatist who depends his characters to his plot,';g2='instead of his plot to his characters, ought himself to be depended.'
for txt,jj in [(g1,'人物を筋に従属させる劇作家は'),(g2,'筋を人物に従属させないのなら、自分自身が吊るされるべきである')]:
 # Baker's in-line attribution separates the original quotation. The Japanese is naturally reordered.
 q.setdefault('attributions',[]).append(dict(voice='quoted_person',name_ja='ジョン・ゴールズワージー',name_original='John Galsworthy',source_span=span(q['source_text'],txt),translation_span=span(q['translation_ja'],jj),evidence_ja='原注[13]。本文にはベイカーの挿入句がある。訳でも挿入句の前後を分ける。'))
ch('p011',9691,9720,'意欲のある劇作家が安心して頼れる土台は、自分の人物をよく知ることだけである。人物を描かず、状況一つ、あるいはいくつかを書き連ねただけのものを、劇場支配人や俳優に持っていって最終判断を求めても、まず役には立たない。彼らに言えることは一つだ。「これをもっと詳しいシナリオにするか、一本の戯曲にして、もう一度持ってきてください。いろいろな国の劇で何度も使われてきたこの話に、あなたの思い描く人物たちがどれだけ新しい面白みを与えるか、それを見せてください。そうすれば何ができるかお答えします。」どんな劇の傑作も、筋の単純な説明に還元すると、わざわざ劇にするほどでもない陳腐な話に見えてくる。たとえば、嫉妬深く若い妻を情熱的に愛する男が、友人の嘘や策略で、妻が別の友人とひそかに通じたと思い込む。実際には、中傷者は夫が自分の腕を正当に認めず、妻も自分を拒んだと考えるため、中傷している。激しい嫉妬のあまり、夫は無実の妻を殺し、次いで自分も死ぬ。過去百年のフランス、ドイツ、イタリア、イギリス、アメリカのどの劇だったか、五十本は思いつきそうだ。もちろん『オセロー』のあらすじである。傑作なのは、シェイクスピアがオセロー、イアーゴー、デズデモーナ、カシオをよく知り、人物の性格が互いに働きかけることで、一つ一つの場面をみごとに形づくらせたためだ。言い換えれば、目を引く劇的な状況が拾いものの宝であることには疑いがないが、そこから新しく何かを付け加えるものを展開できるかは、そこにいる人々を丹念に調べることにかかっている。そんな状況を生むために彼らはどういう人々でなければならないか。一人ずつではなく、その場面の条件のもとで引き合わされたときに、である。これがわかっていても、作家は彼らのそれまでの来歴へとさかのぼる作業をしなければ、その場面を通り抜けることも、そこからふさわしく生まれる後の場面に踏み出すこともできない。',['オセロー'])
ch('p012',9722,9757,'劇はあまりによく次のように組み立てられる。作家は、土地の色合いをふんだんに出せる場所を思いつく。酒場、ダンスホール、外洋航路の客船が入港する埠頭。そうした土地の色合いの大半が劇の本当の行為には欠かせないものではないと気づくかどうかはともかく、その背景を背にすれば必要で目を引く出来事を一つ二つ置けることには気づく。場面をどう扱うかおよそ決まっているので、その場の主要な人物や脇役を、使い切れないほど多くの材料から選べるぐらいよく知るところまで研究するかわりに、人物たちについていくのではなく、力ずくで人物を駆り立てて行ける方へ進む。人物を本当に大切にする劇作家がよく経験する、あのうれしい板挟みは、この人にはめったに訪れない。もとからしようと思ったことを選ぶか、想像の産物が実在するかのようになって場面を作者から取り上げ、はるかに豊かなものに形づくった、その場面を選ぶか、という板挟みである。［14］　状況だけに興味を持つ劇作家は、いちばん重要な場面に先立つ幕を形づくるときも、その肝心な場面を後で成立させられるような人物の条件ばかり探す。その結果、それまでの幕の大半は説明とおしゃべりになり、例として行為を見せてもささやかで説得力に欠ける。決定的な状況に無理やり押し入れられた人物に、どうやって自分からそこに至ったかを示すことは難しいからだ。真実に即した人物造形を求める劇作家に、中間の道はない。ある状況があれば、そこにいる人物から自然に生まれるものであるか、さもなければ最初に作者の頭にあった人物の方を、自然にその状況に合うようつくり直さねばならない。後の場合、中心となる状況の前後すべてを、作者が望むようにではなく、つくり直した人物が許すように練り直さなくてはならない。ある批評家がストランド街で有名な劇作家に会った。劇作家は心配そうだった。「どうしたんです」と批評家が尋ねた。「うまくいかないことでも？」「ええ。この前話した芝居と、女主人公にぴったりのあのすばらしい状況を覚えてますか？」「ええ。それで？」「ところがです！　私が何をどうしても、あの女、そこに入ってくれないんです。いまいましい。」「なぜ無理に入れるんです？」「なぜって、そうしなければあのすばらしい場面はおしまいですよ。」「それで？」「ああ、それで悩んでいるんです。譲りたくない、あの場面を失いたくない。だけどあいつの言い分は正しい。まったくそのとおりで、こっちが譲らなきゃならないとわかってるのが、つらいところで。」',['力ずくで'])
d['scope']['included'][0]['description_ja']='標題・刊記・著者序文、第1～6章本文と原注207件、第7章『ハムレット』比較と人物が状況を生むことの考察（電子翻刻9757行まで）を初稿収録。'
d['scope']['known_gaps'][0]['description_ja']='第7章の史劇論（電子翻刻9759行）以降、後付は未収録。『ネイサン・ヘイル』具体操作の1句（PG7893–7894）は限定非転記。引用の権利・原刊目次・図・一部注の頁参照先・全稿対照は未完。'
end=tt[tt.index("end=t[t.index('ranges={}'):]."):].replace("s['section_id']=='dt-c06'","s['section_id']=='dt-c07'").replace("ranges[i].startswith('dt-c06-orchids-r')","ranges[i].startswith('dt-c07-hamlet-table-')").replace('5955,8957','9356,9758').replace('==1591','==1734').replace('8956','9757').replace('8958','9759')
exec(end)

