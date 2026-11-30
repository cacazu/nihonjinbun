from pathlib import Path
from lxml import etree,html
w=Path(__file__).resolve().parent
t=(w/'append-baker-ch05-tables.py').read_text(encoding='utf8')
pre=t.split("compare('aitken-life")[0].replace('2a15ac5f99e69677409437c64ac555a570c46bf9b941f6b1f4d00eed3f7311e3','06da09330996318510acc34687f5505399ff90162be30994e997251019ea9523').replace("==839 and d['segments'][-1]['id']=='dt-c05-p55'","==964 and d['segments'][-1]['id']=='dt-c06-p04'").replace("sec='dt-c05'","sec='dt-c06'").replace("seg('dt-c05-'+i","seg('dt-c06-'+i")
exec(pre)
old='houghton-mifflin-1919'; oldurl='https://archive.org/details/dramatictechniqu00bake'
first=next(s for s in d['sources'] if s['id']==old)
first['edition']=first['edition'].replace('米国議会図書館蔵本','ボストン公共図書館蔵本').replace('、LCCN 19006514','。原刊書誌のLCCN 19006514')
first['description_ja']+=' 本文末521頁、索引の著者523頁・事項末531頁を現物画像で確認。索引後に出版社広告「FOR COLLEGE COURSES ON THE DRAMA」（無丁付）があるが電子版にはない。'
z=next(s for s in d['sources'] if s['id']==sid);z['description_ja']=z['description_ja'].replace('米議会図書館蔵1919年刊本','ボストン公共図書館蔵1919年刊本')
v=d['provenance']['edition_witnesses']
v.update(first_issue_collection='Boston Public Library',first_issue_archive_metadata='https://archive.org/metadata/dramatictechniqu00bake',first_issue_body_end=oldurl+'/page/521/mode/1up',first_issue_index_start=oldurl+'/page/523/mode/1up',first_issue_index_end=oldurl+'/page/531/mode/1up',first_issue_publisher_ad=oldurl+'/page/533/mode/1up',first_issue_back_matter_ja='索引末531頁の次に扉裏を経て版元広告（無丁付）がある。本文・索引の一部とはせず、原刊固有の後付として別レーンで照合・収録対象を確定。')
hfile=w/'theater-drama-36580.htm'; tree=html.parse(str(hfile)); node=tree.xpath('//p[normalize-space(text())="ORCHIDS"]')[0].getparent()
hsid='pg-36580-html'
if not any(s['id']==hsid for s in d['sources']):
 vals=next(s for s in d['sources'] if s['id']==sid)
 d['sources'].append(dict(id=hsid,role='intermediary',title='Dramatic Technique (HTML)',languages=['en'],url='https://www.gutenberg.org/files/36580/36580-h/36580-h.htm',edition='Project Gutenberg #36580 のHTML。表構造、本文中の原刊頁マーカーの確認用。',sha256=sha256(hfile.read_bytes()).hexdigest(),work_rights=dict(vals['work_rights']),transcription_rights=dict(vals['transcription_rights'])))
hs='https://www.gutenberg.org/files/36580/36580-h/36580-h.htm'
def later(z,p1,p2=None):
 cite(z,old,p1,p2)
 z['source_locations'][-1]['url']=oldurl+f'/page/{p1}/mode/1up'
def html_loc(z,node):
 z['source_locations'].append(dict(source_id=hsid,precision='block',xpath=tree.getpath(node),url=hs+'#page156'))
