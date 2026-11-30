from pathlib import Path
w=Path(__file__).resolve().parent
t=(w/'append-baker-ch05-tables.py').read_text(encoding='utf8')
pre=t.split("compare('aitken-life")[0].replace('2a15ac5f99e69677409437c64ac555a570c46bf9b941f6b1f4d00eed3f7311e3','42bbe02459889dba8b77711aa11c90773cd6e48ec7e7b4d4118eac16c778e79e').replace("==839 and d['segments'][-1]['id']=='dt-c05-p55'","==1052 and d['segments'][-1]['id']=='dt-c06-haup-lonely-05'").replace("sec='dt-c05'","sec='dt-c06'").replace("seg('dt-c05-'+i","seg('dt-c06-'+i")
exec(pre)
au='davis-farces-scribner-1906'
compare(au,'Farces: The Dictator; The Galloper; “Miss Civilization”','en','https://archive.org/details/farcesdictatorga00daviiala','Richard Harding Davis、Charles Scribner’s Sons、ニューヨーク、1906年。原注[6]が挙げる “The Galloper” 第1幕。','著者デイヴィス1916年没、1906年米国刊。英語原作の保護期間は満了。印刷本の画像は対照用。','https://ead-pdfs.library.yale.edu/1868.pdf',jurisdiction='日本・米国')
for k in range(1,12):
 x=next(s for s in d['segments'] if s['id']==f'dt-c06-gregory-moon-{k:02}')
 n=next(v for v in x['source_locations'] if v['source_id']=='dickinson-chief-contemporary-1915')
 n.update(precision='page',printed_page='227')
v=next(s for s in d['sources'] if s['id']=='dickinson-chief-contemporary-1915')
v['description_ja']='冒頭227頁の本文を照合。1915年版は著者の許可を得て転載と明記する。その旧版への許諾は現版へ承継されるとの意味ではない。'
v=next(s for s in d['sources'] if s['id']=='hauptmann-domestic-v3-1914')
v['url']='https://archive.org/details/dramaticworksofg03haup/page/265/mode/1up'
v['description_ja']='1914年刊現物の扉・目次でMary Morison訳と確認でき、デジタル版で当該五発話を照合。英訳者の歿年は未確認。'
d['provenance']['mary_morison_authority']='https://ci.nii.ac.jp/author/DA14040116?l=en'
ch('p12',6373,6375,'リチャード・ハーディング・デイヴィスの『疾駆する男』では、舞台装置が示さなくても、観客が耳にするものから、アテネのホテルが舞台だとわかる。',['疾駆する男'])
rows=[
(6377,6381,'幕が上がる前、鼓笛隊の軽快な行進曲と人々の歓声が聞こえる。奥の左手から聞こえ、幕が上がったあともしばらく続く。楽隊が連隊とともに通り過ぎ、通りを進んでいったように、しだいに音が薄れてゆく。','stage_direction'),
(6383,6400,'アンスラザーは卓の右手前の角に腰をかけ、その角の椅子に右足を乗せている。パリの『ニューヨーク・ヘラルド』を読み、紙巻きたばこをくゆらせている。物腰のよい、軍人風の姿の若者。灰色の綾織地の乗馬ズボン、黄褐色の乗馬靴、粗いツイードのノーフォーク・ジャケット。白い布帯を巻いたつば広帽は脇の卓の上。グリッグスは庭へ開く窓の端に立ち、左手の外を見ている。手に手帳を持って、何かを書き留める。通り過ぎる兵隊を見ているという設定。眼鏡をかけた四十歳ほどの小柄な気取り屋。英陸軍士官のものに似たカーキ色の軍服を着ているが、ボタンは骨製。左胸は従軍章の略綬でいっぱいだ。先の尖った顎ひげと口ひげの若いヒューイットがグリッグスの左に立ち、やはり左手の外を見ている。カーキ色のノーフォーク型上着と乗馬ズボン、帆布の米陸軍式脚絆と黄褐色の靴。卓には彼のつば広帽とグリッグスのカーキ色のヘルメット。','stage_direction'),
(6402,6404,'オマリー大尉が右から入る。ギリシア陸軍士官の軍服を着た、颯爽とした若いアイルランド人。アンスラザーの右で止まり、敬礼する。','stage_direction'),
(6406,6407,'オマリー大尉　失礼、外人部隊のオマリー大尉といいます。外国の従軍記者の方でしょうか？','dialogue'),
(6409,6409,'アンスラザー大尉　そうです。','dialogue'),
(6411,6412,'オマリー大尉　（名刺を見せる。）失礼、こちらはあなたの名刺ですか？','dialogue'),
(6414,6414,'アンスラザー大尉　（名刺を読む。）「カーク・ウォーレン様」。いいえ。','dialogue'),
(6416,6416,'オマリー大尉　ウォーレン氏がこのホテルにいるか、ご存じですか？','dialogue'),
(6418,6419,'アンスラザー大尉　存じません。昨夜アテネへ着いたばかりでして。','dialogue'),
(6421,6421,'オマリー大尉　（敬礼し、左へ去りながら。）ありがとうございます。','dialogue'),
(6423,6423,'（左へ退場。）［6］','stage_direction')
]
g=[]
for i,(a,b,j,f) in enumerate(rows,1):
 x=ch(f'galloper-{i:02}',a,b,j,form=f)
 cite(x,au);whole(x,'リチャード・ハーディング・デイヴィス','Richard Harding Davis','ベイカー原注[6]、Scribner刊1906年『ファルス集』収載「The Galloper」第1幕。','[6]' if i==len(rows) else None,'［6］' if i==len(rows) else None)
 g.append(dict(segment_id=x['id']))
