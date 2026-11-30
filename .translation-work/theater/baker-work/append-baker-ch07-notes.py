
from pathlib import Path
w=Path(__file__).resolve().parent
tt=(w/'append-baker-ch06-chains-rostand-fritz.py').read_text(encoding='utf8')
exec(tt[:tt.index("cs='baker")].replace('cf8b7042cac83e3b9ef088ba1aefc649ad7a3f5c2599495679dd2d4623032d49','7716e24a192f547ccb4bc0e41e44018eeaa8dfbac35e5bb1defa47529803c389').replace("==1538 and d['segments'][-1]['id']=='dt-c06-p109'","==2275 and d['segments'][-1]['id']=='dt-c07-p072'").replace('dt-c06','dt-c07'))
rows=[
('『ヒックの隅』を除くすべてについて、J・M・マンリー『シェイクスピア以前の演劇見本集』全二巻を参照。ジン社、ボストン。『ヒックの隅』はT・ホーキンズ編『イギリス演劇の起源』第1巻。クラレンドン・プレス、オックスフォード。',['ヒックの隅','シェイクスピア以前の演劇見本集','ヒックの隅','イギリス演劇の起源']),
('『人それぞれの気質』序幕。マーメイド叢書、またはエヴリマンズ・ライブラリー。',['人それぞれの気質'],'jonson-every-man-out-humour'),
('『二つの愛と一つの命』『仮釈放の男』『リヨンの貴婦人』を参照。すべてサミュエル・フレンチ社、ニューヨーク刊。',['二つの愛と一つの命','仮釈放の男','リヨンの貴婦人']),
('ベル・レットル叢書。F・E・シェリング編、D・C・ヒース社。またはマーメイド叢書第3巻、エヴリマンズ・ライブラリー。',[]),
('マーメイド叢書第2巻。チャールズ・スクリブナーズ・サンズ社、ニューヨーク。',[]),
('『戯曲の書き方』376、378頁。スモール・メイナード社、ボストン。',['戯曲の書き方'],'archer-play-making-1912',376,378),
('『戯曲集』。チャールズ・スクリブナーズ・サンズ社、ニューヨーク。',['戯曲集']),
('ウォルター・H・ベイカー社、ボストン。W・ハイネマン社、ロンドン。',[]),
('「演劇についてのいくつかの陳腐な話」。『アトランティック・マンスリー』1909年12月号。',['演劇についてのいくつかの陳腐な話','アトランティック・マンスリー'],'galsworthy-atlantic-1909'),
('『デヴォンシャー本のハムレット』第1幕、9～10頁。',['デヴォンシャー本のハムレット'],'hamlet-devonshire-timmins-1860',9,10),
('ウィリアム・ハズリット『演劇論集』。',['演劇論集'],'hazlitt-dramatic-essays'),
('N・ハプグッド『アメリカの舞台』81～82頁。マクミラン社。',['アメリカの舞台']),
('「演劇についてのいくつかの陳腐な話」。『アトランティック・マンスリー』1909年12月号。',['演劇についてのいくつかの陳腐な話','アトランティック・マンスリー'],'galsworthy-atlantic-1909'),
('『ハーミストンのウィア』についてのスティーヴンソンからの引用、243頁参照。',['ハーミストンのウィア']),
('レッシング『ハンブルク演劇論』324頁。ボーン版。',['ハンブルク演劇論'],'lessing-zimmern-bohn-1890',324),
('ベル・レットル叢書。A・H・ソーンダイク編。D・C・ヒース社、ボストンおよびニューヨーク。',[],'beaumont-fletcher-maids-tragedy'),
('両戯曲ともマーメイド叢書。チャールズ・スクリブナーズ・サンズ社、ニューヨーク。',[]),
('チャールズ・ギルドン『新・稽古、または若きベイズ』。1714～15年。',['新・稽古、または若きベイズ'],'gildon-new-rehearsal-1715'),
('W・P・イートン『ニュー・シアターにて』189～192頁。スモール・メイナード社、ボストン。',['ニュー・シアターにて'],'eaton-new-theatre-1910',189,192),
('同書、47～48頁。',['同書'],'eaton-new-theatre-1910',47,48),
('『ハンブルク演劇論』238頁。ボーン版。',['ハンブルク演劇論'],'lessing-zimmern-bohn-1890',238),
('ウォルター・H・ベイカー社、ボストン。W・ハイネマン社、ロンドン。',[],'pinero-profligate-printed'),
('P・V・ストック社、パリ。翻訳版はJ・W・ルース社（ボストン）刊。',[]),
('ウォルター・E・ベイカー社、ボストン。W・ハイネマン社、ロンドン。',[],'pinero-big-drum-1915'),
('『ヘンリック・イプセン書簡集』437頁。',['ヘンリック・イプセン書簡集'],'ibsen-laurvik-morison-letters-1905',437),
('『ジョルジュ公爵夫人』「読者へ」。カルマン＝レヴィ社、パリ。',['ジョルジュ公爵夫人','読者へ'],'dumas-fils-princesse-1877'),
('『著作集』第7巻、320頁。ガルニエ兄弟社、パリ。',['著作集'],'diderot-oeuvres-vii-garnier',320),
('W・アーチャー『1893年の演劇界』46～47頁。ウォルター・スコット社、ロンドン。',['1893年の演劇界'],'archer-theatrical-world-1893',46,47),
('マクミラン社、ニューヨーク。',[]),
('P・V・ストック社、パリ。',[]),
('G・R・ノイズ編『ジョン・ドライデン戯曲選』230頁。『愛のためにすべてを』序文。スコット・フォーズマン社、ニューヨーク。',['ジョン・ドライデン戯曲選','愛のためにすべてを'],'dryden-all-for-love-noyes-1910',230),
('『戯曲集』第2巻。ミシェル・レヴィ兄弟社、パリ。',['戯曲集']),
('ウォルター・H・ベイカー社、ボストン。',[]),
('マクミラン社、ニューヨーク。第3幕。',[],'jones-masqueraders-macmillan-1894'),
('ベル・レットル叢書、373頁。M・W・サンプソン編。D・C・ヒース社、ボストン。',[],'webster-duchess-of-malfi'),
('W・C・ヘイズリット編『シェイクスピア文庫』第5巻、267～271頁。',['シェイクスピア文庫'],'hazlitt-shakespeare-library-v-1875',267,271),
('G・セインツベリー編『アルサティアの郷紳』、マーメイド叢書。チャールズ・スクリブナーズ・サンズ社、ニューヨーク。',['アルサティアの郷紳'],'shadwell-squire-alsatia'),
('ミッチェル・ケナーリー社、ニューヨーク。',[],'barker-madras-house-1911'),
('よい仕事の実例については25～26、36、49、162、174、181、190頁参照。',[]),
('これらの考察は382～396頁参照。',[]),
('『タルチュフ』第1幕。ブランダー・マシューズ編『ヨーロッパ主要劇作家選』。ホートン・ミフリン社、ボストン。',['タルチュフ','ヨーロッパ主要劇作家選'],'moliere-tartuffe-page-1908'),
('第3幕第2場。A・H・ソーンダイク編、ベル・レットル叢書。D・C・ヒース社。',[],'beaumont-fletcher-maids-tragedy'),
('第1幕。ギルバート・マレー訳。G・アレン・アンド・サンズ社、ロンドン。',[],'euripides-electra-murray-1905'),
('マクミラン社、ニューヨーク。',[],'fitch-truth-macmillan-1907'),
('マーメイド叢書第1巻、第1幕第1場。チャールズ・スクリブナーズ・サンズ社、ニューヨーク。',[],'middleton-chaste-cheapside'),
('ウェブスター『ヴィットリア・コランボーナ』第3幕第2場。M・W・サンプソン編、ベル・レットル叢書。D・C・ヒース社、ボストンおよびニューヨーク。',['ヴィットリア・コランボーナ'],'webster-white-devil'),
('154～161頁参照。',[]),
('ブランダー・マシューズ編『ヨーロッパ主要劇作家選』。ホートン・ミフリン社、ボストン。',['ヨーロッパ主要劇作家選']),
('第1幕第1場。エヴリマンズ・ライブラリーのマーメイド叢書第3巻。',[],'jonson-epicoene'),
('『ハンブルク演劇論』367～368頁。ボーン版。',['ハンブルク演劇論'],'lessing-zimmern-bohn-1890',367,368),
('サミュエル・フレンチ社、ニューヨーク。W・ハイネマン社、ロンドン。',[],'pinero-princess-butterfly-1898'),
('『戯曲集』第1巻。J・トンソン、ロンドン、1730年。',['戯曲集'],'vanbrugh-provoked-wife-1730'),
('『楽しい戯曲と不愉快な戯曲』。ブレンターノ社、ニューヨーク。',['楽しい戯曲と不愉快な戯曲'],'shaw-you-never-can-tell'),
('P・V・ストック社、パリ。',[],'brieux-berceau-stock-1899'),
('ウェブスター『マルフィ公爵夫人』第1幕第2場。M・W・サンプソン編、ベル・レットル叢書。D・C・ヒース社、ボストンおよびニューヨーク。',['マルフィ公爵夫人'],'webster-duchess-of-malfi'),
('ロバート・ブラウニング『コロンブの誕生日』第4幕第1場。A・ベイツ編、ベル・レットル叢書。D・C・ヒース社、ボストンおよびニューヨーク。',['コロンブの誕生日'],'browning-colombe-bates-1904')
]
ns=sec+'-notes'
d['sections'].append(dict(id=ns,parent_id=sec,kind='section',origin='source',heading_segment_ids=[ns+'-heading']))
seg(ns+'-heading',12409,12409,'原注',section=ns,kind='heading')
starts=[i for i in range(12411,12547) if re.match(r'^  \[\d+\]',ls[i-1])]
assert len(starts)==len(rows)==56
n2={2:'原注の題は Every Man in His Humour。引用された序幕の詩行は Every Man Out of His Humour のアスペルの発話と一致する。',14:'同章のスティーヴンソンの引用へ原刊243頁で参照。',24:'原注は Walter E. Baker と記す。原版出版書誌の異同として字句を保持。',26:'フランス語作品名は La Princesse Georges。原文の読者への前書きの題。',35:'ウェブスター『マルフィ公爵夫人』のこの引用は第5幕第4場。原注に場番号はない。',39:'複数の紙面参照は章をまたぐ。全稿の原刊頁位置確定時に照合予定。',40:'第8章原刊382–396頁の独白・傍白。第8章統合時に接続。',47:'第6章冒頭の154～161頁へ戻る参照。',49:'底本の書誌の語順は Mermaid Series, vol. III, of Everyman’s Library。語順どおり記し、別刊同士の関係は決めつけない。'}
for n,(a,row) in enumerate(zip(starts,rows),1):
 j,em,*bib=row
 b=a
 while b+1<=12546 and ls[b].strip():b+=1
 key=f'{sec}-note-{n}';pattern=re.compile(r'\['+str(n)+r'\s*\]')
 body=seg(key+'-text',a,b,j,em,section=ns,kind='note_body')
 if bib:cite(body,*bib)
 locn=[v for v in d['segments'] if v['section_id']==sec and pattern.search(v['source_text'])]
 assert len(locn)==1,(n,[z['id'] for z in locn]);target=locn[0];lab=pattern.search(target['source_text']).group(0)
 more={'description_ja':n2[n]} if n in n2 else {}
 d['notes'].append(dict(id=key,origin='author',form='footnote',label=str(n),body=[dict(segment_id=body['id'])],source_locations=body['source_locations'],**more))
 d['references'].append(dict(id=f'{sec}-ref-{n}',kind='note',origin='source',status='verified',**{'from':dict(segment_id=target['id'],source_span=span(target['source_text'],lab),translation_span=span(target['translation_ja'],f'［{n}］')),'to':dict(type='note',id=key)}))
