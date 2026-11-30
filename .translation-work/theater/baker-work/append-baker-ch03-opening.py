from pathlib import Path
from hashlib import sha256
from datetime import date,timedelta
import sys,re,yaml
work=Path(__file__).resolve().parent
p=work.parent/'drafts/baker/dramatic-technique-en-ja.yaml'
fixed=(work/'theater-drama-36580.source').read_bytes()
ls=fixed.decode('latin1').splitlines()
ob=p.read_bytes(); assert sha256(ob).hexdigest()=='3de86c1b34e27d0d1908d217ec9c18dbd38d6aaad9a2810ec4e7994f07f3f32c'
d=yaml.safe_load(ob); assert len(d['segments'])==345 and d['segments'][-1]['id']=='dt-c02-note-15-text'
sid='pg-36580-2011'
assert next(s for s in d['sources'] if s['id']==sid)['sha256']==sha256(fixed).hexdigest()
# Match spelling of the independent translation in this series.
for s in d['segments']:
 if s['id'] not in ('dt-c02-p32','dt-c02-note-15-text'):continue
 s['translation_ja']=s['translation_ja'].replace('戯曲の作り方','戯曲の書き方')
 for ann in s.get('annotations',[]):
  ann['span']['exact']=ann['span']['exact'].replace('戯曲の作り方','戯曲の書き方')
 for r in [*s.get('attributions',[]),*(x['from'] for x in d['references'] if x['from']['segment_id']==s['id'])]:
  a=r.get('translation_span')
  if a:assert s['translation_ja'][a['start']:a['end']]==a['exact']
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
compare('binet-passy-1894','Notes psychologiques sur les auteurs dramatiques','fr','https://www.persee.fr/doc/psy_0003-5033_1894_num_1_1_1046','アルフレッド・ビネ／J・パッシー、『心理学年報』第1巻（巻年1894、パリ）、60～118頁。','1890年代公刊。パイユロン（1834–1899）、デュマ・フィス（1824–1895）、サルドゥ（1831–1908）らの取材を含む。パッシーをベイカー原注はPasseyと綴る。本文の英訳はベイカーの採録形を保持する。','https://doi.org/10.3406/psy.1894.1046')
compare('hart-sardou-1913','Sardou and the Sardou Plays','en','https://archive.org/details/cu31924027325772','ジェローム・A・ハート著、J. B. Lippincott、フィラデルフィアおよびロンドン、1913年。','1913年の米英刊。原注[2]に版元・米国刊行地・頁127の記載。')
limit=date(2007,12,31)+timedelta(days=3794)
assert limit<date(2018,12,29)
compare('dunsany-five-plays-1914','Five Plays: King Argimēnēs and the Unknown Warrior','en','https://archive.org/details/cu31924013609023/page/86/mode/1up','ダンセイニ卿、Mitchell Kennerley、ニューヨーク、1914年版86頁。','1914年米・英刊、著者1957年没。米国では1914年公表で満了。日本は旧死後50年の2007年末に英米と同じ最大3794日の戦時加算を見込んでも2018年5月までに満了するため、2018年末の延長で復活しない。','https://www.bunka.go.jp/seisaku/chosakuken/hokaisei/kantaiheiyo_chosakuken/1411890.html')
compare('binet-curel-1894','F. de Curel, notes psychologiques','fr','https://www.persee.fr/doc/psy_0003-5033_1894_num_1_1_1047','アルフレッド・ビネ、『心理学年報』第1巻（巻年1894、パリ）、119～173頁。','1890年代公刊。ビネ1857–1911年、取材対象の劇作家フランソワ・ド・キュレル1854–1928年。','https://doi.org/10.3406/psy.1894.1047')
compare('ibsen-chater-workshop-1911','From Ibsen’s Workshop: Notes, Scenarios, and Drafts of the Modern Plays','en','https://archive.org/details/fromibsensworksh00ibseuoft/page/91/mode/1up','ヘンリック・イプセン著、A・G・チェイター英訳、ウィリアム・アーチャー序。ニューヨーク、Charles Scribner’s Sons、1911年、91～92頁。','英訳の1911年米国公刊を確認。ベイカー原注では第10巻、比較版書誌では第12巻。日本でのこの英訳固有の判定は訳者の人名典拠と初出の最終確認まで保留する。','https://books.google.com/books?id=FsziAAAAMAAJ',status='unknown',jurisdiction='米国では公有。日本の英訳権は確認中')
d['sections'].append(dict(id='dt-c03',parent_id=None,kind='chapter',origin='source',heading_segment_ids=['dt-c03-number','dt-c03-heading']))
seg('dt-c03-number',2034,2034,'第3章',kind='heading')
seg('dt-c03-heading',2036,2036,'題材から筋立てへ：道を開く',kind='heading')
q='戯曲のもとになる着想は、どうやって生まれるのでしょう。ありとあらゆる条件で生まれます。正確にどう生まれたか、たいていは分かりません。初めは題材を探してずいぶん時間を無駄にします。ところがある日、書斎にいても、道を歩いていてさえ、はっと立ち止まります。何かを見つけたのです。芝居が見えてきたのです。初めはただ一つの印象、言葉ではどうにも言い表せない頭の中の像があるだけです。仮にできるとして、そのとき感じていることをそのまま書き出しても、それのどこが面白いかを示すのはひどく難しいでしょう。とても深い意味のある着想を得たと夢に見て、目を覚ますと書き留め、読み直してみるとありふれた、手あかのついた考えだと分かるのに似ています。それから着想を追いかけます。逃げようとし、やっと捕まえても、まだ逆らって絶えず姿を変えます。喜劇を書きたいのに、着想のほうは「私を悲劇にしろ。さもなければ筋で見せる芝居にしろ」と叫びます。ようやくひとしきり格闘して、着想を手なずけます。'
t=seg('dt-c03-p01',2039,2064,'戯曲はほとんど何からでも始まる。ふと頭をよぎった一つの考え。堅く信じている、あるいはただ確かめてみたい、生き方や芸術についての考え。耳にした、あるいは想像で聞いたせりふの一片。見る人の感情を呼び起こす実在または想像の場所。前後に何があるかはまだ分からない、切り離された一場面。人混みにちらりと見え、なぜか劇作家の注意を引きとめた人、またはつぶさに観察した人。二人の人間、あるいは二つの境遇の違いや類似。新聞や本で読み、世間話で聞き、あるいは自分で見た、ちょっとした出来事。あるいは、ごくあらましだけ語られた物語や、これ以上ないほど詳しく語られた物語からでも、始まる。「'+q+'」［1］。')
att(t,'outmost detail. "','\"[1]',q,'エドゥアール・パイユロン','Édouard Pailleron','Binet／Passyの取材記録98–99頁を示すベイカー原注[1]。日本語はベイカー採録の英語から訳す。') if 'outmost detail.' in t['source_text'] else att(t,'utmost detail. "','\"[1]',q,'エドゥアール・パイユロン','Édouard Pailleron','Binet／Passyの取材記録98–99頁を示すベイカー原注[1]。日本語はベイカー採録の英語から訳す。')
cite(t,'binet-passy-1894',98,99)
q1='女の深い慈愛は、どういう状況に置かれたとき、もっとも鮮やかに表れるだろうか。サルドゥは『憎しみ』の序文で、自分の芝居の着想がどのように現れたかを語っている。「問題の形はいつも同じです。それは、未知数を求めなくてはならない一種の方程式として現れます。答えを見つけるまで、問題は私を放っておきません。」'
q2='あの人々［心底誠実で正直だが、経験も視野も狭い人々］に、彼らの狭い徳の外にも、真実なもの、善いものがありうると示してください。'
t=seg('dt-c03-p02',2066,2085,'サルドゥの『憎しみ』の背後にあったのは、独立した一つの考え、あるいは問いである。「'+q1+'」［2］。メーテルリンクは、自らの二つの芸術上の考えが正しいことを示そうとして、初期の『闖入者』『マレーヌ姫』『盲人たち』などを書いた。一つは、当時の大方の観客には何も起きていないように見えるところでも、きわめて劇的にできること。もう一つは、ある句を一部分あるいは全部繰り返すことで、大きな感情の効果が生まれうることだった。ズーダーマンの『マグダ』（『故郷』）は、マグダの言葉にひそむかもしれない悲劇を描き出すために書かれた。「'+q2+'」デュマ・フィスの『私生児』では、婚外子である息子は劇の終盤まで、父親を叔父だと思っている。「筋道からいえば、この先ははっきりしているように思われる。父と子は抱き合うはずだ。ところがデュマは反対に、息子に父の姓を名乗らせず、次のやりとりで芝居を終えるよう工夫した。',['憎しみ','憎しみ','闖入者','マレーヌ姫','盲人たち','マグダ','故郷','私生児'])
att(t,'query: "','\"[2]',q1,'ジェローム・A・ハート','Jerome A. Hart','原注[2]の出典。ハートがサルドゥの序文に言及する箇所を含む。')
att(t,"Magda's words: \"",'\" In ',q2,'マグダ（ズーダーマンの登場人物）','Magda','ベイカー本文で人物の発言として引用。原語版・英訳の採録形は別途確認。')
cite(t,'hart-sardou-1913',127)
seg('dt-c03-dumas-naturel-01',2087,2088,'父　ふたりきりのときには、おまえを息子と呼んでもよいだろうな。',['父'],form='dialogue')
seg('dt-c03-dumas-naturel-02',2090,2090,'息子　ええ、叔父さん。',['息子'],form='dialogue')
q='こんな冷ややかな結末に、ジムナーズ座の支配人モンティニーは衝撃を受けたらしい。デュマに「二人を抱き合わせたまえ。そうすれば、上演は少なくとも三十回増える」と言った。デュマは答えた。「最後の一語は削れません。あれを言わせるためにこの芝居を書いたのです。」'
t=seg('dt-c03-p03',2092,2105,q+'」［3］。ダンセイニ卿も『アルギメネス王』の最後の言葉については、同じ思いだったのではないか。この芝居全体が、習慣と環境のほとんど抗いがたい力を描いているように思われる。幕が開くと、アルギメネス王は彼から王位を奪った者たちの奴隷となり、飢え、こき使われている。王の飼い犬が病気だというので、死ねばごちそうにありつけると、仲間の奴隷と熱心に話している。終幕では、反乱にすっかり成功し、見渡す限りのすべてを治めている。そこへ来た使者の知らせに不意を突かれると、たちまち奴隷だった頃の強い欲望に引き戻され、デュマの『息子』と同じく、とっさに口を開く。',['アルギメネス王','息子'])
cite(t,'binet-passy-1894',77)
du=[]
for a,b,j,form,em in [
 (2107,2108,'（ダルニアク王の家臣が駆け込む。アルギメネス王を見てぎょっとし、驚きに目を見張る。）','stage_direction',None),
 (2110,2110,'アルギメネス王　何者だ。','dialogue',['アルギメネス王']),
 (2112,2112,'男　王の犬の世話をする者です。','dialogue',['男']),
 (2114,2114,'アルギメネス王　何をしに来た。','dialogue',['アルギメネス王']),
 (2116,2116,'男　王の犬が死にました。','dialogue',['男']),
 (2118,2118,'アルギメネス王と家来たち　（獰猛に、飢えをあらわにして。）骨だ！','dialogue',['アルギメネス王と家来たち','（獰猛に、飢えをあらわにして。）']),
 (2120,2121,'アルギメネス王　（何が起こり、自分がどこにいるか、ふいに思い出して。）亡き王と一緒に埋葬せよ。','dialogue',['アルギメネス王','（何が起こり、自分がどこにいるか、ふいに思い出して。）']),
 (2123,2123,'ザーブ　（抗議する声で。）陛下！','dialogue',['ザーブ','（抗議する声で。）']),
 (2125,2125,'（幕。）［4］','stage_direction',['（幕。）']),
]:
 i=f'dt-c03-argimenes-{len(du)+1:02d}'
 row=seg(i,a,b,j,em,form=form);cite(row,'dunsany-five-plays-1914',86);du.append(i)
