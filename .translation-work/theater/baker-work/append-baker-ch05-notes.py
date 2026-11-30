from pathlib import Path
w=Path(__file__).resolve().parent
t=(w/'append-baker-ch05-tables.py').read_text(encoding='utf8')
pre=t.split("compare('aitken-life")[0].replace('2a15ac5f99e69677409437c64ac555a570c46bf9b941f6b1f4d00eed3f7311e3','ce7755fd8ba624bf7b17940d6bde22e70c006591953f61c47636f4593840e545').replace("==839 and d['segments'][-1]['id']=='dt-c05-p55'","==902 and d['segments'][-1]['id']=='dt-c05-p66'")
exec(pre)
old='houghton-mifflin-1919'
later='houghton-mifflin-yale-undated'
tor='https://archive.org/details/dramatictechniqu00bakeuoft'
loc='https://archive.org/details/dramatictechniqu00bake'
um='https://archive.org/details/dramatictechniq00bakegoog'
first=next(s for s in d['sources'] if s['id']==old)
first['url']=loc+'/page/n6/mode/1up'
first['edition']='Houghton Mifflin Company、ボストンおよびニューヨーク、1919年。扉に刊年とハーバード大学教授の肩書。米国議会図書館蔵本、LCCN 19006514。序vi頁、本文・索引531頁。'
first['description_ja']='原刊年・原刊の扉および本文を確認するための1919年刊本。Harvard肩書の別個体（ミシガン大学蔵、扉年なし、Boston・New York・Chicago）とは区別し、本稿の電子翻刻の直接の転記元とはしない。'
first['transcription_rights']=dict(status='unknown',note_ja='デジタル画像は照合参照用。')
lr=dict(id=later,role='comparison',title='Dramatic Technique',languages=['en'],url=tor+'/page/n4/mode/1up',edition='Houghton Mifflin Company、Boston・New York・Chicago・Dallas・San Francisco。扉刊年なし。扉はYale Universityの肩書、著作権頁は1919年。トロント大学蔵本、刷年・刷次不詳。',work_rights=dict(first['work_rights']),transcription_rights=dict(status='unknown',note_ja='デジタル画像は照合参照用。'),description_ja='Project Gutenberg #36580と標題紙の肩書・5都市表記、著作権頁、序文・目次および照合済みの本文紙面が同系統で、翻刻の比較に用いる。トロント蔵のこの一冊が実際の転記元かは不明。')
d['sources'].insert(1,lr)
e=next(s for s in d['sources'] if s['id']==sid)
e.pop('derived_from_source_id',None)
e['edition']='Project Gutenberg #36580、2011年7月2日公開。UK Mirror Service配布のISO-8859-1本文。扉・都市表記はYale肩書の1925年以後の後刷系。正確な刷年・刷次・個体は未確定。'
e['description_ja']='翻訳の本文底本。行番号は取得ファイル先頭を1として数え、折り返しと強調記号を本文に即して整理した。著作権頁の1919年は原刊の著作権表示で、翻刻に使用した刊本の刷年ではない。紙面は米議会図書館蔵1919年刊本またはToronto蔵Yale肩書後刷と区別して照合。'
def relabel(obj):
 if isinstance(obj,dict):
  if obj.get('source_id')==old and tor in obj.get('url',''):obj['source_id']=later
  for v in obj.values():relabel(v)
 if isinstance(obj,list):
  for v in obj:relabel(v)
