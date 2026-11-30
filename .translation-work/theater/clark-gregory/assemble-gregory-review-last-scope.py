from pathlib import Path
from hashlib import sha256
from copy import deepcopy
from collections import Counter,defaultdict
import yaml,json,re,sys
work=Path.cwd(); root=work.parents[2]
sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')))
from translation_yaml import validate_document
f=Path('../drafts/gregory/our-irish-theatre-1913-en-ja.yaml')
binary=f.read_bytes(); baseline=sha256(binary).hexdigest()
assert baseline=='d55989a8801bd195c78bf58a83bd66c77848426b151614db8635eb645dd7492d'
m=yaml.safe_load(binary); d={x['id']:x for x in m['segments']}
edits=[];sources=[];notes=[]
def add(sid,prev,nxt,why):
 t=d[sid]['translation_ja']; assert t.count(prev)==1,(sid,prev)
 edits.append(dict(segment_id=sid,field='translation_ja',old=prev,new=nxt,reason_ja=why))
def paper(page):
 return dict(source_id='paper-1913-ia',precision='page',printed_page=str(page),pdf_page=page+22,
             url=f'https://archive.org/details/ouririshtheatrec00greguoft/page/n{page+21}/mode/1up')
def variant(sid,old,new,page,why):
 s=d[sid]['source_text'];assert s.count(old)==1,(sid,old)
 sources.append({'segment_id':sid,'source_variant':dict(kind='comparison',text=s.replace(old,new,1),description_ja=why,source_locations=[paper(page)])})
variant('chapter-07-p022','protecting committee','protesting committee',185,'原刊185頁画像は protesting。Pennのprotectingは誤読で、既存の日本語「抗議委員会」は正しい。')
add('chapter-07-p045','ルーズヴェルトのような舞台での存在感はありません。','ルーズヴェルトほど、表舞台で強い存在感はありません。','当時の大統領タフトと元大統領を比較した比喩で、俳優としての舞台上の比較ではない。')
add('chapter-07-p060','あの愛国者の兄弟の孫にあたる','あの愛国者のきょうだいの孫にあたる','grand-nephewは英語本文だけなら父系・母系を指定しない。')
add('chapter-07-p061','その話を論じるくらいなら、ベドラム病院の外来患者と夢物語を論じる方がましだ','その問題を論じる気は、ベドラム病院の外来患者と夢物語を論じる気と同じくらいない','would as soon … as … は比較の同等性を用いて、どちらも論じるつもりがないという皮肉。')
add('chapter-07-p087','気温は零度をわずかに上回る四度でしたが','温度計は零度より四度上を指していましたが','温度尺度は原文未指定。日本語で「四度」は摂氏と誤解しやすい。本文は尺度を断定せず、必要なら一度・短い注記。')
notes.append({'id':'gregory-temperature-note-proposal','type':'reader_note','segment_id':'chapter-07-p087','also_applies_to':['chapter-07-p136'],'text_ja':'原文には温度の尺度が記されていない。当時の米国で一般的な華氏とみられる。','optional':True})
add('chapter-07-p093','迷惑をかける人を追い出し、舞台に伝言を運ぶのに大いに役に立つでしょう。','昨晩いてくれたら、迷惑をかける人を追い出し、舞台に伝言を運ぶのに大いに役に立ったでしょう。','would have been は過去の反実仮想。その晩の配置は直前に、実際に手伝ったことは次段落以降に記載。')
add('chapter-07-p103','〈人身保護令状を請求〉し','〈人身保護令状の発給を受け〉','sue out はここでは申請して法的文書を得ること。付録IIIも実際に午後に同令状の手続で審理。')
add('chapter-01-p038','『海に騎りゆく人々』','『海への騎手』','Riders to the Sea の全9回・8単位を揃える提案。新規翻訳で最頻の既稿表記（7/9）を採る場合の修正1件目。')
add('chapter-07-p114','『海に騎りゆく者たち』','『海への騎手』','同上。原文の略称 Riders も分かりやすい全題で統一する修正2件目。')
add('chapter-07-p117','古参ハイバーニアン団','古代ハイバーニアン会','古参の団員を指すのではなく Ancient Order of Hibernians という固有名。付録IVの婦人部の親団体と揃える。')
add('chapter-07-p119','まだどの劇場も空いていません。','まだ上演できる劇場はありません。','No theatre is ready は準備が整った会場がないことで、空きだけが理由とは言わない。')
for sid in ['chapter-07-p121','chapter-07-p123']:
 add(sid,'反アイルランド劇団連盟','アイルランド劇団反対連盟','オリジナルの団体名の対象は Irish Players。劇団そのものが反アイルランドだとの訳者の判断とは区別。')
