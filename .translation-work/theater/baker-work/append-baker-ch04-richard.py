from pathlib import Path
from hashlib import sha256
from datetime import date,timedelta
import sys,re,yaml
work=Path(__file__).resolve().parent
p=work.parent/'drafts/baker/dramatic-technique-en-ja.yaml'
fixed=(work/'theater-drama-36580.source').read_bytes()
ls=fixed.decode('latin1').splitlines()
ob=p.read_bytes(); assert sha256(ob).hexdigest()=='d3d95b8bba7f767a3667bc504114eb55ca9691caaed86c97acc7499205d47b89'
d=yaml.safe_load(ob); assert len(d['segments'])==597 and d['segments'][-1]['id']=='dt-c04-p34'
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
seg('dt-c04-p35',3936,3941,'『リチャード二世』には、いま引いた場ほど長くはなく、中心の状況も、タルボットと伯爵夫人の場より劇的でないと思う人も多そうな場面がある。それでもシェイクスピアは、なんと明快で納得のゆく結末に運び、なんとありそうな場面にしてみせることか。関係する人物の内面にすっかり入り込んで、もっとも大きく気持ちを動かすために、どれほど行き届いた準備をしたかに注目してほしい。',['リチャード二世'])
h=[[3943,3943,"（オーマール登場。）","stage_direction"],[3945,3945,"公爵夫人　息子のオーマールが来ました。","dialogue"],[3947,3951,"ヨーク公　オーマールだった男だ。\nリチャードの友だったのでその名はなくなった。\nおまえも今はラトランドと呼ばねばならぬ。\n新たに立った王に、偽りなく末永く忠誠を尽くすと、\n私が議会でこの子の保証をしたのだから。","verse"],[3953,3954,"公爵夫人　よく来ましたね。今は誰がすみれぞな、\n新たに来た春の緑の懐にちりばめられるのは？","verse"],[3956,3957,"オーマール　母上、知りませんし、さして気にもなりません。\n神のみぞ知る、すみれの一つであろうとなかろうと、私は同じです。","verse"],[3959,3961,"ヨーク公　よいか、この時代の新しい春には身を慎め。\n盛りになる前に摘み取られてはいかぬ。\nオックスフォードからは知らせがあったか。馬上試合と祝典は予定どおりか。","verse"],[3963,3963,"オーマール　私の知るかぎり、父上、予定どおりです。","dialogue"],[3965,3965,"ヨーク公　おまえも行くのだろう。","dialogue"],[3967,3967,"オーマール　神に妨げられなければ、そのつもりです。","dialogue"],[3969,3970,"ヨーク公　胸もとからのぞいている、あの封印は何だ？\nおや、顔が青いぞ。書きものを見せなさい。","verse"],[3972,3972,"オーマール　父上、大したものではありません。","dialogue"],[3974,3975,"ヨーク公　ならば誰が見てもかまわぬな。\n納得させてもらおう。その書きものを見せなさい。","verse"],[3977,3979,"オーマール　父上、どうかご勘弁ください。\n取るに足りぬことですが、\n少しわけがあって、人に見せたくないのです。","verse"],[3981,3982,"ヨーク公　私にもわけがあって見るのだ。\n心配だ、どうも……。","verse"],[3984,3986,"公爵夫人　何を心配なさるのです？\nきっと祝典の日の晴れ着をあつらえるために、\nこの子が署名した証文か何かでしょう。","verse"],[3988,3990,"ヨーク公　自分で自分に約束したか！　署名した証文を\nなぜ自分で持っている。おまえは愚かな女だ。\nおい、その書きものを見せなさい。","verse"],[3992,3992,"オーマール　どうかご勘弁を。お見せできません。","dialogue"],[3994,3996,"ヨーク公　納得させてもらおう。見せろといっているのだ。\n（息子の胸もとから引き抜き、それを読む。）\n謀反だ！　卑劣な謀反だ！　不埒者、裏切り者、下郎め！","verse"],[3998,3998,"公爵夫人　どうなさったのです、あなた？","dialogue"],[4000,4000,"ヨーク公　おい！　中に誰かおらぬか？","dialogue"],[4002,4002,"（召使い一人登場。）","stage_direction"],[4004,4005,"馬に鞍を置け。\nああ、神よお慈悲を、なんという裏切りだ！","verse"],[4007,4007,"公爵夫人　まあ、何事です、あなた？","dialogue"],[4009,4012,"ヨーク公　長靴をだ。馬に鞍を置け。\n（召使い退場。）\n今こそ私の名誉、命、信義にかけて、\nこの不埒者を訴えてやる。","verse"],[4014,4014,"公爵夫人　何があったのですか。","dialogue"],[4016,4016,"ヨーク公　静まれ、愚かな女。","dialogue"],[4018,4018,"公爵夫人　黙りません。何があったの、オーマール？","dialogue"],[4020,4021,"オーマール　母上、どうぞお気を鎮めてください。たかが\nこの哀れな命で償うだけです。","verse"],[4023,4023,"公爵夫人　命で償う！","dialogue"],[4025,4025,"ヨーク公　長靴を持ってこい。王のもとへ参る。","dialogue"],[4027,4027,"（召使い、長靴を持って再登場。）","stage_direction"],[4029,4030,"公爵夫人　打つのです、オーマール。かわいそうに、呆然として。\nあっちへお行き、この悪党！　もう二度と顔を見せるな。","verse"],[4032,4032,"ヨーク公　長靴をと言っておる。","dialogue"],[4034,4040,"公爵夫人　ねえ、ヨーク、どうするおつもりです？\nわが子の過ちを隠しておやりにならないのですか？\nほかに息子がいますか。この先、生まれる見込みがありますか？\n子を産める時はもう、年月が飲み干したのではありませんか。\n年老いた私からかわいい息子をもぎ取り、\nしあわせな母と呼ばれることを奪うのですか。\nあなたに似ていませんか。あなた自身の子ではありませんか。","verse"],[4042,4046,"ヨーク公　愚かな、血迷った女め。\nこの暗い陰謀を隠せというのか？\nここにいる十二人が聖餐を受け、互いに\n署名を交わして、オックスフォードで\n王を殺そうと誓ったのだぞ。","verse"],[4048,4049,"公爵夫人　この子は加わりませんから。\nここにとどめておけば、あとはこの子に何の関係があるのです？","verse"],[4051,4052,"ヨーク公　どけ、愚かな女め！　たとえこの二十倍も私の息子だったとしても、\n私は訴え出る。","verse"],[4054,4062,"公爵夫人　私がそうしたようにこの子を産む苦しみを\nあなたも味わったなら、もう少し情けがありましょうに。\nでも今、胸の内が分かりました。私があなたの寝床に\n不実を働き、この子は私生児であなたの子ではないと\nお疑いなのですね。\nいとしいヨーク、いとしい夫、そうはお思いにならないで。\n人が人に似るかぎり、誰よりあなたに似ています。\n私にも私の身内にも似ていません。\nそれでも私はこの子がかわいいのです。","verse"],[4064,4064,"ヨーク公　道を空けろ、手に負えぬ女め！（退場。）","dialogue"],[4066,4073,"公爵夫人　追いなさい、オーマール！　お父さまの馬に乗り、\n急いで駆けて王のところへ先につき、\n訴えられるより先に赦しを乞いなさい。\n私もすぐあとを追います。年を取っていても、\nヨークに負けず馬を駆れるはずです。\nボリングブルックがあなたを赦すまで、\n地にひざまずいたまま決して立ちません。さあ、早くお行き！\n（一同退場。）","verse"]]
for k,(a,b,j,form) in enumerate(h,1):
 s=seg(f'dt-c04-richard-ii-{k:02}',a,b,j,form=form,multiline=('\n' in j))
 whole(s,'ウィリアム・シェイクスピア','William Shakespeare','『リチャード二世』第5幕第2場、ベイカー所収抜粋。')
 cite(s,'shakespeare-first-folio-1623')