relabel(d)
d['provenance']['edition_witnesses']=dict(initial_publication_year=1919,pg_title_witness='Yale University（JST/UTC等の日付とは無関係。着任年1925年以降の後刷系）。',first_issue_title=loc+'/page/n6/mode/1up',first_issue_copyright=loc+'/page/n7/mode/1up',yale_issue_title=tor+'/page/n4/mode/1up',yale_issue_copyright=tor+'/page/n5/mode/1up',early_undated_harvard_title=um+'/page/n7/mode/1up',harvard_archival_finding_aid='https://hollisarchives.lib.harvard.edu/catalog/hou02124',yale_archival_finding_aid='https://ead-pdfs.library.yale.edu/1555.pdf',note_ja='1919年欄は初刊年。Toronto蔵後刷を初版・初刷とは呼ばず、PG翻刻の印刷個体も断定しない。Michigan蔵個体のHarvard肩書だけから初刷とは断定しない。')
d['provenance']['edition_witnesses']['pg_title_witness']='Yale University（着任年1925年以降の後刷系）。'
paper_pages=['dt-title-main','dt-title-by','dt-title-position','dt-title-epigraph','dt-title-epigraph-author','dt-title-publisher','dt-title-imprint','dt-title-copyright','dt-title-permissions','dt-title-printing-house','dt-title-printed-in']
for sg in (x for x in d['segments'] if x['id'] in paper_pages):
 n=5 if paper_pages.index(sg['id'])>=7 else 4
 sg['source_locations'].append(dict(source_id=later,precision='page',url=tor+f'/page/n{n}/mode/1up'))