add('chapter-07-p137','『西の国の人気者』の初めの晩は気が気ではありませんでした。動物虐待防止協会の晩は本当に心配してはいませんでしたし、平穏に済みましたが、昨晩の一般公演は不安でした。','『西の国の人気者』の初日は気がもめました。動物虐待防止協会の主催した晩はさほど心配せず、平穏に済みましたが、昨晩の一般公演では不安でした。','公開初日と直前の慈善主催公演の区別。「本当に心配してはいません」は不自然で、not really は強弱を表す。')
add('appendix-02-p001','それを認めた以上、従来の作家たちの芝居も容認すると決めたようなものだ。','それを認めた以上、ウィチャリーやコングリーヴ流の芝居を容認すると、自分で約束したようなものだ。','He has bound himself to tolerate the drama of Wycherley and Congreve。漠然と旧時代の作家一般の受容ではない。')
add('appendix-02-p002','向こう見ずなのけ者だが','向こう見ずな、のけ者だが','連続表記を正し、reckless と outcast の並列を明示。')
add('appendix-02-p010','必要なら道徳上の恥と肉体の死の中を引きずって命へ導き、彼に成し遂げたいことを一つ残らず成し遂げるまで放しはしない。','必要なら恥辱と肉体の死をくぐらせてでも命へ引きずっていこうと迫り、自らの目的を彼のうちに余すところなく成し遂げるまでは、彼を放しはしない。','threatens の圧力と has wrought His uttermost purpose on him を復元。キリスト教の死と生の対比は維持。')
notes.append({'id':'gregory-shaw-initials-proposal','type':'editorial_source_note','segment_id':'appendix-02-p021','text_ja':'この見出しだけ、原刊は W. G. Bernard Shaw と記す。書簡の署名は G. Bernard Shaw。','evidence':[paper(274),paper(279)]})
add('appendix-02-p029','戯曲の一部をお届けする','戯曲の写しを一部お届けする','a copy は戯曲の一部分ではなく一部数。')
add('appendix-02-p029','総督がその一部を手に入れる','総督がその写しを一部手に入れる','such copies は私用に限って配られた戯曲の写しを指す。')
add('appendix-03-p017','シングの劇の道徳や長所','シングの劇の道徳性や出来栄え','morals and merits は当該劇の適否と芸術上の価値への所見で、劇が教える道徳ではない。')
add('appendix-03-p028','説明ひとつ聞かされずに','弁明の機会もなく','without benefit of explanation。元の訳は警官からの説明がなかったと方向を決め打ち。')
add('appendix-03-p043','きちんと抗議を申し立てた','はっきりと抗議の声を上げた','formal protest は直後の文脈上、客席で立ち上がって現にした抗議で、正式の手続を示さない。')
add('appendix-03-p055','古参ハイバーニアン団副団長','古代ハイバーニアン会副会長','A. O. H. は上記団体と同一。')
add('appendix-03-p070','不賛成を示す十全な権利','不賛成を示す当然の権利','a perfect right の通常の訳。')
add('appendix-03-p074','この芝居はどう見ても不適切だなどと言ったりする','この芝居には何かしら不適切なところがあると言ったりする','in any way の作用域は不適切の有無・程度であり、あらゆる見方からの判断という強調ではない。')
notes.append({'id':'gregory-chicago-year-proposal','type':'editorial_source_note','segment_id':'appendix-03-p080','text_ja':'この記事の日付は原刊では1913年1月30日。本編が扱う市議会の出来事と後続記事の日付（1912年）とは年が異なるため、ここでは原刊の表記を残した。','evidence':[paper(295),paper(298),paper(242)]})
add('appendix-03-p116','イタリアの将軍にも負けない英雄にされます。','イタリアの将軍にもほとんど劣らない英雄に祭り上げられます。','almost as great のほとんど、受動、風刺語調。')
add('appendix-03-p118','当のアイルランドは今、彼らに対してすっかり反動の中にあると知っておいてください。','当のアイルランドは今、彼らに対して真っ向から反発していると知っておいてください。','in full reaction against them は反動時代ではなく、当人たちへの強い反発。')
add('appendix-04-p011','悪党どもの仲間入り','男の悪党どもの仲間入り','male blackguards を保存。著者自身の表現でなく、反対派の記事。')
add('appendix-04-p019','司祭志願者を学校に通わせつづける','司祭候補の青年を上級の学校に通わせつづける','college＝高等教育、candidate はただの志願者というより、家族が押し立てている候補。神学校を断定しない。')
add('appendix-04-p021','互いに悪態をつく姿よりましなものは、何も見せてくれません。','互いに悪態をつく姿より教訓になるものを、何一つ見せてくれません。','edifying は道徳的・精神的にためになること。筆者の皮肉。')
add('appendix-04-p028','このような卑しいやり方で殺されるものではないのです。','このような卑しいやり方で滅ぼされるものではないのです。','ここで slain の対象は The Irish character。殺人を述べた別箇所とは区別。')
add('appendix-05-p004','セオドア・ルーズベルト','セオドア・ルーズヴェルト','本人の固有名を第7章、付録IIIおよび同見出しの帰属表示に通用するよう統一。attributions の name_ja も同表記に。')
add('appendix-05-p006','気の抜けた「世界市民」を気取っていたら','気の抜けた「国際派」の芝居を気取っていたら','cosmopolitan の主語は劇。単に人間としての世界市民を言うのではない。')
add('appendix-05-p012','百本以上の劇','百本を超える劇','more than a hundred の閾値。')
add('appendix-05-p020','ヤジと口笛を浴びせた','シーッという声とヤジを浴びせた','hiss と hoot はここでは別の客席の不賛成表現で、口笛を特定しない。')
def direct(text,needle):
 i=text.index(needle);return {'start':i,'end':i+len(needle),'exact':needle}
