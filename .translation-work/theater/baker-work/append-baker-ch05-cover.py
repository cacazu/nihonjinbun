from pathlib import Path
from hashlib import sha256
from datetime import date,timedelta
import sys,re,yaml
work=Path(__file__).resolve().parent
p=work.parent/'drafts/baker/dramatic-technique-en-ja.yaml'
fixed=(work/'theater-drama-36580.source').read_bytes()
ls=fixed.decode('latin1').splitlines()
ob=p.read_bytes(); assert sha256(ob).hexdigest()=='486d69028950be6f0ec3d956ce1cd47619586e49ef6e5c191cc5d13cf7cb8eb6'
d=yaml.safe_load(ob); assert len(d['segments'])==796 and d['segments'][-1]['id']=='dt-c05-p35'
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
compare('steele-conscious-lovers-mermaid','Richard Steele: The Conscious Lovers','en','https://archive.org/details/richardsteele00stee','ジョージ・A・エイトケン編、マーメイド叢書。Fisher Unwin / Charles Scribner’s Sons。ベイカー第5章原注[24]。','初演1722年の原劇と初期マーメイド叢書版の保護期間は日米で満了。','https://ci.nii.ac.jp/ncid/BA45055290')
ch('p36',5171,5179,'かつてアマチュアにたいへん好まれた『ロシアの蜜月』［23］に、時間の難題のまずい扱い方がある。主人公は農民の服を着て退場し、せりふが何度か行き来しただけで、軍装にきちんと着替えて戻らなければならない。となると電光石火の早替えが要る。時間をつなぐ十分な場がないせいで、芝居のこの箇所で気まずい待ち時間が起きたことは一度や二度ではない。スティールが『思慮ある恋人たち』で、イザベラに若いベヴィルを舞台へ連れてこさせる時間を、ばかばかしいほど短くしていることに注目してほしい。どうやらベヴィルは一行を連れ、廊下の突き当たりで待っていたとしか思えない。',['ロシアの蜜月','思慮ある恋人たち'])
for k,(a,b,j,sk) in enumerate([[5181,5182,"イザベラ　でも、これ以上に切実な縁がここにあります。あなたのインディアナですよ。長く行方の知れなかった、あなたのお嬢さんです。","dialogue"],[5184,5184,"シーランド氏　ああ、わが子！　わが子よ！","dialogue"],[5186,5187,"インディアナ　恵み深い天よ！　本当でしょうか？　私がお父さまを抱いているのでしょうか？","dialogue"],[5189,5191,"シーランド氏　私もおまえを抱いている。思いが強すぎて言葉にならぬ。立て、立ちなさい、わが子よ。涙の流れるままにさせてくれ。ああ、妹よ！（彼女を抱く。）","dialogue"],[5193,5196,"イザベラ　いとしい姪よ、もう私の根も葉もない恐れや苦しい心配で、あなたを悩ませません。立派な恋人に厳しすぎる疑いをかけ、彼を不当に扱ったとすれば、あなたを案じるもっともな気持ちからだったことを汲んで、許してもらえればと思います。","dialogue"],[5198,5205,"シーランド氏　ああ、それならじゅうぶん埋め合わせをし、自ら喜びの使いになっておくれ。さあ今すぐ！　神のはからいがこのように驚くほど彼に味方したと知らせてくれ！　今こそ私には嫁にやる娘がいて、彼はもう断ることはあるまいと言ってくれ。今日のうちに花婿になるのだ。その父親の求める美点、財産も足りぬことはない。この申し出を受ければ、あらゆる徳への報いが待つと言ってくれ。（イザベラ退場。）いとしいインディアナよ！（振り向いて彼女を抱く。）","dialogue"],[5207,5209,"インディアナ　ではとうとう、私の恋に父の許しを得られたのですね。お父さまの惜しみない手が私の心を贈り、ベヴィルの寛大さにふさわしい贈り物にしてくださるのですね。","dialogue"],[5211,5215,"シーランド氏　ああ、この再会で、昔の苦しみは余りあるほど報われる！　父としておまえとやさしく過ごす何年もの時を失ってはしまったが、たった一日でこうしておまえを見つけ、これほどの幸せのうちに嫁に出すことができるとは！　十分すぎる、十分すぎる償いだ！　しかも、その恋人のすぐれたところは……。","dialogue"],[5217,5220,"インディアナ　ああ、彼のしたことをお話しする元気がまだありさえすれば！　親への務めがどんなに強く恋を抑えたか、隠し通したことで私がどれほどいっそう深く恩を受けたか。私の心を彼が勝ち取ったように、結びつく誇らしさと喜びはお父さまの心を温めましょう。","dialogue"],[5222,5223,"シーランド氏　徳から生まれる恋はなんとほめるべきものか！　彼を抱きしめたくてたまらぬ。","dialogue"],[5225,5226,"インディアナ　ほら、お父さま。おばがもううまくいって、お望みどおり彼を連れてきました。","dialogue"],[5228,5229,"（イザベラが、サー・ジョン・ベヴィル、若いベヴィル、シーランド夫人、シンバートン、マートル、ルシンダを連れて登場。）","stage_direction"],[5231,5233,"サー・ジョン・ベヴィル（入りながら）　どこです、どこでこの驚くことが起きたのです！　シーランドさん、このたびはお互い、なんとめでたいことでしょう。［24］","dialogue"]],1):
 t=ch(f'steele-lovers-{k:02}',a,b,j,form=sk)
 e='スティール『思慮ある恋人たち』第5幕、ベイカー所収。第5章原注[24]。'
 if a==5231:whole(t,'リチャード・スティール','Richard Steele',e,'[24]','［24］')
 else:whole(t,'リチャード・スティール','Richard Steele',e)
 cite(t,'steele-conscious-lovers-mermaid')