x=ch('orchids-heading',6039,6039,'蘭',kind='heading');later(x,156);html_loc(x,node.xpath('./p')[0])
x=ch('orchids-setting',6041,6043,'ストローン家の温室。ナタリーは花や植木のあいだを歩き回り、脇の卓の花瓶にその日飾る花を活けている。',['ストローン家の温室。ナタリーは花や植木のあいだを歩き回り、脇の卓の花瓶にその日飾る花を活けている。'],kind='paragraph',form='stage_direction')
later(x,156);html_loc(x,node.xpath('./p')[1])
rows=[
(6045,6091,
'ナタリー　（独り言）ああ、今朝は眠い。婚約者が隣に住んでるのはとてもいいけど、朝の二時か三時まで小説やら何やら書くのをやめてくれないなんて、まあ、思いやりがあるとは言えないわ。あの人の明かりがまっすぐ目に差し込んで、私が眠れないと気づいてくれてもいいのに。まあ、メアリーがまたどの花瓶にもスズランを挿してる。蘭があるんだから、あれをあちこちに置くなんていやよ。花に香りなんて要らないわ。目を楽しませるためのものなんだから。（しおれたスズランを傍らの籠に放り込み、代わりに切ったばかりの蘭を活ける。）トムは［トムって誰？　兄弟、それとも婚約者？］蘭ばかり飾るといつも文句をつけるから、機嫌を取るためメアリーがほかの花を置いたのね。［ではメアリーとは誰？　女中、姉妹、女友だち、それともトムの婚約者？］今度来たら昨夜のことをどうしてもあの人に言わなくちゃ。明かりだけでも迷惑なのに、おまけに窓から銃を撃たれちゃたまらない。いつもホープフルを引っかく、あの嫌なやせ猫を撃ったに違いない。［ホープフルは猫、犬、それとも幼い妹？］トムがあんなことをするなら、あの子［ホープフル、それともやせ猫？］を家の中に入れといてよかったわ。まあ、また違う花ばさみだわ。（ベルを鳴らす。女中が入る。）メアリー、もう一つの花ばさみを持ってきて。それからメアリー、今朝ホープフルはどこ？　見てないわよ。',
'ナタリー　（独り言）ああ、今朝は眠い。婚約者が隣に住んでるのはとてもいいけど、（トムが）朝の二時、三時まで小説やら何やら書くのをやめてくれないなんて、まあ、思いやりがあるとは言えないわ。あの人の明かりがまっすぐ目に差し込んで、私が眠れないと気づいてくれてもいいのに。まあ、（あの女中が）またどの花瓶にもスズランを挿してる。蘭があるんだから、あれをあちこちに置くなんていやよ。花に香りなんて要らないわ。目を楽しませるためのものなんだから。（しおれたスズランを傍らの籠に放り込み、代わりに切ったばかりの蘭を活ける。）トムは蘭ばかり飾るといつも文句をつけるから、機嫌を取るためメアリーがほかの花を置いたのね。今度来たら昨夜のことをどうしても（トム・ハモンドに）言わなくちゃ。明かりだけでも迷惑なのに、おまけに窓から銃を撃たれちゃたまらない。いつもホープフルを引っかく、あの嫌なやせ猫を撃ったに違いない。トムが（猫に）あんなことをするなら、（ホープフルを）家の中に入れといてよかったわ。まあ、また違う花ばさみだわ。（ベルを鳴らす。女中が入る。）メアリー、もう一つの花ばさみを持ってきて。それからメアリー、今朝ホープフルはどこ？　見てないわよ。'),
(6093,6094,'メアリー　子猫のことですか、ストローンお嬢様？','メアリー　子猫のことですか、ストローンお嬢様？'),
(6096,6096,'ナタリー　ええ、そうよ。','ナタリー　ええ、そうよ。'),
(6098,6100,'メアリー　あの、あの、今朝は入ってきていません。（立ち去ろうとする。）','メアリー　あの、あの、今朝は入ってきていません。（立ち去ろうとする。）'),
(6102,6105,'ナタリー　戻りなさい、メアリー。話してる途中で行っちゃだめよ。まったく見ていないの？','ナタリー　戻りなさい、メアリー。話してる途中で行っちゃだめよ。まったく見ていないの？'),
(6107,6110,'メアリー　あの、はい、お嬢様。いえ、パーキンズが［別の女中、執事、それとも牛乳屋？］見つけまして……つまり……','メアリー　あの、はい、お嬢様。いえ、（執事が）見つけまして……つまり……'),
(6112,6112,'ナタリー　（いらだって）それで？','ナタリー　（いらだって）それで？'),
(6114,6122,'メアリー　昨夜の銃声です、お嬢様。つまり、あれが原因かと。いえ、パーキンズが見つけたときはたしかに庭の反対側にいまして、あいだには塀も路地もあります。でも、ハモンド様は上の階の窓から撃っていらしたので……','メアリー　昨夜の銃声です、お嬢様。つまり、あれが原因かと。いえ、パーキンズが見つけたときはたしかに塀の反対側にいまして、あいだには塀も路地もあります。でも、ハモンド様は上の階の窓から撃っていらしたので……'),
(6124,6125,'ナタリー　（すかさず）ホープフルに何かあったの？','ナタリー　（すかさず）ホープフルに何かあったの？'),
(6127,6127,'メアリー　あの、あの、パーキンズが……','メアリー　あの、あの、パーキンズが……'),
(6129,6129,'（パーキンズ登場。）','（パーキンズ登場。）'),
(6131,6133,'パーキンズ　（小声で）たったいまきちんと埋めましたよ、お嬢様。（声を上げて）ハモンド様。','パーキンズ　（小声で）たったいまきちんと埋めましたよ、お嬢様。（声を上げて）（ハモンド様。）'),
(6135,6136,'（メアリーとパーキンズ退場［原文では単数形］。トム・ハモンド登場。）','（メアリーとパーキンズ退場。トム・ハモンド登場。）')
]
paper=[(156,157),(157,None),(157,None),(157,None),(157,None),(158,None),(158,None),(158,None),(158,None),(158,None),(158,None),(158,None),(158,None)]
ws=[e for e in node.xpath('./table/tr')]
def norm(s):
 return ' '.join(s.replace('’',"'").replace('‘',"'").replace('—','--').replace('_','').split())
