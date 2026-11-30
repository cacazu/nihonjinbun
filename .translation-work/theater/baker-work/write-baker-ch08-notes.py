
from pathlib import Path
from hashlib import sha256
from lxml import html
import json,re
w=Path(__file__).resolve().parent
raw=(w/'theater-drama-36580.source').read_bytes();assert sha256(raw).hexdigest()=='c58bf6253b0f390ecf15208ceaf2cb518f0bd04102a8ba7b66db727b5c0907cb'
ls=raw.decode('latin1').splitlines();tree=html.parse(str(w/'theater-drama-36580.htm'))
a=[]
fn=[i for i in range(17243,17423) if re.match(r'^  \[\d+\]',ls[i-1])]
notes=[j for j in """
『ファー・イースト』1914年6月6日号、295頁。
『デヴォンシャー本のハムレット』1～2頁。
『デヴォンシャー本のハムレット』26～27頁。
第1幕第1場。オースティン・ドブソン編、ベル・レットル叢書。D・C・ヒース社。
スタンリー・ホートン『ヒンドルの祭り』。J・W・ルース社、ボストン。シジウィック・アンド・ジャクソン社、ロンドン。
L・T・スミス編『ヨーク劇集』363頁。クラレンドン・プレス、オックスフォード。
J・O・ハリウェル編『コヴェントリー劇集』322頁。シェイクスピア協会。
『戯曲集』71～72頁。チャールズ・スクリブナーズ・サンズ社、ニューヨーク、1915年著作権取得。
B・W・ヒューブシュ社、ニューヨーク。
『ジュリアス・シーザー』第3幕第3場。
ジョージ・リロ『ロンドン商人、またはジョージ・バーンウェルの物語』第1幕第1場。サー・A・W・ウォード編、ベル・レットル叢書。D・C・ヒース社、ボストンおよびニューヨーク。
R・W・ボンド編『著作集』。クラレンドン・プレス、オックスフォード。
G・R・ノイズ編『ジョン・ドライデン戯曲選』の『グラナダの征服』。
サー・A・W・ウォード編、ベル・レットル叢書。D・C・ヒース社、ボストンおよびニューヨーク。
『心理学年報』1894年、120頁。
エドワード・シェルドン『ニガー』第1幕。マクミラン社、ニューヨーク。
『デヴォンシャー本のハムレット』99頁。
B・マシューズ編『ブルワー＝リットンからマクレディへの書簡』130頁。
T・ヘイウッドおよびW・ローリー『陸と海の運命』。W・B・クラーク社、ボストン。
『イプセンの仕事場から』162頁。チャールズ・スクリブナーズ・サンズ社、ニューヨーク。
『散文劇集』第1巻、377頁。版元は同上。
『イプセンの仕事場から』171頁。チャールズ・スクリブナーズ・サンズ社、ニューヨーク。
『散文劇集』第1巻、386頁。版元は同上。
『大使』。T・フィッシャー・アンウィン社、ロンドン。
サミュエル・フレンチ社、ニューヨーク。
M・E・ル・クレール『ビアトリス・コープ嬢』。D・アップルトン社、ニューヨーク。
『デヴォンシャー本のハムレット』4、6頁。
テニスン『ベケット』。マクミラン社。
『ベケット』。サー・ヘンリー・アーヴィング上演編。版元は同上。
『ジョージ・リドル朗読集』。ウォルター・H・ベイカー社、ボストン。
T・ホーキンズ編『イギリス演劇の起源』第2巻、48頁。クラレンドン・プレス、オックスフォード、1773年。
『アントニーとクレオパトラ』第1幕第1場。
K・L・ベイツ編、ベル・レットル叢書。D・C・ヒース社、ボストンおよびニューヨーク。
J・M・マンリー『シェイクスピア以前の演劇』第1巻、300頁。ジン社、ボストン。
C・G・チャイルド『初期戯曲集』72頁。リヴァーサイド文学叢書第191号、ホートン・ミフリン社、ボストン。
サミュエル・フレンチ社、ニューヨーク。
これは読者にしか効かない、読書用の細部だと注意してほしい。よくても、客席の最前列の観客しか本の題は見分けられない。
『正義』。ジョン・ゴールズワージー、1910年著作権取得。チャールズ・スクリブナーズ・サンズ社、ニューヨーク。
H・フォン・ホーフマンスタール『窓辺の女』。『韻文劇場』所収。S・フィッシャー社、ベルリン。
『ネイサン・ヘイル』第4幕最後の場は、身ぶりだけの演技の効果的な使い方を示す。
ウォルター・H・ベイカー社、ボストン。W・ハイネマン社、ロンドン。
『大分水嶺』第1幕。マクミラン社、ニューヨーク。
アーサー・シモンズ訳。ブレンターノ社、ニューヨーク。
このように言葉を身ぶりだけの演技で巧みに置き換える例は、388～389頁の『ウィンダミア卿夫人の扇』を見よ。
サー・A・W・ピネロ『劇作家ロバート・ルイス・スティーヴンソン』15頁。チジック・プレス、ロンドン。劇本文はヘンリーおよびスティーヴンソン『戯曲三編』を参照。チャールズ・スクリブナーズ・サンズ社、ニューヨーク。
サミュエル・フレンチ社、ニューヨーク。
『マルフィ公爵夫人』第5幕第4場。M・W・サンプソン編、ベル・レットル叢書。D・C・ヒース社、ボストンおよびニューヨーク。
『オセロー』第2幕第1場。
『オセロー』第3幕第3場。
ドラマ・リーグ叢書。ハナ・リンチ訳。ダブルデイ・ペイジ社。
『戯曲集』第1巻。J・W・ルース社、ボストン。
『戯曲集』第1巻。J・W・ルース社、ボストン。
H・コーソン『ブラウニング入門』85～86頁。D・C・ヒース社。
ロバート・ブラウニング『指輪と本』。タウフニッツ版第4巻、ライプツィヒ。
第2幕第2場。サミュエル・フレンチ社、ニューヨーク。
『戯曲集』第2巻、150～151頁。J・トンソン、ロンドン、1730年。
H・A・ジョーンズ『国民演劇の基礎』23頁。ジョージ・H・ドーラン社、ニューヨーク。
「喜劇におけるユーモアについて。ある書簡」。B・H・クラーク編『ヨーロッパ演劇理論』213～214頁。スチュワート・アンド・キッド社、シンシナティ。
『デヴォンシャー本のハムレット』28頁。
A・ベイツ編、ベル・レットル叢書、271～273頁。D・C・ヒース社、ボストン。
『オスカー・ワイルド戯曲集』第1巻『ウィンダミア卿夫人の扇』。J・W・ルース社、ボストン。
同書第2巻。『真面目が肝心』。
『オスカー・ワイルド戯曲集』第1巻。J・W・ルース社、ボストン。
ウォルター・H・ベイカー社、ボストン。
『戯曲集』第2巻、222～223頁。ロンドン、1773年。
バッキンガム公ジョージ・ヴィリアーズ。G・R・ノイズ編『ジョン・ドライデン戯曲選、付・稽古』399頁。スコット・フリーマン社。
『リチャード二世』第4幕第1場。
『十二夜』第1幕第5場。
『オスカー・ワイルド戯曲集』第2巻。J・W・ルース社、ボストン。
『ウィリアム・コングリーヴ戯曲集』第2巻、111～117頁。S・クラウダー、ロンドン、1773年。
J・W・ルース社、ボストン。
『ヘンリック・イプセン書簡集』269頁。エドマンド・ゴス宛、1874年1月15日。フォックス・ダフィールド社、ニューヨーク。
""".splitlines() if j.strip()]
assert len(fn)==len(notes)==72,(len(fn),len(notes))
sources={
 2:'hamlet-devonshire-timmins-1860',3:'hamlet-devonshire-timmins-1860',11:'lillo-barnwell-ward-1906',13:'dryden-all-for-love-noyes-1910',14:'lillo-barnwell-ward-1906',15:'binet-annee-psychologique-1894',17:'hamlet-devonshire-timmins-1860',18:'lytton-macready-letters-1911',20:'ibsen-workshop-1911',22:'ibsen-workshop-1911',27:'hamlet-devonshire-timmins-1860',32:'shakespeare-antony-cleopatra',35:'child-riverside-1910',38:'galsworthy-plays',40:'fitch-nathan-hale-little-brown',44:'wilde-windermere-london-1893',45:'pinero-chiswick-1903',47:'webster-duchess-of-malfi',59:'hamlet-devonshire-timmins-1860',61:'wilde-windermere-london-1893',63:'wilde-windermere-london-1893',66:'dryden-all-for-love-noyes-1910',69:'wilde-earnest-interview',70:'congreve-millamant',71:'synge-playboy-preface',72:'ibsen-laurvik-morison-letters-1905'
}
variations={
1:'ベイカーが参照する掲載誌書誌。武者小路実篤の戯曲の台詞・ト書や英訳の引用形は、本版では掲載せず短い要旨で示す。英訳者未確認。',
8:'1915年の米国書誌を示す注。この注の作品に同年の英国版あり。実物の公表日の照合まで当該の英語版と和再訳は公開未確定。',
16:'原題には黒人に対する差別語が含まれる。書誌上の歴史的作品名。',
34:'底本原注は Pre-Shakesperean と綴る。マンリー著の実際の英語題、および原注の表示を区別する。',
40:'第6章第4幕第2場の舞台例への原著内参照。',
44:'原著が掲げる388～389頁の該当ハイパーリンクは第8章統合時に付す。',
66:'底本は Scott, Freeman & Co. と綴る。原注[13]のノイズ編刊本の実版元 Scott, Foresman と区別。',
72:'エドマンド・ゴス宛の手紙について、ゴスによるイプセン評伝の英訳とも照合。ベイカーは理想化の度合いの前にある彫刻の議論を引いていない。'
}
hs='https://www.gutenberg.org/files/36580/36580-h/36580-h.htm'
base='https://archive.org/details/dramatictechniqu00bake'
for n,(pos,ja) in enumerate(zip(fn,notes),1):
 e=pos
 while e+1<17423 and ls[e].strip():e+=1
 ref=tree.xpath(f'//a[@id="fa{n}h"]')
 note=tree.xpath(f'//a[@id="ft{n}h"]')
 assert len(ref)==len(note)==1,(n,len(ref),len(note))
 rr=ref[0];aa=note[0]; last=rr.xpath('preceding::a[starts-with(@name,"page")][1]/@name')
 pp=int(last[0][4:])
 item=dict(id=f'dt-c08-note-{n}-text',section_id='dt-c08-notes',kind='note_body',line_start=pos,line_end=e,ja=ja,label=n,note_xpath=tree.getpath(aa.getparent()),call_xpath=tree.getpath(rr),html_url=f'{hs}#ft{n}h',printed_page=pp,primary_authority=f'{base}/page/{pp}/mode/1up')
 if n in sources:item['comparison_source_id_if_registered']=sources[n]
 if n in variations:item['description_ja']=variations[n]
 a.append(item)
assert {i for i in range(17243,17423) if ls[i-1].strip()}=={i for x in a for i in range(x['line_start'],x['line_end']+1)}
z=w/'ch08-notes-01-72.json';assert not z.exists()
z.write_bytes((json.dumps(a,ensure_ascii=False,indent=2)+'\n').encode('utf8'))
print(len(a),sum(len(x['ja']) for x in a),sha256(z.read_bytes()).hexdigest(),a[0]['printed_page'],a[-1]['printed_page'])

