from pathlib import Path
from hashlib import sha256
from datetime import date,timedelta
import sys,re,yaml
work=Path(__file__).resolve().parent
p=work.parent/'drafts/baker/dramatic-technique-en-ja.yaml'
fixed=(work/'theater-drama-36580.source').read_bytes()
ls=fixed.decode('latin1').splitlines()
ob=p.read_bytes(); assert sha256(ob).hexdigest()=='6c2d7e23c27db07bff9737d939b788503648badc1c518156b18d957ea47508a1'
d=yaml.safe_load(ob); assert len(d['segments'])==385 and d['segments'][-1]['id']=='dt-c03-fitch-07'
sid='pg-36580-2011'
assert next(s for s in d['sources'] if s['id']==sid)['sha256']==sha256(fixed).hexdigest()
def span(t,e,start=0):
 a=t.index(e,start);return dict(start=a,end=a+len(e),exact=e)
def seg(i,a,b,j,em=None,section='dt-c03',kind='paragraph',form=None,multiline=False):
 sep='\n' if multiline else ' '
 raw=sep.join(l.strip() for l in ls[a-1:b])
 src=raw.replace('_','')
 assert src.strip()
 t=dict(id=i,section_id=section,kind=kind,origin='source',source_text=src,source_languages=['en'],
  source_locations=[dict(source_id=sid,precision='line',line_start=a,line_end=b)],translation_ja=j,translation_status='draft')
 if form:t['source_kind']=form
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
def cite(t,source,pp=None,last=None):
 x=dict(source_id=source,precision='page' if pp else 'work')
 if pp:x['printed_page']=str(pp)
 if last:x['printed_page_end']=str(last)
 t['source_locations'].append(x)
def att(t,a,b,j,n,en,why):
 q=t['source_text'].split(a,1)[1].split(b,1)[0]
 t.setdefault('attributions',[]).append(dict(voice='quoted_person',name_ja=n,name_original=en,source_span=span(t['source_text'],q),translation_span=span(t['translation_ja'],j),evidence_ja=why))
def compare(id_,title,lang,url,edition,reason,ev=None,status='public_domain',jurisdiction='日本・米国'):
 right=dict(status=status,jurisdiction=jurisdiction,note_ja=reason)
 if ev:right['evidence_url']=ev
 d['sources'].append(dict(id=id_,role='comparison',title=title,languages=[lang],url=url,edition=edition,work_rights=right,transcription_rights=dict(status='unknown')))


