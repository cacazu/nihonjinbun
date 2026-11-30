
from pathlib import Path
from lxml import etree,html
w=Path(__file__).resolve().parent
tt=(w/'append-baker-ch06-chains-rostand-fritz.py').read_text(encoding='utf8')
exec(tt[:tt.index("cs='baker")].replace('cf8b7042cac83e3b9ef088ba1aefc649ad7a3f5c2599495679dd2d4623032d49','4d7cec7662760d63d366ee18691f6cb587f519e63d65c0b9648f8981e87f1181').replace("==1538 and d['segments'][-1]['id']=='dt-c06-p109'","==1609 and d['segments'][-1]['id']=='dt-c06-p122'"))
original='wilde-windermere-london-1893'; acting='anglin-windermere-acting-1914'; ib='ibsen-workshop-1911'; ey='sigurjonsson-eyvind-schanche-1916'; bpl='houghton-mifflin-1919'
compare(acting,'Lady Windermere’s Fan: Margaret Anglin production prompt script','en','https://archives.nypl.org/the/18362','Margaret Anglin papers（Billy Rose Theatre Division, New York Public Library）、*T-Mss 2010-003、シリーズ II「Prompt scripts」、Lady Windermere’s Fan, 1914。','ベイカー第6章229–231頁の上演版二例を確認。所蔵目録に1914年の上演台本が載るが、現物およびベイカー引用との同一性、改作部分の日本の保護期間・戦時加算は未確認。アンリンは1958年没、1911年米国籍取得（NYPL）。',status='unknown',jurisdiction='米国の1919年刊引用箇所と、別個の上演稿に対する判断を区別')
compare(ib,'From Ibsen’s Workshop: Notes, Scenarios, and Drafts of the Modern Plays','en','https://archive.org/details/collectedhenrik11ibse','Henrik Ibsen、A. G. Chater英訳、William Archer編、Charles Scribner’s Sons、ニューヨーク、1911年。ベイカー原注[66]は8頁。','イプセン1906年没・英訳1911年米国刊。英訳者の寄与と日本の保護期間・戦時加算は別途確認。',status='unknown',jurisdiction='米国保護期間満了、日本の英訳は確認中')
compare(ey,'Modern Icelandic Plays: Eyvind of the Hills; The Hraun Farm','en','https://www.gutenberg.org/ebooks/21937','Jóhann Sigurjónsson、Henninge Krohn Schanche英訳、American-Scandinavian Society、ニューヨーク、1916年。','1916年刊英訳の書誌を確認。ここでは題名・構成の評のみ。',status='unknown',jurisdiction='米国刊英訳、日本の保護期間は利用範囲に応じ別途')
for z in [q for q in d['segments'] if q['id']=='dt-c06-p122']:
 z['translation_ja']=z['translation_ja'].replace('ウィンダミア夫人','ウィンダミア卿夫人')
 for a in z.get('annotations',[]):
  if a['side']=='translation':a['span']=span(z['translation_ja'],a['span']['exact'].replace('ウィンダミア夫人','ウィンダミア卿夫人'))
def nrm(s): return ' '.join(s.replace('’',"'").replace('‘',"'").replace('—','--').replace('_','').split())
def rawcol(a,b,side):
 parts=[]
 for ln in ls[a-1:b]:
  nm=re.match(r'^(.+?\S) {2,}(\S.*)$',ln)
  if nm: ss=nm.group(side)
  elif len(ln)-len(ln.lstrip())>10:ss=ln if side==2 else ''
  else:ss=ln if side==1 else ''
  if ss.strip():parts.append(ss.strip())
 return ' '.join(parts)