group=[]
for i,((a,b,j1,j2),line,(pa,pb)) in enumerate(zip(rows,ws,paper),1):
 parts=[re.split(r' {2,}',z.strip(),maxsplit=1) for z in ls[a-1:b]]
 sc=[['',''] if not x else x+[''] if len(x)==1 else x for x in parts]
 for side,(j,td) in enumerate(zip((j1,j2),line.xpath('./td'))):
  raw=' '.join(z[side] for z in sc if z[side])
  tv=html.fragment_fromstring(etree.tostring(td,encoding='unicode'))
  for e in tv.xpath('.//span[contains(@class,"pagenum")]'):e.drop_tree()
  assert norm(raw)==norm(tv.text_content()),(i,side,raw,tv.text_content())
  src=raw.replace('_','')
  key=f'dt-c06-orchids-r{i:02}-c{side+1}'
  z=dict(id=key,section_id='dt-c06',kind='table_cell',source_kind='stage_direction' if i in (11,13) else 'dialogue',origin='source',source_text=src,source_languages=['en'],source_locations=[dict(source_id=sid,precision='line',line_start=a,line_end=b)],translation_ja=j,translation_status='draft')
  later(z,pa,pb);html_loc(z,td)
  em=[]
  for m in re.finditer(r'_([^_]+)_',raw):
   x=len(raw[:m.start()].replace('_',''))
   em.append(dict(side='source',kind='emphasis',span=span(src,m[1],x)))
  if em:z['annotations']=em
  d['segments'].append(z)
  group.append(dict(segment_id=key,row=i,column=side+1))
assert len(group)==26
d['groups'].append(dict(id='dt-c06-orchids',kind='table',members=group,separator='\n',description_ja='原刊156–158頁。左欄は作者名を記さない台本例の冒頭とベイカーの角括弧による疑問、右欄は情報を補った比較用の版。右欄の丸括弧の加筆と、両版の台詞を区別。'))
d['provenance']['orchids_rights_pending']=dict(source_lines=[6039,6136],first_printing_pages=[156,157,158],note_ja='無署名で掲載された劇の始めと比較稿。初刊の掲載は確認できるが、左欄台本の著者・原発表およびベイカーへの許諾の個別記録は未確認。草稿の保留事項。')
ch('p05',6138,6142,'左欄では、登場人物のほぼ誰もが、初めて言及されるときには何者かわからない。つまり、この文章は明快さの第一条件を満たさない。しばらくのあいだ、誰が誰で、互いにどんな関係かがわからないのだ。右欄では、ほんの少し変えるだけでこの欠点がなくなる。')
ch('p06',6144,6152,'だから登場人物が誰であるかは、できるだけ早くわからせること。「ジョン・ポール・ジョーンズ、提督の礼装で登場」と書いても、舞台で本人の素性がわかるまで、作家の筆がそのまましばらく先へ進んでしまうことはよくある。衣装や扮装により名の知れた歴史上の人物として見分けがつくか、登場に先立って入念に示した情報から誰かわかるのでなければ、新たに出てくる人物はことごとく、まるで知らない人だ。その人物が誰で、物語にどうかかわるのか、すぐに明らかにしなければならない。次の戯曲の書き出しは、人物の示し方がうまくいかないとどんな曖昧さが生まれるか、そのもう一つの例である。')
d['scope']['included'][0]['description_ja']='標題・刊記・著者序文、第1～5章本文・原注全141件、第6章冒頭と『蘭』の左右比較全26枠（電子翻刻6152行まで）を連続して初稿収録。第5章の原刊4表を含む。'
d['scope']['known_gaps'][0]['description_ja']='第6章の劇例ANNE（電子翻刻6154行）以降と後付は未収録。原刊目次・図、無記名劇例および改訳・諸引用の出典と利用条件、全稿対照は未完。'
end=t[t.index('ranges={}'):].replace("s['section_id'] =='dt-c05'","s['section_id']=='dt-c06'").replace("ranges[i].startswith('dt-c05-table-')","ranges[i].startswith('dt-c06-orchids-r')").replace('range(4575,5729)','range(5955,6153)').replace('==890','==994').replace('through line 5728; next 5730','through line 6152; next 6154')
exec(end)