# The outline is Baker's retelling, not a block quotation from Fitch.
d['groups']=[x for x in d['groups'] if x['id']!='dt-c03-fitch-plot']
compare('hapgood-stage-america-1901','The Stage in America, 1897–1900','en','https://archive.org/details/cu31924027211410','ノーマン・ハプグッド、マクミラン、ニューヨーク、1901年。','1901年米国刊。著者1868–1937年。米・日の著作権保護期間満了。')
t=next(s for s in d['segments'] if s['id']=='dt-c03-p13')
cite(t,'hapgood-stage-america-1901',90)
en=t['source_text'].split('poem:[17] "',1)[1].split('"[18]',1)[0]
ja=t['translation_ja'].split('［17］。「',1)[1].split('」［18］',1)[0]
t['attributions']=[dict(voice='quoted_person',name_ja='ノーマン・ハプグッド',name_original='Norman Hapgood',source_span=span(t['source_text'],en),translation_span=span(t['translation_ja'],ja),evidence_ja='フィッチの戯曲を要約したハプグッド『アメリカの舞台』90頁をベイカーが原注[18]で引用。脚本の台詞ではない。')]
compare('polti-1895','Les trente-six situations dramatiques','fr','https://www.gutenberg.org/cache/epub/72036/pg72036-images.html','ジョルジュ・ポルティ、パリ、メルキュール・ド・フランス、1895年刊。本書の英語採録形と照合する仏語原本。','ポルティ1867–1946年、1895年フランス刊。米・日の原著保護期間満了。','https://www.bm-reims.fr/doc/SYRACUSE/373317')
compare('sharp-usna-1903','The House of Usna: A Drama','en','https://archive.org/details/houseofusnadrama00sharrich','フィオナ・マクラウド（ウィリアム・シャープ）、トマス・B・モッシャー、ポートランド（メイン州）、1903年版。','米国1903年刊、著者1855–1905年。米・日の著作権保護期間満了。','https://nyplorg-data-archives.s3.amazonaws.com/uploads/collection/generated_finding_aids/brg19182.pdf')
j='何を書くかはまだ決めていないのに、とにかく何か芝居を書きたいという衝動だけは、いわば抽象的な形で現にある。そういう場合が多いのは疑いない。劇作家を志す人は、想像力を働かせて話を作ろうとする。しかし、この心のあり方は疑ってかかったほうがよい。そういう漠然とした衝動から、価値ある戯曲がいくつも生まれたとは思えない。こういう場合、創作は、姿を変えた思い出にすぎなくなりがちだ。記憶の断片を入れた万華鏡を振るようなものである。私もかつて、ふと野心を起こして戯曲を考え出そうとしたことがある。田舎道を長く歩きながら何時間かかけ、何もないところから劇の物語を作り上げているつもりだった。ようやくある程度まとまったところで、いわば心の中で一歩引いて、全体を眺めた。するとたちまち、どこかで見たような気がし始めた。「この物語をどこで見たのだろう」と自問し、何分も頭を絞った末、自分がイプセンの『ヘッダ・ガーブレル』をもう一度発明したのだと分かった。つまり私たちは、何もないところから筋立てを取り出しているつもりで、実は記憶の倉庫をひっくり返していることが、じつに多い。'
t=seg('dt-c03-p14',2462,2480,'「'+j+'」［20］',['ヘッダ・ガーブレル'])
att(t,'"','"[20]',j,'ウィリアム・アーチャー','William Archer','原注[20]は『戯曲の書き方』24～25頁。')
cite(t,'archer-play-making-1912',24,25)
seg('dt-c03-p15',2482,2499,'もちろん、題材の新しさなどどうでもよく、最近の成功作をまねることに何の不満もない劇作志望者もいる。すぐに評判になりたいか、それ以上に、すぐに金を得たいと思っているのだ。たしかに、成功したばかりの戯曲の題材を取り上げ、自分の個性の力で作り変え、力強く独創的な作品にすることはできる。しかしふつうは、何度も井戸へ通う水がめは、しまいには割れて帰る、という古いことわざを思い出したほうがよい。ただまねる人も一時は人気を得、劇の技法もその人気を得る助けになるかもしれない。しかし大いに流行したものはすぐ別のものに場所を譲る。人生と同じく、芸術の根本の法則は変化である。まねるだけで満足する人は、長続きしないことで満足するしかない。私たちの記憶に一番長く残るのは、創り出し、かつ完成させる人だ。創り出す人か、あるいは完成させる人のどちらかでも、私たちは覚えている。ただの模倣者には短い出番があるだけで、やがて消える。今日でも、新しい道を開いたリリー、グリーン、キッドの作品は読まれている。マーロウ、ジョンソン、フレッチャーの頁も、シェイクスピアは言うまでもなく、私たちは喜んでめくる。かつて束の間は名を馳せた何十人もの模倣者は、名前だけが知られている。',['かつ','あるいは'])
q='悲劇的な状況は三十六しかありえない。シラーはもっと多く見つけようとしてひどく骨を折り、同じ数さえ見つけられなかった。'
t=seg('dt-c03-p16',2501,2545,'志は高いが経験の浅い劇作家は、新しい題材を探すのにひどく気をもむが、結局は無駄である。新しい感情や状況を求めて、扇情的なもの、奇怪なもの、神秘的なものを探しに遠くまで出かける。昨日、今日、明日の感情のありようには、根本的にはほとんど違いがありえないことに気づかないのだ。文明は洗練されたり衰えたりする。王国は興っては倒れ、言葉は発達しては消えていく。しかし男女の愛、友人どうしの愛、野心、嫉妬、羨望、利己心。こうした感情は残る。劇になる状況は三十六通りしかないと説く本が出ている。それはイタリアの劇作家ゴッツィの説をもとにしている。「'+q+'」［21］。その本の章題を見ただけでも、劇になる状況の数は、どう細かく分けるかの問題にすぎないことが分かる。「犯罪を追う復讐」「狂気」「致命的な軽率」「財産を失うこと」「野心」。当然ながら復讐にはいろいろあり、犯罪を追うのが雇われた探偵なのか、害をこうむった人なのか、国家機関の役人なのかによって違う。さらにその犯罪を取り巻く事情も、復讐する人物の性格も違えば、求める復讐は変わる。ほかの章題についても同じことがいえる。劇になる状況の数の下限については、合意できるかもしれない。しかしそこから先はきっと意見が分かれ、めいめいの性分に従って細分し、数を増やそうとする。下限がいくつかは、ここでは重要でない。大事なのは、鋭い目で劇を考える人たちが、その材料を少数の種類に分けられる点で一致していることである。その考えのもとには、今日私たちの感じる感情も昔と同じもので、風土や文明や理想の違いによって、より強く感じたり弱く感じたりするだけだという見方がある。もちろん、近代の発明は私たちの感情生活に影響を及ぼす。発明が戦争での勇敢さのあり方を、一世代前と比べてすらすっかり変えたことは、もはや誰もが知っている。勇敢さであることに変わりはないが、条件がまったく違うのであれば、劇ではまるで違う扱い方が必要だ。王政復古期の喜劇では、放蕩者が主人公だった。観客は彼の目を通して人生を眺め、その利己心の犠牲になる者を愚か者か、主人公との知恵比べに敗れるのも当然な人々だと見た。十八世紀初めには、他人への関心が育ち、人生をより公正に見る眼が養われていた。そのため強調点はすっかり変わり、感傷喜劇が生まれた。この新しい喜劇は登場人物も物語さえも王政復古期の喜劇とほぼ同じだが、材料の扱い方が変わり、『無頓着な夫』では、一世代前なら夫に向かったはずの私たちの共感が、不幸な妻に向かう。『腹を立てた夫』［22］では、タウンリー夫人の魅力や快活さが余すところなく描かれても、最後まで残るのは夫から見た彼女の姿である。',['無頓着な夫','腹を立てた夫'])
att(t,'Gozzi, that "','\"[21]',q,'ヨハン・ヴォルフガング・フォン・ゲーテ（ゴッツィとシラーについて）','Johann Wolfgang von Goethe','ポルティ初版冒頭が明記する『エッカーマンとの対話』の言葉。ベイカーはゴッツィの説として導入し、ゲーテによるシラーへの言及も一緒に引用している。')
cite(t,'polti-1895',1)
seg('dt-c03-p17',2547,2561,'今日の感傷は、一八五〇年から一八七〇年にかけての感傷とは違う。女子の高等教育、参政権の拡大、科学の問題が広く論じられるようになったことは、私たちから感傷を奪いはしなかったが、その姿を変えた。服装や習慣が変わったため、実際以上に違って見えさえする。エドワード・ノブロック氏の『時の道しるべ』［23］は、まさにその例だ。三つの世代が、私たちの目の前で、同じ物語を生きる。だが服装、考え方、身近な環境が変われば、どれほど違って見えることか。フランス演劇では、雇い主の喜劇や悲劇を眺めているとき、その家に雇われている人の一人として、乳母が登場するのは珍しくない。しかし乳母を通して、その家の人々の感情を探り、乳母自身の気持ちにもっとも重きを置いたのはブリユーが初めてだった。こうして生まれたのが『身代わりの乳母たち』［24］である。この事情を、ウィリアム・シャープ（フィオナ・マクラウド）は『ウスナの一族』の序文でこう総括する。',['時の道しるべ','身代わりの乳母たち','ウスナの一族'])
sharp=[
 (2563,2564,'呪われた家の言い伝えは、ある一人の劇作家や、一つの国、一つの時代が思い描いたものではない。……',[]),
 (2566,2580,'詩人が振り返るのが、テーバイの王家の悲劇であれ、アカイアの王家の悲劇であれ、リアの悲劇であれ、フィンの一族のケルト悲劇であれ、あまり知られていないもう一つのゲールの悲劇、ウスナの一族の悲劇であれ。またマラテスタ家の滅び、マクベス家の滅び、レイヴンズウッド家の滅びであれ、つねに同じ根源の力を、見もせず聞きもしないなら、目を向けても無駄である。その力は神々の不滅の血のように、今日の温かさを宿す血の中を流れている。その力を知るのが世に知られぬ物静かな人々であっても、天才の心を奪う言葉が星のように行進するところばかりでなく、語り歌の松明にも渡り火のように宿っても、やはり同じ力である。それはミュケナイの王や、タンバレインやアウラングゼーブの王座の傍ら、大領主や没落した貴族や従士たちのうちにあるだけではない。島や山に暮らす人々の揺さぶられる心のうちにあっても、同じように支配する。……',[]),
 (2582,2594,'……ある人を知っている。想像の世界に響く偉大な名を唱えるだけで、現代の劇の場面を呼び起こせる人である。メネラオス、ヘレネ、クリュタイメストラ、アンドロマケ、カッサンドラ、オレステス、盲目のオイディプス、エレクトラ、クレウサ、その他の名。名そのものが秘められた象徴だからではない。この友人は『アガメムノン』『供養する女たち』『アイアス』『コロノスのオイディプス』『エレクトラ』『イオン』を一度も見たことがない。そればかりか、ギリシャの芝居は何一つ見たことがない。だがギリシャ悲劇の三王者の劇それぞれに出る、あらゆる名の物語を知っている。……彼が喜ぶのはここだと、本人は言う。「というのも私は、心の中のこうした劇において、過去だけでなく現在にも生きているからだ。これらの名が示すのは、人の根源にある感情だ。アイスキュロスやソポクレスやエウリピデスのいにしえの門からと同じように、今日の自分自身の門からも、そこに入れる。」……',['アガメムノン','供養する女たち','アイアス','コロノスのオイディプス','エレクトラ','イオン']),
 (2596,2606,'古典的な天分の響きがいかにもフランス的なラシーヌが、自らの霊感の源になった昔の劇を見つめたのも、きっとこういう態度からだった。その天分の響きがいかにもイングランド的なスウィンバーンやブリッジズもそうだった。スペインのエチェガライも、心をかき乱す現代の『エレクトラ』を書く前に、そうした眼で見た。そのはっきり形をとった考えや色をまとう姿は、もとの悲劇の色あいや考えからじつに遠い。ガブリエーレ・ダンヌンツィオもまた、運命の足がもつれ、一叢の草にも足止めされ、舞い上がる埃をひと息吸うだけで毒に侵されるという、古くからの恐ろしい考えに取りつかれ、現代の劇のうちでもとりわけ心を乱す『死の都』を書く前に、そうした眼で見たのだ。［25］',['エレクトラ','死の都']),
]
su=[]
for a,b,j,em in sharp:
 i=f'dt-c03-sharp-{len(su)+1:02d}'
 r=seg(i,a,b,j,em);cite(r,'sharp-usna-1903');su.append(i)