d['groups'].append(dict(id='dt-c03-dunsany-excerpt',kind='quotation',members=[dict(segment_id=x) for x in du],separator='\n'))
q1='アンソニーとロバーツのモデルになった二人が実際に争うところを見て、釣り合いを欠いた強い個性どうしが正面からぶつかれば、いかに無益で、何も成し遂げられないかを悟ったことで、ゴールズワージー氏の頭に生まれた。二人を資本と労働の環境に置いたのは偶然だった。現実には、どちらも資本家ではないにせよ、少なくとも資本の側に立っていた。'
q2='ド・キュレル氏の戯曲の出発点は心理にある。彼を引きつけるのは、何らかの問題を提起する奇妙な状況だ。「あのような事情のもとで、私たちの心には何が起こっていたのだろう」と自らに問うのである。『聖女の裏面』もそうだった。ド・キュレル氏は次のようなことを考えていた。ある女が殺人の容疑で捕らえられた。有力者の庇護を得て裁判の手続きは止まった。女は正気でないとされ、精神病院に閉じ込められた。数年後、女はとうとう逃げ出し、ひそかに家に戻り、子どもたちの遊ぶ部屋の扉を不意に開く。芝居の着想は、こうして一枚の絵のような姿で彼に訪れた。実に細かく具体的な絵で、彼は想像の中で、子どもたちが仰天し、子守が恐ろしさのあまり助けを呼び、夫が妻を部屋に入れるまいと駆けつけるところまで見たのだ。'
t=seg('dt-c03-p04',2127,2163,'ジョン・G・ホイッティアの詩『バーバラ・フリーチー』は、クライド・フィッチが同名の戯曲を書き始めるきっかけとなる情景、あるいは出来事を与えた。『シラノ・ド・ベルジュラック』、『ベッキー・シャープ』の名でよく知られる『虚栄の市』の数多い脚色、『ペグ・オー・マイ・ハート』『リップ・ヴァン・ウィンクル』『ルイ十一世』では、おそらく中心人物を描くことが出発点だった。目にした人であれ、想像した人であれ、歴史上の人物であれ、物語の人物であれ、劇作家の課題はサルドゥが『ラバガス』で取り組んだものと同じである。主人公の性格のさまざまな面をもっともよく示す物語を見つけることだ。時には、同じ作者の『善良な村人たち』のように、風習やしきたりを描くべき田舎の人々の一団が出発点となる。この芝居の場合、貪欲な農民たちが遊びに来るパリの人々を嫌いながら、金づるにしようと、どんな出迎え方をするかを示すのである［5］。ウィリアム・アーチャー氏によれば、『闘争』は「'+q1+'」［6］。サルドゥは『テオドラ』で、自分が興味を抱いた歴史の一時代を再構成しようとした［7］。さらに別の出発点もある。「'+q2+'」［8］。イプセンの『人形の家』の起こりは、「近代悲劇のための覚え書き」と題する最初のメモに見ることができる。',['バーバラ・フリーチー','シラノ・ド・ベルジュラック','ベッキー・シャープ','虚栄の市']) 
# Publisher order puts Vanity Fair before Becky Sharp; match each art-title independently.
last=t['annotations']; assert last
for title in ['ペグ・オー・マイ・ハート','リップ・ヴァン・ウィンクル','ルイ十一世','ラバガス','善良な村人たち','闘争','テオドラ','聖女の裏面','人形の家']:
 last.append(dict(side='translation',kind='emphasis',span=span(t['translation_ja'],title)))