details=[
 ('appendix-03-p001',180,'chapter-07-p014','1911年10月14日『ゲーリック・アメリカン』のニューヨーク・アイルランド諸団体決議。原刊280頁冒頭の参照頁は画像で180。ABBYYの186は誤読。'),
 ('appendix-03-p005',202,'chapter-07-p055','11月28日付、ニューヨーク初演の昨夜の騒ぎ。p055の著者原注「See extract in appendix.」はこの資料。'),
 ('appendix-03-p015',205,'chapter-07-p060','11月29日付と同じルーズヴェルトと観た二夜目、前座と途中の騒ぎ。'),
 ('appendix-03-p040',218,'chapter-07-p093','原刊218頁の連夜の妨害日記の開始。新聞報道の日付17日に対応する二夜目の詳細は直後のp094（原刊219頁）。'),
 ('appendix-03-p059',226,'chapter-07-p102','フィラデルフィアの1月19日金曜の出頭・審理の段落。続くp103から午後のキャル（カー）裁判官の審理。'),
 ('appendix-03-p077',242,'chapter-07-p124','1月30日付の市議会の上演禁止決議について、記者が同内容の掲載予定稿を知らせる段落。段落自体は241〜242頁。'),
 ('appendix-03-p100',246,'chapter-07-p132','市顧問弁護士補佐ディロンに原稿を示す2月1日付書簡、市長は禁ずる権限がないとする意見書。')
]
refs=[];logic=[]
for sid,orig,target,reason in details:
 x=d[sid]; q=d[target]; cs=x['source_locations'][0];dest=q['source_locations'][0]
 start=int(dest['printed_page']);end=int(dest.get('printed_page_end',start))
 assert start<=orig<=end
 reference_id=sid+'-book-reference'; refs.append({
  'id':reference_id,'kind':'cross_reference','origin':'source','status':'verified','label':f'原刊参照頁 {orig}',
  'from':{'segment_id':sid,'source_span':direct(x['source_text'],str(orig)),'translation_span':direct(x['translation_ja'],f'{orig}頁')},
  'to':{'type':'segment','id':target},'evidence':[paper(int(cs['printed_page'])),paper(orig)]})
 logic.append(dict(reference_id=reference_id,target_ja=reason))