# Each entry preserves its full PG note; the day/edition errors remain editorial, not substitutions.
rows=[
('ジョージ・メレディス『喜劇論』8頁。ニューヨーク、チャールズ・スクリブナーズ・サンズ社、1897年著作権取得。',['喜劇論'],'meredith-comedy-scribner-1897',8),
('『トロイアの女たち』。ギルバート・マレー訳。G・アレン・アンド・サンズ社、ロンドン。',['トロイアの女たち']),
('フォン・ホーフマンスタール『エレクトラ』。A・シモンズ訳。ブレンターノ社、ニューヨーク。',['エレクトラ']),
('『令嬢ジュリー』序文。E・ビョルクマン訳。ニューヨーク、チャールズ・スクリブナーズ・サンズ社、1912年著作権取得。',['令嬢ジュリー'],'strindberg-julia-bjorkman-1913'),
('レッシング『ハンブルク演劇論』370頁。ボーン文庫版。',['ハンブルク演劇論'],'lessing-zimmern-bohn-1890',370),
('13頁。ハーパー・アンド・ブラザーズ社、ニューヨーク。',[],'kennedy-servant-harper-1908',13),
('T・H・ディキンソン編『主要現代劇作家選』517～546頁。ホートン・ミフリン社、ボストン。',['主要現代劇作家選']),
('これらの戯曲はすべて同書。',['同書']),
('ベル・レットル叢書。W・ストランク編。D・C・ヒース社、ボストンおよびニューヨーク。',[],'dryden-spanish-fryar-strunk-1911'),
('第7版では「処刑場」という場面が、元の短い最終場面（どうやら「部屋」で展開したらしい）に代わって挿入されている。ベル・レットル叢書。サー・A・W・ウォード編。D・C・ヒース社。',[],'lillo-barnwell-ward-1906'),
('『ブルワー＝リットンからマクレディへの書簡』第28信。ブランダー・マシューズ編。',['ブルワー＝リットンからマクレディへの書簡'],'lytton-macready-letters-1911'),
('ロイ・C・フリッキンガー「ギリシア劇に及ぼした現地の劇場事情の影響」。『クラシカル・ジャーナル』1911年10月号。',['ギリシア劇に及ぼした現地の劇場事情の影響','クラシカル・ジャーナル'],'flickinger-local-theatres-1911'),
('83頁参照。',[]),
('『マクベス』序論。ケンブリッジ版。ホートン・ミフリン社、ボストン。',['マクベス'],'neilson-cambridge-shakespeare-1906'),
('マーロウ『エドワード二世』序論。タトロック、マーティン編。センチュリー社。',['エドワード二世'],'tatlock-martin-english-plays-1916'),
('A・E・クロウズ『アメリカの演劇制作』参照。ヘンリー・ホルト社、ニューヨーク。',['アメリカの演劇制作']),
('『戯曲集』33、42頁。G・P・パトナムズ・サンズ社、ニューヨーク。',['戯曲集']),
('J・W・ルース社、ボストン。',[]),
('『戯曲全集』第1巻。カルマン＝レヴィ社、パリ。',['戯曲全集'],'labiche-petits-oiseaux-calman'),
('ベル・レットル叢書。サー・A・W・ウォード編。D・C・ヒース社、ボストンおよびニューヨーク。',[]),
('実際に経つ時間と劇中の設定時間とを、サー・アーサー・ピネロが『陽気なクェックス卿』第3幕で見せたほどうまく一致させる劇作家はめったにいない。時計が15分の区切りを告げてから次の鐘を鳴らすまで、人を引き込む演技が7～9頁続く。ストップウォッチで計れば、婦人の私室の時計がいくぶん狂っていることはすぐに分かるだろう。それでも、その場の演技に引き込まれた観客には、時間の経過に気づいたとしても、緊張感が増すだけである。',['陽気なクェックス卿']),
('35頁参照。',[]),
('ウジェーヌ・スクリーブ作、バートン・ハリソン夫人脚色。ドラマティック・パブリッシング社、シカゴ。',[]),
('マーメイド叢書。チャールズ・スクリブナーズ・サンズ社、ニューヨーク。',[]),
('『ブルワー＝リットンからマクレディへの書簡』第63信。ブランダー・マシューズ編。',['ブルワー＝リットンからマクレディへの書簡'],'lytton-macready-letters-1911'),
('ベル・レットル叢書。C・F・マククランファ編。D・C・ヒース社、ボストンおよびニューヨーク。',[]),
('ウォルター・H・ベイカー社、ボストン。W・ハイネマン社、ロンドン。',[]),
('『戯曲集』。G・P・パトナムズ・サンズ社、ニューヨーク。',['戯曲集']),
('ウォルター・H・ベイカー社、ボストン。W・ハイネマン社、ロンドン。',[]),
('エヴリマンズ・ライブラリー。プランプター編。',[]),
('ウォルター・H・ベイカー社、ボストン。W・ハイネマン社、ロンドン。',[]),
('R・H・ラッセル社、ニューヨーク。',[]),
('R・C・フリッキンガー「ギリシア劇に及ぼした現地の劇場事情の影響」。『クラシカル・ジャーナル』1911年10月号。',['ギリシア劇に及ぼした現地の劇場事情の影響','クラシカル・ジャーナル'],'flickinger-local-theatres-1911'),
('『トロイラスとクレシダ』。',['トロイラスとクレシダ']),
('サミュエル・フレンチ社、ニューヨーク。',[]),
('ハースト・アンド・ブラケット社、ロンドン。',[]),
('ペン・パブリッシング社、フィラデルフィア。',[]),
('W・C・ヘイズリット編『シェイクスピア文庫』第6巻。リーヴズ・アンド・ターナー社、ロンドン。',['シェイクスピア文庫']),
('ペン・パブリッシング社、フィラデルフィア。',[]),
('ドラマ・リーグ叢書。ダブルデイ・ペイジ社、ニューヨーク。',[]),
('G・エイトケン『リチャード・スティールの生涯』第2巻、368頁。ウィリアム・イスビスター社、ロンドン。',['リチャード・スティールの生涯'],'aitken-life-of-steele-1889-v2',368),
('メシューエン社、ロンドン。',[]),
('『愉快な戯曲と不愉快な戯曲』。ブレンターノ社、ニューヨーク。',['愉快な戯曲と不愉快な戯曲']),
('『戯曲集』。G・P・パトナムズ・サンズ社、ニューヨーク。',['戯曲集']),
('「初期エリザベス朝演劇における幕の区切り方についての一考察」。『ウェスタン・リザーブ大学紀要』。',['初期エリザベス朝演劇における幕の区切り方についての一考察']),
('ウィリアム・アーチャー『戯曲の書き方』136頁。スモール・メイナード社、ボストン。',['戯曲の書き方'],'archer-play-making-1912',136),
('『ヘンリック・イプセン書簡集』236頁。ヨーナス・リー宛。',['ヘンリック・イプセン書簡集'],'ibsen-laurvik-morison-letters-1905',236),
('ウォルター・H・ベイカー社、ボストン。W・ハイネマン社、ロンドン。',[]),
('P・エルヴュー。ドラマ・リーグ叢書。ダブルデイ・ペイジ社、ニューヨーク。',[])
]
ns='dt-c05-notes'
d['sections'].append(dict(id=ns,parent_id='dt-c05',kind='section',origin='source',heading_segment_ids=[ns+'-heading']))
seg(ns+'-heading',5823,5823,'原注',section=ns,kind='heading')
starts=[i for i in range(5825,5951) if re.match(r'^  \[\d+\]',ls[i-1])]
assert len(starts)==len(rows)==49
for n,(a,row) in enumerate(zip(starts,rows),1):
 j,em,*bib=row
 b=a
 while b+1<=5950 and ls[b].strip():b+=1
 key=f'dt-c05-note-{n}';lab=f'[{n}]'
 body=seg(key+'-text',a,b,j,em,section=ns,kind='note_body')
 if bib:cite(body,*bib)
 more={}
 if n==33:
  cite(body,later,141);body['source_locations'][-1]['url']=tor+'/page/141/mode/1up'
  cite(body,'flickinger-greek-theatre-1918',263)
  more['description_ja']='劇中の時計を論じる箇所のこの書誌は後刷現物141頁にもある。著者フリッキンガー自身の1918年刊263頁にも同例が詳録されるが、幕の番号の記述はベイカー本文と一致しない。ベイカーの字句を差し替えない。'
 if n==19:more['description_ja']='ベイカー原注は第1巻。比較したカルマン＝レヴィ刊の全集では第2巻。原注の表示を変更しない。'
 if n==23:more['description_ja']='電子版の原注は adopted と綴る。ここでは作品の脚色を指す語として訳した。'
 if n in (13,22):more['description_ja']='原刊の参照頁は保持。参照先の本文アンカーは紙面照合後に接続予定。'
 match=[v for v in d['segments'] if v['section_id']=='dt-c05' and lab in v['source_text']]
 assert len(match)==1,(n,[v['id'] for v in match])
 target=match[0]
 d['notes'].append(dict(id=key,origin='author',form='footnote',label=str(n),body=[dict(segment_id=body['id'])],source_locations=body['source_locations'],**more))
 d['references'].append(dict(id=f'dt-c05-ref-{n}',kind='note',origin='source',status='verified',**{'from':dict(segment_id=target['id'],source_span=span(target['source_text'],lab),translation_span=span(target['translation_ja'],f'［{n}］')),'to':dict(type='note',id=key)}))
d['scope']['included'][0]['description_ja']='標題・刊記・著者序文、第1～5章本文・原注全141件を連続して初稿収録。第5章の原刊4表（45転記単位）を含む。'
d['scope']['known_gaps'][0]['description_ja']='第6章（電子翻刻5955行）以降と後付は未収録。原刊目次・図、各種引用／英訳の個別権利・原刊全頁対照・全稿対照は未完。第5章原注[13][22]の参照先アンカーは未接続。'
d['provenance']['chapter_5_progress']=dict(coverage_end_source_line=5950,next_source_line=5955,first_waiting_id='dt-c06-number',chapter_5_notes=49,chapter_5_table_cells=45,physical_pages=[tor+'/page/141/mode/1up',tor+'/page/149/mode/1up'],note_ja='第5章の原注49件を番号どおりに本文から接続。PGでは章末へ集中し、現物では各頁脚注。')
end=t[t.index('ranges={}'):].replace("s['section_id'] =='dt-c05'","s['section_id'] in ('dt-c05','dt-c05-notes')").replace('range(4575,5729)','range(4575,5951)').replace('==890','==952').replace('through line 5728; next 5730','through line 5950; next 5955')
exec(end)