d['groups'].append(dict(id='dt-c03-sharp-foreword',kind='quotation',members=[dict(segment_id=x) for x in su],separator='\n'))


d['scope']['included'][0]['description_ja']='原書の標題・献辞・著者序文、第1章・第2章全文（原注19件）、第3章冒頭からフィオナ・マクラウド『ウスナの一族』序文の引用末まで。全体は初稿。'
d['scope']['known_gaps'][0]['description_ja']='第3章の続き（電子翻刻2608行、古い感情と演劇の新しさ）から巻末まで未訳。第3章原注[1]～[25]は参照番号を保持、定義とリンクは章末で収録する。デュマ『ジョルジュ公妃』の採録英訳は利用根拠未確定。完稿後の全文見直しは未実施。'
d['provenance']['chapter_3_progress'].update(first_waiting_id='dt-c03-p18',next_source_line=2608,coverage_end_source_line=2606)

ranges={}
for s in d['segments']:
 if s['section_id']=='dt-c03':
  a=s['source_locations'][0]['line_start']; b=s['source_locations'][0]['line_end']
  for i in range(a,b+1):assert i not in ranges; ranges[i]=s['id']
assert not [(i,ls[i-1]) for i in range(2034,2607) if ls[i-1].strip() and i not in ranges]
class Dumper(yaml.SafeDumper):
 def ignore_aliases(self,data):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
def scalar(dr,s):return dr.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s and not any(l.endswith(' ') for l in s.splitlines()) else '"')
Dumper.add_representer(str,scalar)
rv=yaml.dump(d,Dumper=Dumper,allow_unicode=True,sort_keys=False,width=168).encode('utf-8')
assert yaml.safe_load(rv)==d and len(d['segments'])==393
sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')))
from translation_yaml import validate_document
err=validate_document(d,p.parent)
if err:raise ValueError(err)
assert p.read_bytes()==ob
tmp=p.with_suffix('.yaml.new');assert not tmp.exists();tmp.write_bytes(rv);tmp.replace(p)
print('Baker',len(d['segments']),'through line 2606; next 2608',sha256(rv).hexdigest())