hs='https://www.gutenberg.org/files/36580/36580-h/36580-h.htm'
tree=html.parse(str(w/'theater-drama-36580.htm'))
def tbl(key,idx,rows,page,ref,desc):
 tab=tree.xpath('/html/body/table')[idx-1]
 nodes=tab.xpath('./tr')
 assert len(nodes)==len(rows)
 group=[]
 for i,(row,element) in enumerate(zip(rows,nodes),1):
  for side,((a,b,j,f),td) in enumerate(zip(row,element.xpath('./td')),1):
   raw=rawcol(a,b,side).replace('good- bye','good-bye');src=raw.replace('_','')
   dup=html.fragment_fromstring(etree.tostring(td,encoding='unicode'))
   for e in dup.xpath('.//a[starts-with(@href,"#ft")]'):
    e.text='['+e.text_content()+']'
    for child in list(e):e.remove(child)
   assert nrm(src)==nrm(dup.text_content()),(i,side,src,dup.text_content())
   ix=f'dt-c06-{key}-r{i:02}-c{side}'
   en='Oscar Wilde' if side==1 else 'Oscar Wilde; Margaret Anglin (acting arrangement)'
   ja='オスカー・ワイルド' if side==1 else 'オスカー・ワイルド（マーガレット・アングリン上演編）'
   z=dict(id=ix,section_id=sec,kind='table_cell',source_kind=f,origin='source',source_text=src,source_languages=['en'],source_locations=[dict(source_id=sid,precision='line',line_start=a,line_end=b),dict(source_id='pg-36580-html',precision='block',xpath=tree.getpath(td),url=hs+f'#page{page}'),dict(source_id=bpl,precision='page',printed_page=str(page),url=f'https://archive.org/details/dramatictechniqu00bake/page/{page}/mode/1up')],translation_ja=j,translation_status='draft')
   cite(z,original if side==1 else acting)
   whole(z,ja,en,'ベイカーが並列に掲載した原作の欄。' if side==1 else 'ベイカーが原作と対照して掲載した上演編の欄。',f'[{ref}]' if f'[{ref}]' in src else None,f'［{ref}］' if f'［{ref}］' in j else None)
   em=[]
   for m in re.finditer(r'_([^_]+)_',raw):
    xx=len(raw[:m.start()].replace('_',''));em.append(dict(side='source',kind='emphasis',span=span(src,m[1],xx)))
   if em:z['annotations']=em
   d['segments'].append(z)
   group.append(dict(segment_id=ix,row=i,column=side))
 d['groups'].append(dict(id='dt-c06-'+key,kind='table',members=group,separator='\n',description_ja=desc))