assert len(d['notes'])==263
# Book-internal style: use the same rendering of the named farce in the main text and notes.
v=next(x for x in d['segments'] if x['id']=='dt-c07-note-1-text')
v['translation_ja']=v['translation_ja'].replace('ヒックの隅','嘲り屋ヒックス')
prev=0
for an in v['annotations']:
 if an['side']=='translation':
  an['span']=span(v['translation_ja'],an['span']['exact'].replace('ヒックの隅','嘲り屋ヒックス'),prev)
  prev=an['span']['end']
d['scope']['included'][0]['description_ja']='標題・刊記・著者序文、第1～7章本文と原注累計263件の通し初稿（電子翻刻12546行まで）。第7章に『ハムレット』・『ジョン王』の版本比較二表を含む。'
d['scope']['known_gaps'][0]['description_ja']='第8～10章（電子翻刻12551行以降）、後付は未統合。限定非転記は『ネイサン・ヘイル』の具体操作1句、『放蕩者』自死場面の実在薬剤名1語、『ジョン王』二欄の拘束から加害への具体順2箇所。筋と論旨は保持。引用権利、原刊目次・図、全稿対照は未完。'
d['provenance']['chapter_7_progress']=dict(coverage_start_source_line=9356,coverage_end_source_line=12546,next_source_line=12551,chapter_7_notes=56,chapter_7_table_cells=81,note_ja='第7章の二表と全原注を収録。本文の脚注呼び出し56件は各原注本文へ接続し、一部の注に原刊参照先リンクの追加照合が残る。')
end=tt[tt.index("end=t[t.index('ranges={}'):]."):].replace("s['section_id']=='dt-c06'","s['section_id'] in ('dt-c07','dt-c07-notes')").replace("ranges[i].startswith('dt-c06-orchids-r')","ranges[i].startswith(('dt-c07-hamlet-table-','dt-c07-king-john-'))").replace('5955,8957','9356,12547').replace('==1591','==2332').replace('8956','12546').replace('8958','12551')
print("actual",len(d['segments']))
exec(end)

