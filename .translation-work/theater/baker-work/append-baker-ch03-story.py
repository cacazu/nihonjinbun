from pathlib import Path
from hashlib import sha256
from datetime import date,timedelta
import sys,re,yaml
work=Path(__file__).resolve().parent
p=work.parent/'drafts/baker/dramatic-technique-en-ja.yaml'
fixed=(work/'theater-drama-36580.source').read_bytes()
ls=fixed.decode('latin1').splitlines()
ob=p.read_bytes(); assert sha256(ob).hexdigest()=='2aa4f0d6f60c07fcd91a9474bba67ed7be5b625ff07cf1a6aec5288ef47a0b1e'
d=yaml.safe_load(ob); assert len(d['segments'])==369 and d['segments'][-1]['id']=='dt-c03-ibsen-07'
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

seg('dt-c03-p05',2199,2210,'シェイクスピアが筋のある芝居を書いたこと、自分で新しい筋を考え出そうとしなかったこと。この二つは言うまでもない。そうする代わりに、当時すでに古びていた戯曲を書き直したり、今日なら中編小説と呼ぶようなものを舞台に移したりした。そうした小説はイタリア、スペイン、フランスから、原書か翻訳で彼のもとに届いた。これだけで形が整っていて、そのまま舞台にかけられると彼が思う物語は、一つもなかった［10］。冗長で無駄の多い話もある。出来事のごくあらましだけで、人物描写はほとんど、あるいはまったくなく、せりふは現実味に乏しいこともある。シェイクスピアが使う物語の一部分しか得られず、残りは別の物語や彼自身の想像に負うこともある。だが互いにどれほど違っていても、それらは一つ残らず、シェイクスピアの芝居の出発点だった。')
seg('dt-c03-p06',2212,2257,'ここまで挙げたさまざまな出発点のどれから始めるにしても、劇作家は、初めに物語がなくとも、結局は物語にたどり着かなければならない。人物から始めたとしよう。その人物について語るだけではすまない。それで一種の歴史は書けても、芝居はできない。どうしても行動によって、人物のとくに際立つ一つの性格やいくつかの性格、あるいは多面的な人間のありようを余すところなく示そうとすることになる。ある歴史の時代を劇にしようとするときにも、ほぼ同じことがいえる。その時代の主だった特徴を行動で示さなければならない。どうしても何らかの物語になる。たとえばベン・ジョンソンの『もの言わぬ女』［11］のモローズのように、劇作家が一つの性格、ここではどんな物音にも病的なほど敏感であることを強調したとしよう。ジョンソンが同時代の劇作家の多くより人物に重きを置き、物語に重きを置かなかったことはよく知られている。それでもこの劇でさえ、甥のドーフィンがモローズをだまし、モローズがドーフィンの小姓と結婚するという物語がある。シェイクスピアの『ヘンリー六世』三部作があまり読まれず、芝居になることはごくまれなのも、単に初期のやや未熟な作だからではない。さまざまな出来事を詰め込みながら、全体として効果をはっきりさせ、よく語られた物語に仕上げるのに必要なまとめ方が足りないからである。人物を例証する出来事を並べても、史実として同じ人物に起こり、実際の順序どおりだというほかに何のつながりもなければ、私たちは混乱しがちだ。伝記作者や歴史家の案内書が要る。どの出来事に重みを置くかを示してもらって、はじめて彼らの見た意味が私たちにも分かる。マーロウの『タンバレイン』［12］第一部を一気に読むと、互いにさほど違いのない征服の連続で、タンバレインが当時の世界を支配するまでを描いただけに思える。それ以上深く読まない人は、個々の場面や一節をほめながら、全体としては繰り返しが多く分かりにくいという。だがよく読むと、戦争や殺戮を描く数々の出来事の背後に、マーロウ自身が作り上げた、私たちを最後の場面へ向けて待たせ、期待させる関心の糸がある。初めはタンバレインの捕虜であり、後には献身的な妻となるゼノクレイトは、父のスルタンと夫とを和解させたいと願っている。その願いが満たされるのが、第一部の華やかな結末である。この関心の糸が、示された材料にある程度のまとまりを与え、出来事の山の中に小さな物語、すなわち始めと中ほどと終わりのあるものを作り出す。『タンバレイン』第二部を一つにまとめているのは、タンバレイン自身がすべてに勝てると言い切る時にも、抗しきれない見えざる力に直面している、という考えである。息子のひるむ弱さは彼にはとうてい理解できず、息子を殺す。最愛のゼノクレイトを救うために何も惜しまないのに、妻は病に倒れて亡くなる。そして彼自身も身体が衰え、これまで頼って無駄だったことのない部将たちも助けられずに、力尽きて死ぬ。ここでも、物語の要素が材料を一つにまとめている。',['もの言わぬ女','ヘンリー六世','タンバレイン','タンバレイン'])
seg('dt-c03-p07',2259,2278,'少し考えれば、人物から始めても、わずかなものにせよ最後には何らかの物語にたどり着かねばならないことは、着想、せりふの一片、一つの独立した場面、あるいはたんなる舞台の場所から始める芝居にも当てはまる。舞台の場所は、何かの出来事の背景でなければならない。その出来事も、次には物語の一部でなければ、すでに望ましくないと分かった挿話の羅列になる。同じように、離れた一場面も、いくつか連なる場面の一部にしなくてはならない。一つひとつがばらばらに見えないよう、まとまりを与えてやれば、何らかの物語ができあがる。せりふの一片は、登場人物たちが交わす、もっと大きな対話の一部分にならなければならない。人物を描けば、すでに見たように、何らかの物語が生まれる。劇作家が芸術上、道徳上の考えをはっきり示せるのは、人間を描いてこそである。人間という駒を動かして、感情を動かすのだ。するとすぐに、物語へ向かうことになる。ブリユーの『赤い法服』［13］は、フランスで司法の運用が個人の野心や策謀でかき乱されているという考えを例証する。それには物語がないのか。ムーゾンの希望、そこから生まれる出世のための策謀、その結果としての死は、確かに彼の物語である。ひとまとまりの出来事が、何かを始めから終わりまで展開させている。つまり物語を作っている。劇にはヤネッタとエチェパールの物語もある。ヴァグレ一家が第三の物語を与えていると言ってよくはないか。',['赤い法服'])
seg('dt-c03-p08',2280,2290,'芝居は、見たこと、考えたことのほとんど何からでも始められる。大筋でいえば、ある出発点がほかよりよいという理由はない。大事なのは、見たり考えたりしたことが劇作家の心を動かし、自分の感情を、またはそれとかかわるようになった登場人物の感情を伝えたいという思いが、意図を形にできるまで書かせることだ。ただし、物語から始める人は、着想や人物から始める人よりも、目標に近いことは疑いない。互いに何のつながりもない挿話は、寄席の寸劇や、さほど上等でないミュージカル・コメディーの台本にはなるかもしれない。だがごくわずかでも一つの物語にまとまらなければ、戯曲にはならない。')
seg('dt-c03-p09',2292,2301,'この点を強調する理由は二つある。近ごろ、新しい種類の戯曲には物語がないと言い張ろうとする向きがあること。もう一つは、劇作を始めたばかりの人の多くが、『稽古』のベイズに賛成しそうだからである。「筋立てってのは、立派なものを詰め込むためにあるんじゃないか。いったいそれ以外の何だ」。よい芝居を書くには、所定の幕数の中に詰め込めるだけの出来事を詰め込むとか、人物を表す例をできるだけ多く寄せ集めるとかいう話ではない。しかるべく展開させれば、狙った感情の反応を観客のうちにもっとも大きく起こす出来事を選ぶのだ。この誤りは後で詳しく考える。',['稽古'])
q='都会の事務員が、死ぬほど単調な暮らしに押しつぶされそうになり、オーストラリアへ行こうと思う。だが行かない。行動のすべてはそれである。また脇筋として、暮らしの死ぬほどの単調さと窮屈さに押しつぶされそうな店員の娘が、中年のやもめと結婚して、そこから抜け出そうとする。だがそうしない。'
t=seg('dt-c03-p10',2303,2319,'「まったく物語のない」新しい種類の芝居があると言い張る最近の試みも、詳しい検討には耐えない。物語はごくわずかかもしれないが、そうした芝居にもすべて物語はある。二つ例を取ろう。ウィリアム・アーチャー氏は、すぐれた著書『戯曲の書き方』［14］で、エリザベス・ベイカーの『鎖』［15］をこう要約する。「'+q+'」そして「まったく物語がない」と断言する。都会の事務員と店員の娘が、しようと思い立ったことをなぜしなかったのか、はっきりしないままで、現に収めたほどの成功をこの劇が収められたと信ずる読者がいるだろうか。だが、現にそうであるように、この二人がなぜ気を変えたかをはっきり示しているのなら、物語はあるはずだ。うんざりする境遇から抜け出そうと考える人々を見せ、なぜその考えを捨てるのかまで説明するのである。これが物語でなければ、何が物語なのか。',['戯曲の書き方','鎖','なぜ','なぜ'])
att(t,'as follows: "','\" He then',q,'ウィリアム・アーチャー','William Archer','ベイカー原注[14]では『戯曲の書き方』49頁の注。')
cite(t,'archer-play-making-1912',49)
seg('dt-c03-p11',2321,2332,'ハウプトマンの『織工』［16］も、物語のない芝居のもう一つの例とされる。十九世紀四十年代、ドイツの織工たちが置かれていた社会状況を、つながりのやや緩い数々の情景で見せる劇である。こうした芝居がもたらす結果は二つに一つである。示された社会状況を考えさせられるか、そうでないかだ。成功するには私たちの心を動かさなければならない。しかし動いた感情が何かにつながるためには、ただ心を動かされるだけでなく、芝居が何を意味するのかがはっきりしなければならない。『織工』は同情を呼び起こすが、意味がはっきりしないため、その先へ進ませてはくれないと考える人は多かった。いずれにせよ、『織工』にさえ何らかの物語がある。織工が雇い主に対して起こした反乱が、どう始まり、どう大きくなっていったかを私たちに語っているからだ。',['織工','織工','織工','織工'])
seg('dt-c03-p12',2334,2350,'「物語」をめぐる混乱には二つ原因がある。第一に、劇の物語というと、入り組んだ物語だけを意味すると思われがちである。すべての芝居に込み入った物語がなければならないというのはばかげている。ごくわずかなものであっても、すべての芝居に何らかの物語がなければならないというのは、否定できない。第二に、「物語」がしばしば「筋立て」の意味で使われ、しかも古い型の筋立て、つまり複雑で激しい感情の物語を、はらはらさせる展開と頂点によって巧みに組み立てた芝居を指す。アーチャー氏の『鎖』についての奇妙な発言は、第二の原因から来ている。芝居には「取り立てて言うほどの感情の緊張」はなく、緊張がなければ物語はありえない、と考えている。この劇には先行きを気にさせる意味での緊張はほとんどない。しかしアーチャー氏自身が、全四幕を通じ「観客をすっかり引きつけ」、「本当の熱狂を呼び起こした」と言っている。この言葉で、観客の感情が反応したことを認めているのだ。エリザベス・ベイカーは、入り組んだ筋立てや、先を気にさせることに頼る代わりに、人物への共感を使い、皮肉にきわめて巧みに効果を与える（第2幕、第3幕の終わりを見よ）。しかし、どちらの型の芝居でも、物語が排除されるわけではない。',['鎖'])


