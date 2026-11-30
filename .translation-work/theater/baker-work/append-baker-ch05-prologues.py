from pathlib import Path
from hashlib import sha256
from datetime import date,timedelta
import sys,re,yaml
work=Path(__file__).resolve().parent
p=work.parent/'drafts/baker/dramatic-technique-en-ja.yaml'
fixed=(work/'theater-drama-36580.source').read_bytes()
ls=fixed.decode('latin1').splitlines()
ob=p.read_bytes(); assert sha256(ob).hexdigest()=='f617c8332fa791d0d8107bfec43b935a1e4689423c95be4a9f8e79be8954920b'
d=yaml.safe_load(ob); assert len(d['segments'])==828 and d['segments'][-1]['id']=='dt-c05-p47'
sid='pg-36580-2011'
assert next(s for s in d['sources'] if s['id']==sid)['sha256']==sha256(fixed).hexdigest()
def span(t,e,start=0):
 a=t.index(e,start);return dict(start=a,end=a+len(e),exact=e)
def seg(i,a,b,j,em=None,section='dt-c04',kind='paragraph',form=None,multiline=False):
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
def compare(id_,title,lang,url,edition,reason,ev=None,status='public_domain',jurisdiction='���{�E�č�'):
 right=dict(status=status,jurisdiction=jurisdiction,note_ja=reason)
 if ev:right['evidence_url']=ev
 d['sources'].append(dict(id=id_,role='comparison',title=title,languages=[lang],url=url,edition=edition,work_rights=right,transcription_rights=dict(status='unknown')))


def whole(t,ja,en,why,se=None,je=None):
 s=t['source_text']; j=t['translation_ja']
 x=span(s,s if se is None else s[:s.index(se)].rstrip())
 y=span(j,j if je is None else j[:j.index(je)].rstrip())
 t.setdefault('attributions',[]).append(dict(voice='quoted_person',name_ja=ja,name_original=en,source_span=x,translation_span=y,evidence_ja=why))
sec='dt-c05'
def ch(i,a,b,j,em=None,kind='paragraph',form=None,multiline=False):
 return seg('dt-c05-'+i,a,b,j,em,section=sec,kind=kind,form=form,multiline=multiline)