att(t,'points out that Strife "','\" [6]',q1,'ウィリアム・アーチャー','William Archer','『戯曲の書き方』18～19頁の注から。')
att(t,'source is this: "','\"[8]',q2,'アルフレッド・ビネ（ド・キュレルについて）','Alfred Binet','『心理学年報』第1巻121頁に対応する記述。')
cite(t,'binet-passy-1894',66)
cite(t,'archer-play-making-1912',18,19)
cite(t,'binet-curel-1894',121)
ib=[]
for a,b,j,form in [
 (2165,2165,'ローマ、1878年10月19日。','heading'),
 (2167,2170,'精神を律する法が二種類、良心も二種類ある。一つは男のうちにあり、女のうちにあるもう一つは、それとはまるで違う。互いを理解しない。だが実際の暮らしでは、女は、女ではなく男であるかのように、男の法によって裁かれる。',None),
 (2172,2174,'芝居の妻は、ついには何が正しく何が誤っているのか分からなくなる。一方には自然に湧く感情があり、他方には権威への信頼があって、彼女はすっかり惑わされてしまう。',None),
 (2176,2179,'今の社会で、女は自分自身でいることができない。ひたすら男の社会であり、法は男が組み立て、女の行いを男の目で裁く司法制度があるからだ。',None),
 (2181,2184,'彼女は偽造をした。夫を愛し、命を救うためにしたのだから、誇りに思っている。しかし平凡な名誉の原則を守る夫は法の側に立ち、男の目でこの問題を見る。',None),
 (2186,2194,'心の葛藤。権威を信ずる心に圧倒され、迷い、自分に子どもたちを育てる道義上の権利があるか、その力があるか、自信を失う。苦々しさ。現代社会の母親。種を残す役目を終えると、去って死んでいくある種の虫にも似ている。生きることへの愛、夫と子どもと家族への愛。時折、女らしく思いを振り払う。不安と恐怖が不意に戻る。何もかも一人で耐えねばならない。破局が迫る。容赦なく、避けようもなく。絶望、葛藤、破滅。',None),
 (2196,2197,'（クロクスタは不名誉な振る舞いで裕福になった。いまやその繁栄は何の役にも立たず、名誉を取り戻せない。）［9］',None),
]:
 i=f'dt-c03-ibsen-{len(ib)+1:02d}'; row=seg(i,a,b,j);cite(row,'ibsen-chater-workshop-1911',91,92);ib.append(i)