d['scope']['included'][0]['description_ja']='原書の標題・献辞・著者序文、第1章・第2章全文（原注19件）、第3章冒頭から「物語を〈筋立て〉と取り違える二つの理由」まで。全体は初稿。'
d['scope']['known_gaps'][0]['description_ja']='第3章の続き（電子翻刻2352行、物語と筋立ての違い・フィッチの作品の例）から巻末まで未訳。第3章原注[1]～[16]は参照番号を保持、定義とリンクは章末で収録する。デュマ『ジョルジュ公妃』とイプセン創作ノートの採録英訳の一部利用根拠は未確定。完稿後の全文見直しは未実施。'
d['provenance']['chapter_3_progress'].update(first_waiting_id='dt-c03-p13',next_source_line=2352,coverage_end_source_line=2350)

ranges={}
for s in d['segments']:
 if s['section_id']=='dt-c03':
  a=s['source_locations'][0]['line_start']; b=s['source_locations'][0]['line_end']
  for i in range(a,b+1):assert i not in ranges; ranges[i]=s['id']
assert not [(i,ls[i-1]) for i in range(2034,2351) if ls[i-1].strip() and i not in ranges]
class Dumper(yaml.SafeDumper):
 def ignore_aliases(self,data):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
def scalar(dr,s):return dr.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s and not any(l.endswith(' ') for l in s.splitlines()) else '"')
Dumper.add_representer(str,scalar)
rv=yaml.dump(d,Dumper=Dumper,allow_unicode=True,sort_keys=False,width=168).encode('utf-8')
assert yaml.safe_load(rv)==d and len(d['segments'])==377
sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')))
from translation_yaml import validate_document
err=validate_document(d,p.parent)
if err:raise ValueError(err)
assert p.read_bytes()==ob
tmp=p.with_suffix('.yaml.new');assert not tmp.exists();tmp.write_bytes(rv);tmp.replace(p)
print('Baker',len(d['segments']),'through line 2350; next 2352',sha256(rv).hexdigest())