d['groups'].append(dict(id='dt-c06-galloper-actors',kind='quotation',members=g,separator='\n',description_ja='『疾駆する男』の幕開け。音響・衣装・所作と台詞により観客へ場所を知らせる劇例。'))
ch('p13',6425,6429,'しかし作者は、この前に舞台装置を丹念に記述していた。額縁の「金文字で書かれたギリシア語」や遠くに見えるアクロポリスは、この場所を特定する手がかりになるだろう。それでも、手がかりが通じない危険は冒さず、いま引いた部分を加えたのだ。')
x=ch('galloper-setting',6431,6458,'アテネのホテル・アングルテールの閲覧室。広く晴れやかな印象で、日当たりがよく、天井は高い。奥の壁のほぼ全幅に庭へ開くフランス窓。窓の外に緑色の鉢桶に植えた草木があり、その上に緑と白の縞の日よけが張られている。閲覧室の主な出入口は左の壁のかなり手前にある幅広の戸で、ホテルの玄関広間に開く。この戸を通して広間の一部が見え、白黒のタイル床に船旅用のトランクや帽子箱がうず高く積まれている。右の壁にも、やはり舞台のかなり手前に戸がある。ホテルの廊下へ開くものとする。その戸より手前の壁に沿って書き物机と椅子。奥の壁に沿って、右の壁とフランス窓の間に同じような書き物机。舞台の左には図書室用の長机がある。短辺を客席に向け、深緑の毛織の敷布をかけ、各国の雑誌や挿絵入り新聞を並べてある。卓を囲むのは曲げ木の椅子。その手前の端の両側にも一脚ずつある。その二脚のうち卓の左の椅子は、左の戸から五フィート以内。壁は膠性の塗料で明るい冷たい灰色に塗り、約四フィートの高さまで黒いオーク材の腰板を張ってある。アクロポリスとギリシア古典彫刻の写真が壁に掛かり、写真の黒い額縁には商店主の名前が金のギリシア文字で入っている。床には灰色の粗布を敷く。フランス窓から見える背景幕には、ホテルの庭。その向こうに公園の木々と、高いところにアクロポリス。照明は五月の明るい朝の光。',form='stage_direction'); cite(x,au)
whole(x,'リチャード・ハーディング・デイヴィス','Richard Harding Davis','同じ第1幕のト書き。本文上この位置で引用される。')
ch('p14',6460,6466,'場所と時代を明記するかを判断する基準は、「プログラムにあるか」でも、「舞台装置や衣装から頭を働かせれば見当がつくか」でもない。まず「場所や時代、またはその両方が、いくらかでも劇の行為を決めているか」。次に「芝居が進んでも、理解力のある観客が場所や時代を曖昧にしかつかめない場合があるか」。いずれかの答えが「はい」なら、台本で明らかにしておくのが最も賢明である。')
d['scope']['included'][0]['description_ja']='標題・刊記・著者序文、第1～5章本文・原注全141件、第6章冒頭の登場人物・時代・場所と劇例（電子翻刻6466行まで）を連続して初稿収録。第5章原刊4表および第6章『蘭』比較枠を含む。'
d['scope']['known_gaps'][0]['description_ja']='第6章の人物関係と背景の説明（電子翻刻6468行）以降と後付は未収録。原刊目次・図・引用の利用条件と全稿対照は未完。'
end=t[t.index('ranges={}'):].replace("s['section_id'] =='dt-c05'","s['section_id']=='dt-c06'").replace("ranges[i].startswith('dt-c05-table-')","ranges[i].startswith('dt-c06-orchids-r')").replace('range(4575,5729)','range(5955,6467)').replace('==890','==1067').replace('through line 5728; next 5730','through line 6466; next 6468')
exec(end)