compare('flickinger-greek-theatre-1918','The Greek Theater and Its Drama','en','https://archive.org/details/greektheateritsd00flic','Roy C. Flickinger。シカゴ大学出版局、1918年、263頁。第5章原注[33]が挙げる1911年論文からの発展版。','著者（1876–1942）と1918年米国刊。日米の保護期間満了。','https://www.gutenberg.org/files/69095/69095-h/69095-h.htm')
s=next(x for x in d['segments'] if x['id']=='dt-c05-p45')
a=s['attributions'][0]
a.update(name_ja='ロイ・C・フリッキンガー',name_original='Roy C. Flickinger',evidence_ja='ベイカー1919年原刊141頁の脚注がフリッキンガーの1911年論文を示す。本人の1918年刊単著263頁でこのくだりを確認。ベイカーの引用末は「第2幕と第1幕」、フリッキンガー1918版は「第3幕と第2幕」。ベイカー本文の表記を変えず、版の異同を別記。')
cite(s,'flickinger-local-theatres-1911')
cite(s,'flickinger-greek-theatre-1918',263)
cite(s,'houghton-mifflin-1919',141)
s['source_locations'][-1]['url']='https://archive.org/details/dramatictechniqu00bakeuoft/page/141/mode/1up'
s=ch('richard-iii-scene',5473,5473,'第1幕第1場（ロンドン、通り。）',form='stage_direction')
whole(s,'ウィリアム・シェイクスピア','William Shakespeare','『リチャード三世』第1幕第1場の場指定。')
cite(s,'shakespeare-first-folio-1623')
s=ch('richard-iii-entry',5475,5475,'（グロスター公リチャード、一人で登場。）',form='stage_direction')
whole(s,'ウィリアム・シェイクスピア','William Shakespeare','『リチャード三世』第1幕第1場のト書き。')
cite(s,'shakespeare-first-folio-1623')
v=["グロスター　いまやわれらの不満の冬は、","このヨークの太陽によって輝かしい夏となった。","わが家の上に垂れこめた雲はすべて、","海の深い懐に葬られた。","いまやわれらの額は勝利の花輪で飾られ、","傷ついた武具は記念に壁へ掛けられる。","厳しい警報は楽しい集いに姿を変え、","怖ろしい行軍は愉快な踊りの拍子になった。","しかめ面の「戦」は、眉間のしわを伸ばした。","鎧を着せた馬にまたがって、","胆の小さい敵どもの魂を震え上がらせるかわりに、","いまは貴婦人の部屋で軽やかに踊る。","リュートの色めいた快い音に合わせて。","だが私は、戯れを弄するような姿に生まれず、","恋する顔で鏡に見入るようにもできていない。","私は粗雑にかたどられ、恋の威厳もなく、","軽やかに歩く気ままな娘の前で見栄を張れぬ。","私はこの美しい釣り合いを削られ、","偽りの自然に顔かたちをかすめ取られ、","不格好で作りかけのまま、時に先立って","息をするこの世界へ追い出された。まだ半分もできていない。","こうも足を引き、形をなさないので、","通りかかれば犬そえも私に吠える。","さて、この弱々しく笛の鳴る平和な時代、","私には時を過ごす楽しみもない。","せいぜい日なたに映るわが影を眺め、","自分の体の不格好さを長々と論じるくらいだ。","だから、この優雅な、口あたりのよい日々を","楽しませる恋人役ができないなら、","悪党をやってみせると決めた。","そしてこの時代の怠惰な楽しみを憎んでやる。","私はすでに策を置き、危ういきっかけを仕込んだ。","酔った者の予言や中傷や夢をもとに、","兄クラレンスと王とを、","互いに死ぬほど憎み合わせるためだ。","エドワード王が、私の狡猾さ、偽り、裏切りに劣らず","まことを重んじ公正なら、","今日、クラレンスは厳重に閉じ込められるはずだ。","ある予言によれば、「G」が、","エドワードの跡継ぎを殺すというのでな。","胸の奥に沈め、わが思い。クラレンスが来る。"]
assert len(v)==5517-5477+1
s=ch('richard-iii-speech',5477,5517,'\n'.join(v).replace('犬そえも','犬さえも'),form='verse',multiline=True)
whole(s,'ウィリアム・シェイクスピア','William Shakespeare','『リチャード三世』第1幕第1場、グロスター公の独白。')
cite(s,'shakespeare-first-folio-1623')
ch('p48',5519,5523,'シェイクスピアに導かれて、可能なら、この種の知らせは独白でなく、劇そのものの働きで伝えるべきだと、劇作家は理解するようになった。しかも、目の前の劇的な行動に夢中になった観客が、ほとんど無意識のうちに知るように、台本へ織り込まれなければならない。')
ch('p49',5525,5555,'しかし、必要な事情を劇的な行動のなかへ織り込むのが、ほとんど不可能なこともある。たとえばある芝居が、ジャコバイトの娘の運命を描いた。若い女性になった彼女の物語で劇的なことはすべて、六歳だったころ、父の死に伴ったおそろしい場面にあらかじめ決められている。子どもに消えない、強烈な印象を残した場面がどんなものであったか、どうにかして観客に、ごく早いうちに分からせなくてはならない。二十歳になって、場面の劇的な意味を観客が十分つかめるほど綿密に思い出すとは、とてもありそうにない。昔を知る人物を出して古い記憶を呼び起こす手はありきたりで、長い描写が入ってひと幕の動きを鈍らせかねない。この難題に直面した今日の劇作家は、コロス、独白、長い描写を避け、そうした必要な材料を一つの区切りに入れてきた。それは前置きなので、劇作家は自分で選んで、ほかの幕から「導入」あるいは、もっと多くは「プロローグ」と呼んで区別した。後者は紛らわしい用い方だ。歴史的には、幕の前に出て、これから始まる芝居に観客の好意を願う、一人あるいは一団の人物を指す。ごくまれに、プロローグはいくらかコロスに似て、芝居が十分な効き目を上げるには理解してもらわなくてはならない細目を述べた。劇作家は、この導入の区切りとほかの区切りとの結びつきは、ほかの区切り同士ほど近くないと感じ、この前置きの行動を「第1幕」でなく「プロローグ」と呼んだ。「エピローグ」と呼ばれるものにも、同じような事情がある。歴史的には、終わった芝居の登場人物か、全く新しい人物が、しばしば劇作家自身の書いたのではないせりふで、物語の意味を示すか、少なくとも最後の拍手を得ようと努めた。今日の劇作家は、すでに終わらせたらしい芝居の意味を示すか、もっと大きな構想のなかに収めたいとき、追加の一幕ではなく「エピローグ」と呼ぶほうを好むものを書く。',['第1幕','プロローグ'])
ch('p50',5557,5571,'劇作家は、プロローグやエピローグと呼ぶものが、ただの追加の一幕にならないよう、よく気をつけるべきだ。一幕は、ふつうの一幕より短いというだけで、幕でなくなり、プロローグやエピローグにはならない。大半のプロローグとエピローグが短いのは事実だが、それがほかと区別する特徴ではない。短いとすれば、劇作家が導入、つまりプロローグから本編へ、できるだけ早く移りたいか、あるいは劇そのものが終わったあと、エピローグでは長く観客を引き止められないと分かっているからだ。とはいえ、いつも短いわけではない。『マダム・サン＝ジェーヌ』［35］のプロローグは第2幕と同じ十七頁。『三階奥の下宿人が去るとき』［36］のプロローグは六十二頁ほどある。同じ劇のエピローグは五十六頁を占め、劇の一幕は七十八頁である。『ある有名な事件』［37］のプロローグは二十一頁だが、その後の各幕は八頁から十二頁で進む。',['マダム・サン＝ジェーヌ','三階奥の下宿人が去るとき','ある有名な事件'])
ch('p51',5573,5594,'また、一幕とほかの区切りとのあいだに、ほかのどの二つの区切りのあいだより長い時間が過ぎたからといって、それはプロローグやエピローグに変わらない。その幕とほかの幕のあいだが二十五年なら一幕でなくなり、プロローグやエピローグになるのか。それとも三十年いるのか。区切りと次の区切りのあいだの時間で、プロローグやエピローグという語を使うかを決めるのが、ばかげているのは明らかだ。『マダム・サン＝ジェーヌ』のプロローグが、あとの三幕の十九年前であるのは確かだが、出てくる人々は同じだ。第1幕と呼んでも同じである。『三階奥の下宿人が去るとき』は「プロローグ、芝居、エピローグから成る、たわいない空想」ではなく、三幕物と告知しても、同じように正しい。近ごろ『うまくいった災難』は二幕物とされ、各幕の前にプロローグが置かれた。番組表で新しく見えるというほかには、四幕物と呼ぶほうが正しかったかもしれぬ。ピネロの『レティ』の最後の区切りがエピローグと呼ばれるのを決めたのは、ほとんど作者の好みだけである。前の幕からわずか二年半あとで、同じ人々が登場する。同じくテニスンの『ベケット』のプロローグは、そう呼ぶと全体が六幕物になるというほかには、第1幕と呼んでもかまわない。ヘンリー・アーヴィング上演版の四幕とプロローグを、五幕と言っても正しい。',['マダム・サン＝ジェーヌ','三階奥の下宿人が去るとき','うまくいった災難','レティ','ベケット'])
ch('p52',5596,5617,'作者不詳の『じゃじゃ馬をならす』［38］は、シェイクスピアが題名の似た茶番風の喜劇のもとにした芝居だが、プロローグとエピローグのよい使い方を見せる。いたずらで、物乞いのクリストファー・スライが自分は貴族だと信じ込まされる。いたずらの一部として、彼の前で劇が演じられる。そのあいだ、ときおりスライは芝居に口をはさむ。スライと仲間たちが、エピローグのような部分を演じて、上演を終える。シェイクスピアがスライを出しながら、すぐ退かせて二度と出さないと、その仕組みは妙に不完全で物足りなく思える。エドワード・シェルドンの『恋物語』は、いわゆるエピローグとプロローグの正しい使い方を示す。短いプロローグの幕が下りるとき、年老いた司教は孫に、カヴァリーニとの恋を語っている。それから本編、つまり司教の物語が三幕にわたって繰り広げられる。それが今度は次第に消え、エピローグへ移る。司教が話し終えると、孫はそれでも、愛する娘と結婚しに出ていく。エピローグとプロローグによってシェルドン氏は、皮肉と対照を得て、本編をさらに大きい意味につなぎ、第3幕の終わりに観客が必ず抱く問い、「その後、あの人たちはどうなったのか」に答える。ここで、いわゆるエピローグとプロローグを使わなければ、材料をすっかり組み直さなくてはならず、おそらく扱いもぎこちなくなったろう。長い芝居をこのように、ごく短い芝居の内側に置くのは、いわゆるプロローグとエピローグの正当な使い方の一つである。',['じゃじゃ馬をならす','クリストファー・スライ','恋物語'])
ch('p53',5619,5629,'おそらくそれほどはっきり分けられないが、もう一つ正当な使い方を、『ある有名な事件』［39］のプロローグが示す。それがなくても、この戯曲は書けたかもしれない。だがそうなると、第1幕でアドリエンヌが囚人を自分の父と知る場に、もっと多くの事情説明が入る。過去を説明して呼び起こす感情のせいで、今は強い、その瞬間の感情への重点が、いくらかぼやけるだろう。明らかにこの芝居は、プロローグがあるため損するどころか得をしている。このプロローグは、あとの三幕からいくらか離れており、三幕が互いに結びつくほどはっきりとは、どれにも結びつかない。だから一幕より、プロローグと呼ぶほうがよいかもしれない。',['ある有名な事件'])
ch('p54',5631,5642,'むろんプロローグと一幕の区別は、何と名づけるかの問題で、舞台での効き目の問題ではない。エドワード・ノブロックの『奥さまのドレス』を見てほしい。第1幕第1場と第3幕第3場は、どちらも婦人の私室を舞台にし、ほかの部分よりも互いによく結びつく［40］。そのあいだにあるのは、じつはアンの夢をなす、一幕物の芝居だ。今日の語の使い方なら、ノブロック氏はこの二場をプロローグとエピローグと呼び、そのあいだにあるものを全部、芝居そのものと扱うこともできた。そうしたかどうかは、演じるうえではなんの違いも生まない。プロローグ、エピローグという二語を使うことが増えたのは、ただ、劇作家が材料相互の関係に見いだす微妙な違いを、語の使い分けで読者に強調したいという、劇作技法へのいっそうの自覚を示すだけだ。',['奥さまのドレス'])
ch('p55',5644,5654,'まとめれば、プロローグ、エピローグという語の最近の使い方には、今は混乱があるにせよ、実際に意味がある。その根拠にあるのはこういう事実だ。時には、物語と関係し、それに欠かせないが、幕と幕が結びつくほどにはどの幕とも結びつかない、短い区切りを、初めか終わりか、両方へ置くと、芝居の釣り合いが一番よく取れる。しかしプロローグとエピローグの名を一幕と置き換えて使ってはいけない。歴史的な意味のために、つまり芝居の前か終わりに幕の前で述べ、芝居への好意を得たり深めたりする韻文または散文のために取っておくべきである。これらの区切りには、別の名を見つけなくてはならない。「導入」と「終曲」ではどうか。')
d['scope']['included'][0]['description_ja']='標題・献辞・著者序文、第1～4章本文・原注全92件、第5章のプロローグ／エピローグ論（電子翻刻5654行）まで初稿収録。'
d['scope']['known_gaps'][0]['description_ja']='第5章の続き（電子翻刻5656行、幕の長さと原刊表）以降と索引は未収録。第5章原注[1]～[40]は呼出しを保持し、注定義とリンクは章末収録予定。所収英訳者・編集者の関わる引用利用根拠、扉・反復飾り・図案・索引の照合、完稿後の全文対照も未了。'

ranges={}
for s in d['segments']:
 if s['section_id'] =='dt-c05':
  a=s['source_locations'][0]['line_start']; b=s['source_locations'][0]['line_end']
  for i in range(a,b+1):assert i not in ranges; ranges[i]=s['id']
assert not [(i,ls[i-1]) for i in range(4575,5655) if ls[i-1].strip() and i not in ranges]
class Dumper(yaml.SafeDumper):
 def ignore_aliases(self,data):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
def scalar(dr,s):return dr.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s and not any(l.endswith(' ') for l in s.splitlines()) else '"')
Dumper.add_representer(str,scalar)
rv=yaml.dump(d,Dumper=Dumper,allow_unicode=True,sort_keys=False,width=168).encode('utf-8')
assert yaml.safe_load(rv)==d and len(d['segments'])==839
sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')))
from translation_yaml import validate_document
err=validate_document(d,p.parent)
if err:raise ValueError(err)
assert p.read_bytes()==ob
tmp=p.with_suffix('.yaml.new');assert not tmp.exists();tmp.write_bytes(rv);tmp.replace(p)
print('Baker',len(d['segments']),'through line 5654; next 5656',sha256(rv).hexdigest())