ch('p37',5235,5242,'経験の浅い劇作家は、召使いに上着を取ってこさせるとき、たちまち戻す。おかげで、五番街やニューポートのきちんと整った大邸宅では、服が家じゅうに散らばっているか、壁掛けがわりに掛けてあるかと思えてしまう。舞台の召使いの用足しの早さを見れば、劇作の基本原則「時間をむだにするな」で仕込まれたと分かる。経験を積んだ劇作家なら、そんな早さが現実らしく感じさせる力を壊すと分かっていて、用足しの時間を与えたように見える、ごく短い場面を書く。')
ch('p38',5244,5254,'電話と自動車は、若い劇作家にとって天の助けになった。電話を使えば、恋人はすぐそこの角の薬局からかけ、はやる心でずっと走り、エレベーターに乗って、長い時間つなぎの場を若い作者が書かずにすむ速さで登場できる。むろんこの恋人が自動車を持てるほど金持ちかぜいたくなら、その車の馬力の二乗に応じて、さらに遠くから電話できる。昔は、いや今でも、現実に照らすなら、いくらはやる恋人でも電話ボックスから家までたどり着けるだけ、舞台で何かが起きていなければならない。')
ch('p39',5256,5262,'だがここで劇作家は、スキュラとカリュブディスの板挟みになる。時間をつなぐ場を一つも書かなければスキュラに屈し、場を書いても芝居を進めず、ただ時間をつぶすならカリュブディスに屈する。最近のある戯曲では、時間の隙間を埋めなければならないたびに、市民の一団が話した。話はおもしろくなくはなく、人物もよく描かれていた。しかしその場では物語が少しも進まなかった。この難しさに『金』を書いていたブルワー＝リットンも出会った。',['金'])
t=ch('lytton-money',5264,5268,'はじめの三幕は、直すところはほとんど見つからないと思います。けれど第4幕で、B夫人とクララが出る二場、それにジョークと商人の場は、筋立てをあまり進めません。ただ、とくに最後の場は、着替える時間を取り、金から晩餐へ話題を滑らかに移すのに必要でした。この部分に何か手を入れるか、ご覧になればお分かりでしょう。［25］')
whole(t,'エドワード・ブルワー＝リットン','Edward Bulwer-Lytton','マクレディ宛書簡第63信。第5章原注[25]。','[25]','［25］')
cite(t,'lytton-macready-letters-1911')
ch('p40',5270,5280,'ここでの原則はこうである。長かろうと短かろうと、時間の空きを埋めるため書くものは、何であれ、芝居が頂点へ進むのを助けなくてはならない。『マクベス』も『ハムレット』も第4幕はこれにかなわないと言う人がいるかもしれない。しかし、もう少しよく考えれば、いずれも第4幕が物語全体にとってたいへん重要と分かるだろう。それぞれの表題と、物語より人物に関心を持つ現代の好みとから、その幕にまったく姿を見せない中心人物がとても恋しくなる。そのため、シェイクスピアの時代には物語がいちばん重んじられたと気づかず、マクベスやハムレットを中心としていないからこの幕は全体の動きをさまたげる、と早々と言いだすのだ。',['マクベス','ハムレット'])
ch('p41',5282,5293,'オトウェイの『救われたヴェネツィア』の時間の経過は見事に扱われている。第1幕の終わり近く、ピエールはジャフィアに、その晩十二時にリアルトで会う約束を取りつける。ピエール退場。すぐにベルヴィデラが現れ、ジャフィアに会う。二人の会話は四頁ほどしかないが、たいへん強く哀れを誘うので、聞く者は時間の正確な感覚を失う。幕間があり、次にピエールとアクィリーナの場が来る。これも三頁半だけで短いが、劇的で、物語をもつれさせる。だから、ジャフィアがリアルトで実際にピエールに会うときには、かなり時間がたち、いまは十二時だと無理なく信じられる。オトウェイは時間を埋めるのに、引き込まれる感情の場、幕間、時間をつなぐ場という三つの工夫を使ったのである［26］。',['救われたヴェネツィア','幕間','幕間'])
ch('p42',5295,5314,'ここまで述べた方法は、どれも時間を舞台の上で表すことにかかわった。物語を語るため必要な時間を、舞台の外で経過したものにできるなら、別の工夫を使える。それらの多くは幕を下ろすことにかかわる。近ごろは装置を替えずに比較的短い時間が経過したと示すため、幕がよく使われる。一群の人々が晩餐のため舞台を去るとき、幕を下ろし、晩餐を終えた一団が戻り劇の行動を再開するところで、再び上げる。ピネロの『アイリス』［27］第1幕でまさにそうなる。ベラスコ氏は『女』で、尋問が始まるところで幕を下ろし、尋問が山場に近づいたところで次の幕を上げた。『銀の箱』［28］は第1幕で二度幕を下ろすので、バースウィック家の食堂を「真夜中を少し回ったころ」「午前八時半」「バースウィック夫妻の朝食の時刻」に見ることができる。このような幕の使い方には道理があるが、重大な難点が一つある。芝居についていって夢中になっている私たちを、どきりとさせて、見ているのは人生そのものではなく、舞台の明らかな制限のもとで取捨選択して見せられた人生なのだという、不安な事実に戻してしまう。『銀の箱』の「真夜中を少し回ったころ」に始まる第1場は数分しか続かない。それなのに幕が「すぐまた上がる」と、八時間たったことを納得しなくてはならない。',['アイリス','女','銀の箱','銀の箱'])
ch('p43',5316,5339,'舞台の外の時間を扱うもっとも簡単な方法は、幕間か、幕の途中で幕を下ろしたときに、時間がたったことにすることである［29］。なんと多くの劇で、たとえばサー・アーサー・ピネロの初期の『慈悲深い夫人』でも、第4幕から第5幕まで、劇作家が好みでどれほど時間を置いてもよいあいだに、主人公は最終幕で生まれ変わったような人物になったことか！　上演された『帰ってきた男』では、薬物にとらわれ退廃してゆく若者が、しっかりした人物に、あまつさえ地主になるために必要なのは、サンフランシスコからホノルルへの船旅と、幕間だけである！　幕間の出来事は、医学上も道徳上も、そして劇の上でさえとあえて言おうか、見るものより重要になることが、実に多すぎる。だがなぜ劇作家のこの逃げ道をからかうのか。そうして幕間を使うのは、同じ題材か同じ人物を扱う二つの芝居を書く場合に、二部のあいだに長い年月がたったと暗示なり明言なりしてよいと、どんな劇作家にも認めることを少し広げただけだ。アイスキュロスの『縛られたプロメテウス』と『解放されたプロメテウス』のあいだに何千年もたったことになっていても、本気で異を唱える人はいない［30］。たしかに、幕と幕の間隔を、関係する題材の芝居と芝居の間隔と同様に扱うのは理にかなう。問題は経過したはずの時間ではなく、そのあいだに起きたという人柄の変化にある。演劇が今ますますそうなっているような、人柄を明かすものではなく、何より物語を伝えるものだったうちは、各幕に胸躍る劇的な出来事がありさえすれば、幕と幕のあいだにあれこれ起きたと告げられるだけで満足した。初期の劇は、無言劇やコロスでそれをした。',['慈悲深い夫人','帰ってきた男','幕間','縛られたプロメテウス','解放されたプロメテウス'])
d['scope']['included'][0]['description_ja']='標題・献辞・著者序文、第1～4章本文・原注全92件、第5章「時間をつなぐ場」、転換と幕間の効果（電子翻刻5339行）まで初稿収録。'
d['scope']['known_gaps'][0]['description_ja']='第5章の続き（電子翻刻5341行、『ヘンリー五世』のコロス）以降と索引は未収録。第5章原注[1]～[30]は呼出しを保持し注定義とリンクは章末収録予定。所収英訳者と編集者の関わる引用の利用根拠は調査中。完稿後の全文対照、扉・反復飾り・図案・索引の照合は未実施。'

ranges={}
for s in d['segments']:
 if s['section_id'] =='dt-c05':
  a=s['source_locations'][0]['line_start']; b=s['source_locations'][0]['line_end']
  for i in range(a,b+1):assert i not in ranges; ranges[i]=s['id']
assert not [(i,ls[i-1]) for i in range(4575,5340) if ls[i-1].strip() and i not in ranges]
class Dumper(yaml.SafeDumper):
 def ignore_aliases(self,data):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
def scalar(dr,s):return dr.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s and not any(l.endswith(' ') for l in s.splitlines()) else '"')
Dumper.add_representer(str,scalar)
rv=yaml.dump(d,Dumper=Dumper,allow_unicode=True,sort_keys=False,width=168).encode('utf-8')
assert yaml.safe_load(rv)==d and len(d['segments'])==818
sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')))
from translation_yaml import validate_document
err=validate_document(d,p.parent)
if err:raise ValueError(err)
assert p.read_bytes()==ob
tmp=p.with_suffix('.yaml.new');assert not tmp.exists();tmp.write_bytes(rv);tmp.replace(p)
print('Baker',len(d['segments']),'through line 5339; next 5341',sha256(rv).hexdigest())