seg('dt-c04-p36',4075,4088,'状況だけを言うなら、十行ほど省いて、ヨークの「新たに立った王に忠誠を」から「その封印は何だ？」に、すぐ移ってもかまわない。だがそれでは、発見をなお劇的にする巧みな細部が失われる。息子がほんとうに不忠にかかわっているとは思いもしないことを示すヨークの言葉。嫌な話からそれようとする母の愛情ある試み。心がここにないオーマール。次に、封印された手紙の中身をすぐに明かすこともできるが、ヨークが「謀反だ！　卑劣な謀反だ！」と叫ぶまでの十五行は、父、母、息子それぞれの気持ちをはっきり示し、私たちの緊張を高める。父が謀反の中身をすぐには言わず、取り乱した母が何度も書面の中身を知りたがるあいだも、また状況が持続する。それからオーマールは、初めのせりふによく合う調子で、苦々しく言う。')
s=seg('dt-c04-richard-ii-reprise',4090,4091,'「たかが\nこの哀れな命で償うだけです。」',form='verse',multiline=True)
whole(s,'ウィリアム・シェイクスピア','William Shakespeare','直前に収録したオーマールのせりふを、ベイカーがここで再び引く。')
cite(s,'shakespeare-first-folio-1623')
seg('dt-c04-p37',4093,4102,'さらに、ヨークが長靴を手にするや部屋から飛び出し、公爵夫人が、王のもとまで追っていき息子の赦しを願う、と叫んでただちにそのあとを追うだけでも、場面に要る行動はそろったはずだ。しかしここでタルボットと伯爵夫人の場と同じ扱いをしていれば、かわいい子が死ぬかもしれない恐怖で、善悪の区別がつかなくなる母親が、あれほど見事に描かれることはなかった。最後に、場面の末尾のせりふが描く公爵夫人の姿によって、私たちはどれほど多くを得るだろう。こうしてシェイクスピアは、人物の内面に入り込むことで、五度も「状況を持続させる」。')
d['scope']['included'][0]['description_ja']='原書の標題・献辞・著者序文、第1～3章全文（原注50件）、第4章途中のシェイクスピア二作品比較（電子翻刻4102行）まで初稿収録。'
d['scope']['known_gaps'][0]['description_ja']='第4章の続き（電子翻刻4104行、ピネロ『治安判事』の例）から巻末まで未訳。第4章原注[1]～[27]は参照番号を保持、注定義とリンクは章末に収録する。『ジョルジュ公妃』『オベルレ家』『雷雨』のベイカー所収英訳の訳者・利用根拠は別途調査中。完稿後の全文対照、標題紙の意匠・反復区切り飾り・図案・巻末索引の照合は未実施。'

ranges={}
for s in d['segments']:
 if s['section_id']=='dt-c04':
  a=s['source_locations'][0]['line_start']; b=s['source_locations'][0]['line_end']
  for i in range(a,b+1):assert i not in ranges; ranges[i]=s['id']
assert not [(i,ls[i-1]) for i in range(2933,4103) if ls[i-1].strip() and i not in ranges]
class Dumper(yaml.SafeDumper):
 def ignore_aliases(self,data):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
def scalar(dr,s):return dr.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s and not any(l.endswith(' ') for l in s.splitlines()) else '"')
Dumper.add_representer(str,scalar)
rv=yaml.dump(d,Dumper=Dumper,allow_unicode=True,sort_keys=False,width=168).encode('utf-8')
assert yaml.safe_load(rv)==d and len(d['segments'])==641
sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')))
from translation_yaml import validate_document
err=validate_document(d,p.parent)
if err:raise ValueError(err)
assert p.read_bytes()==ob
tmp=p.with_suffix('.yaml.new');assert not tmp.exists();tmp.write_bytes(rv);tmp.replace(p)
print('Baker',len(d['segments']),'through line 4102; next 4104',sha256(rv).hexdigest())