all_review={'chapter-07':146,'appendix-02':35,'appendix-03':134,'appendix-04':33,'appendix-05':28}
ct=Counter(x['section_id'] for x in m['segments'])
assert all(v==ct[k] for k,v in all_review.items())
mcopy=deepcopy(m);mcopy['references'].extend(refs)
assert not (errs:=validate_document(mcopy,repo_root=None)),errs
assert f.read_bytes()==binary
known={'contributor_id':'evidence for contributors','Mary F. McWhorter':{'died':1944,'publication':'The National Hibernian, 1913, appendix IV pp308–313','identity':'https://catalogue.nli.ie/Record/vtls000621239','obituary':'https://catholicarchives.co.uk/index.php/informationobject/browse?levels=293&onlyMedia=1&page=121&repos=55727&showAdvanced=1&sort=endDate&sortDir=desc&topLod=0&view=table','archive_id':'IE CA CP/3/16/13/3'},'Mary Boyle O’Reilly':{'died':1939,'publication':'Boston Sunday Post, 1911-10-08, appendix V pp316–317','source':'https://archives.bpl.org/repositories/2/resources/24'},'Padraic Colum':{'note_ja':'既稿全体の名前・題・話者属性を確認。演目名、グレゴリーの説明と少女の感想のみ。本人の文言の直接引用なし。'}}
root_yaml_frag={'references':refs}
def dump(name,obj):Path(name).write_bytes((json.dumps(obj,ensure_ascii=False,indent=2)+'\n').encode('utf8'))
dump('gregory-review-ch7-app2-app5.json',{'draft_sha256':baseline,'review_method_ja':'全英日対を通読、全ソースXPathをPenn同版から再取得して一致確認。原刊ABBYYは場所・数値・訳抜け候補探索用のみ。問題頁の画像を確認し、OCRの一致のみを原刊現物との逐語照合とはしていない。','manual_reviewed_counts':all_review,'translation_replacements':edits,'source_variants':sources,'note_proposals':notes,'rights_evidence':known,'riders_to_the_sea':{'occurrences':9,'units':['chapter-01-p038','chapter-04-p003','chapter-05-p012','chapter-05-p018','chapter-05-p021','chapter-07-p114','appendix-01-t02-r13-title','appendix-04-p004'],'proposed_ja':'海への騎手','other_audit_ja':'『谷間の影』等は既存訳を保持。'},'references_separate':'gregory-review-appendix-03-references.json','references_target_rationale':logic})
dump('gregory-review-appendix-03-references.json',root_yaml_frag)
print('draft unchanged',baseline,'manual pair count',sum(all_review.values()),'translation replacements',len(edits),'source variants',len(sources),'note proposals',len(notes),'reference candidates',len(refs))
for n in ('gregory-review-ch7-app2-app5.json','gregory-review-appendix-03-references.json'):
 print(n,sha256(Path(n).read_bytes()).hexdigest())