dlg='dialogue'; stage='stage_direction'
name='パーカー　アーリン夫人です。'; greet='アーリン夫人　（舞台中央。）またお目にかかりましたね、ウィンダミア卿。'
move='（ウィンダミア卿はぎくりとする。アーリン夫人が入る。たいへん美しい装いで、実に堂々としている。ウィンダミア卿夫人は扇をぎゅっと握りしめ、ついで床に落とす。アーリン夫人に冷ややかに会釈する。アーリン夫人はにこやかに会釈を返し、すいと部屋に入ってくる。）'
fan='ダーリントン卿　扇をお落としですよ、ウィンダミア卿夫人。'; hand='（拾い上げ、夫人に渡す。）'
compliment='お優しい奥さま、なんて魅力的なんでしょう！　絵のようですわ！'
warn='ウィンダミア卿　（小声で。）あなたが来るなんて、ひどく無分別だ！'
ans='アーリン夫人　（微笑んで。）私が生まれてこの方したうちで、いちばん賢いことですわ。'
demand='それはそうと、今晩は私に大いに気を配っていただかなくちゃ。'
tbl('windermere-table-act2',13,[
((9058,9058,name,dlg),(9058,9058,name,dlg)),
((9060,9069,move,stage),(9060,9069,move,stage)),
((9071,9073,fan,dlg),(9071,9072,greet,dlg)),
((9074,9075,hand,stage),(9074,9076,fan,dlg)),
((9078,9081,greet+compliment,dlg),(9078,9079,hand,stage)),
((9083,9085,warn,dlg),(9083,9085,warn,dlg)),
((9087,9091,ans+demand,dlg),(9087,9093,ans+compliment+demand+'［63］',dlg))
],230,63,'『ウィンダミア卿夫人の扇』第2幕。原刊230頁の左欄（ワイルド）と右欄（マーガレット・アングリン上演編）。左右の違いは台詞・ト書きの順序。')
ch('p123',9095,9101,'次の抜粋では、「これからも子どものないままでいたいのです」がなくなり、「おっしゃるとおり、私は二十年、子どもなしで生きてきました」の位置が変わったため、女優が台詞のもっとも強い頂点へと上りつめられることに注意してほしい。「あまりにもつらかったのです」と言うところである。長年の経験から言葉が担う感情の価値にたいへん敏感になったアングリン嬢は、ここでは作者自身よりうまく文章を並べている。')
ask='ウィンダミア卿　朝からここに来るとはどういうことです？　何のつもりですか？'; seat='（舞台中央左へ移動し、腰を下ろす。）'
sp='アーリン夫人　（皮肉を含んだ声で。）いとしい娘にお別れを言いにですよ、もちろん。（ウィンダミア卿は怒って下唇をかむ。アーリン夫人は彼を見て、声も態度もまじめになる。その言葉の響きには深い悲しみがある。一瞬、彼女は本当の自分を見せる。）ああ、娘を抱いて泣き、私が何者か打ち明けるお涙頂戴の場面など、あるとは思わないでくださいね。そんなことをするつもりはありません。母親役を演じたいなどという気はないんです。'
n='おっしゃるとおり、私は二十年、子どもなしで生きてきました。'; finally_='生涯に一度だけ、母親の気持ちがわかりました。それが昨晩です。恐ろしい気持ちでした。つらくて、あまりにもつらかったのです。'
tbl('windermere-table-act4',14,[
((9103,9105,ask,dlg),(9103,9105,ask,dlg)),
((9107,9107,seat,stage),(9107,9107,seat,stage)),
((9109,9132,sp+finally_+n+'これからも子どものないままでいたいのです。',dlg),(9109,9131,sp+n+finally_+'［64］',dlg)),
],231,64,'『ウィンダミア卿夫人の扇』第4幕。原刊231頁。左欄（ワイルド）と右欄（マーガレット・アングリン上演編）で独白の結句が異なる。')
ch('p124',9134,9153,'十八世紀のある劇場支配人は、『悪口学校』の上演で、屏風が倒れてティーズル夫人が姿を現すところに合わせ、舞台袖で色つきの火を上げさせた。だがねらった効果は出なかった。観客にとっては屏風が倒れることこそ頂点だと思ったからである。もちろん実際には、ティーズル夫人に聞こえていると知りながら観客が台詞に耳を傾ける楽しみが、面白さの主な源である。頂点をつくるのは、屏風の陰にいたのが本当は誰かを知ったピーター卿のうろたえぶりだ。そのうろたえは赤い火を背景にしても強まりはしない。『ハムレット』の末尾は動きが入り組むが、上演の幕を切るのは、ハムレットが致命傷を負ったところではない。「あとは沈黙」の台詞か、フォーティンブラスの兵士たちがハムレットの亡骸を盾に載せ、行進して退場するところである。直前にいくら騒がしく感情があふれたとしても、その台詞や、ひざまずく廷臣たちの間を進む葬列の方が、観客にとっていっそう強い頂点となることは、経験が証明している。要するに、一場面や一幕の感情に対するこちらの思いを、観客も自分の思いとして受け取ったと確信できるとき以外は、どこが頂点かは観客が決める。疑わしいときにはいつでも、過去に観客に接した経験と、いまの観察から、頂点がどこにあるのかを決めなくてはならない。',['悪口学校','ハムレット'])
ch('p125',9155,9159,'これらの例をすべて見れば、頂点を見つけるただ一つの法則は明らかだろう。どんな観客に向けて劇を書くのかをはっきり理解し、その観客が登場人物に対して作者の望む共感を持つようにする。それができれば、作者にとってその場面の頂点と思える箇所が、観客にとっても頂点になると確信してよい。')
q=ch('p126',9161,9167,'したがって劇の運びは、明瞭さ、統一、強調、サスペンスと頂点をとらえる的確な感覚にかかっている。『ハムレット』の最後の場のように一貫して上昇することもあれば、シーグルヨウンソンの『山のエイヴィンド』［65］や、サー・アーサー・ピネロの『陽気なクェックス卿』のように波を描いて進むこともある。いずれも感情的な関心が高まって純粋な頂点に達し、新たに進み出すため途中まで後退し、それからいっそう強い頂点へ向かう。',['ハムレット','山のエイヴィンド','陽気なクェックス卿']);cite(q,ey)
q=ch('p127',9169,9175,'劇作家志望者が、作品の釣り合いを取り、明瞭さと強調と運びを正しく展開することを心得ているなら、イプセンの言葉をそのまま言える。「五幕の劇を一つ、たったいま書き終えたところだ。といっても粗稿である。これから書き込み、人物とその語り方に一人ずつ、もっと力を入れて個性を与えることになる。」［66］　いよいよ人物の描写と台詞を練り上げられるのである。')
cite(q,ib,8)
att(q,'"','"[66]','五幕の劇を一つ、たったいま書き終えたところだ。といっても粗稿である。これから書き込み、人物とその語り方に一人ずつ、もっと力を入れて個性を与えることになる。','ヘンリック・イプセン（A・G・チェイター英訳）','Henrik Ibsen; A. G. Chater (English translation)','ベイカー原注[66]が1911年刊From Ibsen’s Workshop p.8を典拠とする。')
d['scope']['included'][0]['description_ja']='標題・刊記・著者序文、第1～5章本文・原注全141件、第6章本文全体（電子翻刻9175行まで）を連続して初稿収録。第6章の左右対照は『蘭』と『ウィンダミア卿夫人の扇』2表。'
d['scope']['known_gaps'][0]['description_ja']='第6章原注66件（電子翻刻9178行）以降と後付は未収録。『ネイサン・ヘイル』具体操作の1句（PG7893–7894）は限定非転記。引用の権利・原刊目次・図・全稿対照は未完。'
end=tt[tt.index("end=t[t.index('ranges={}'):]."):].replace("ranges[i].startswith('dt-c06-orchids-r')","ranges[i].startswith(('dt-c06-orchids-r','dt-c06-windermere-table-'))").replace('8957','9176').replace('==1591','==1634').replace('8956','9175').replace('8958','9178')
exec(end)