d['groups'].append(dict(id='dt-c03-ibsen-workshop-excerpt',kind='quotation',members=[dict(segment_id=x) for x in ib],separator='\n'))


d['scope']['included'][0]['description_ja']='原書の標題・献辞・著者序文・第1章と第2章全文（原注19件）、第3章冒頭からイプセンの創作ノートの抜粋末まで。全体は初稿。'
d['scope']['known_gaps'][0]['description_ja']='第3章の続き（電子翻刻2199行のシェイクスピアの段落）から巻末まで未訳。第3章原注[1]～[9]は参照番号を保持、定義とリンクは章末で収録する。デュマ『ジョルジュ公妃』の採録英訳とイプセン創作ノートの採録英訳の一部利用根拠は未確定。完稿後の全文見直しは未実施。'
d['provenance']['chapter_3_progress']=dict(first_waiting_id='dt-c03-p05',next_source_line=2199,coverage_end_source_line=2197,dunsany_quote_units=len(du),ibsen_quote_units=len(ib))
ranges={}
for s in d['segments']:
 if s['section_id']=='dt-c03':
  a=s['source_locations'][0]['line_start']; b=s['source_locations'][0]['line_end']
  for i in range(a,b+1):assert i not in ranges; ranges[i]=s['id']
assert not [(i,ls[i-1]) for i in range(2034,2198) if ls[i-1].strip() and i not in ranges]
class Dumper(yaml.SafeDumper):
 def ignore_aliases(self,data):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
def scalar(dr,s):return dr.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s and not any(l.endswith(' ') for l in s.splitlines()) else '"')
Dumper.add_representer(str,scalar)
rv=yaml.dump(d,Dumper=Dumper,allow_unicode=True,sort_keys=False,width=168).encode('utf-8')
assert yaml.safe_load(rv)==d and len(d['segments'])==369
sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')))
from translation_yaml import validate_document
err=validate_document(d,p.parent)
if err:raise ValueError(err)
assert p.read_bytes()==ob
tmp=p.with_suffix('.yaml.new');assert not tmp.exists();tmp.write_bytes(rv);tmp.replace(p)
print('Baker',len(d['segments']),'through line 2197; next 2199',sha256(rv).hexdigest())

