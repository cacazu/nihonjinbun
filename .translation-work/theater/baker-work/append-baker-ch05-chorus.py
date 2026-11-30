from pathlib import Path
from hashlib import sha256
from datetime import date,timedelta
import sys,re,yaml
work=Path(__file__).resolve().parent
p=work.parent/'drafts/baker/dramatic-technique-en-ja.yaml'
fixed=(work/'theater-drama-36580.source').read_bytes()
ls=fixed.decode('latin1').splitlines()
ob=p.read_bytes(); assert sha256(ob).hexdigest()=='4adb80b9b9f0ba055a37b456c4c16392cfbc5c40b18179e4364f979f949594ea'
d=yaml.safe_load(ob); assert len(d['segments'])==818 and d['segments'][-1]['id']=='dt-c05-p43'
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
ch('henry-v-act',5341,5341,'第2幕',form='stage_direction')
ch('henry-v-prologue',5343,5343,'前口上',form='stage_direction')
s=ch('henry-v-entry',5345,5345,'（ファンファーレ。コロス登場。）',form='stage_direction')
whole(s,'ウィリアム・シェイクスピア','William Shakespeare','『ヘンリー五世』第2幕のコロス。')
cite(s,'shakespeare-first-folio-1623')
v=["コロス　いまイングランドの若者はみな燃え立ち、","絹をまとった戯れは衣装戸棚に置かれたまま。","武具師たちは栄え、名誉を思う心だけが","男たちの胸を支配している。","いまや彼らは牧場を売って馬を買い、","キリスト教国のすべての王の鑑に従い、","翼のある踵で、イングランドのメルクリウスたちとなる。","いまや空には「期待」が座して、","柄元から切っ先まで剣を覆い、","帝冠、王冠、爵位の冠を並べている。","ハリーとその従者たちに約束された冠を。","この恐ろしい準備を確かな知らせで知った","フランスの者らは恐れに震え、","青ざめた策略をもって、","イングランドのもくろみをそらそうとする。","おおイングランド。大きな心を持つ小さな体のように、","おまえは内なる偉大さをかたどった国だ。","子らがみな情けを持ち、生まれた国に忠実なら、","名誉がさせてみたいことを、おまえはどれほど成し遂げられることか！","ところが、おまえの落ち度を見よ。フランスがおまえの中で、","うつろな心の巣を探し出し、そこを","裏切りの金貨で満たす。買収された男が三人。","一人はリチャード、ケンブリッジ伯。二人目は","ヘンリー、マシャムのスクループ卿。三人目は","ノーサンバーランドの騎士、サー・トマス・グレイ。","フランスの金（ギルト）のため、ああ本当に罪（ギルト）だ、","おびえるフランスと結んで謀議を固めた。","この男らの手で、王の誉れたる人は死なねばならぬ、","地獄と裏切りが約束を果たすなら、","フランスへ出帆する前に、サウサンプトンで。","いましばらくお待ちあれ。わたしたちは","距離の無理を引き受け、何とか芝居にしてみせましょう。","金は払われ、裏切り者は話をつけた。","王はロンドンを発ちました。さあ皆さま、場は","いまサウサンプトンに移ります。","いまの劇場はそこ。皆さまもそこでお座りください。","そこからフランスへお連れし、無事に","お戻りいただけるよう、狭い海峡に魔法をかけ、","穏やかに通してもらいます。できることなら、","この芝居で誰の腹の具合も悪くさせたくはない。","ただし王が現れる時まで、いやその時までこそ、","サウサンプトンに場を移すとしましょう。（退場。）『ヘンリー五世』"]
assert len(v)==5388-5347+1
s=ch('henry-v-chorus',5347,5388,'\n'.join(v),['ヘンリー五世'],form='verse',multiline=True)
whole(s,'ウィリアム・シェイクスピア','William Shakespeare','『ヘンリー五世』第2幕のコロス。gilt/guiltの掛詞は日本語に音を補記。')
cite(s,'shakespeare-first-folio-1623')
ch('p44',5390,5410,'観客が物語だけにはさほど興味を持たず、人物描写にもっと関心を持つようになると、各幕では、中心人物が前の幕を受けて成長し、次の幕へ向かうところを見たがる。変化を見せられず、聞かされるだけでは、ますます納得しなくなった。人を変える力は、目の前で働かなくてはならないと、観客は求めた。そのため無言劇とコロスは消えた。『慈悲深い夫人』［31］では、第4幕と第5幕のあいだに起きたということに、観客は強く異を唱えなかった。芝居全体をただの物語として受け取ったからだ。しかし『アイリス』で、アイリスが道徳的に崩れていく重大な段階がみな第4幕と第5幕のあいだに起きたと作者が観客に受け入れさせようとしたとき、かなりの異議が出た。これに比べ、『愉快なクエックス卿』［32］の第3幕のソフィー・フルガーニーや、『デイン夫人の弁明』第4幕のデイン夫人のように、大きな変化を観客が見守れる方が、はるかに納得がいく。いま終わった幕間に時間がたち、環境も変わって、そのため人柄が大きく変わったものとするだけでは、今日は足りない。劇作家が幕間に経過したものとできるのは、次の幕の出来事と人物描写によって、まったくありそうに見せられるだけの時間である。前の幕の終わりから何があったか、知らせなければならない場合にも、当の幕のうちで巧みに事情を示すことだけに頼らねばならない。',['慈悲深い夫人','アイリス','愉快なクエックス卿','デイン夫人の弁明','幕間'])
q='ユージン・ウォルターの『全額支払い済み』の第2幕の終わり近く、エマ・ブルックスがウィリアムズ船長に電話をかけ、会う約束をする。次の幕で、舞台はウィリアムズ船長の居室へ移る。そのあいだに劇中の時計は十五分ほど戻っている。間もなく電話のベルが鳴り、同じ約束がもう一度交わされるからだ。言い換えれば、第2幕は部分的に第1幕と時間が重なるが、場所は異なる。'
s=ch('p45',5412,5422,'最近のやり方では、各幕がいくらか重なってはならないとは、もう言わない。「'+q+'」［33］。『覆面』にも同じ使い方がある。最後の幕の初め、眠そうにカードをしている一団が、防犯ベルに驚かされる。前の幕の山場をなしたのは、同じベルだった。',['全額支払い済み','覆面'])
att(s,'overlap. "','"[33]',q,'引用の執筆者（同定中）','Unidentified author of the quotation','ベイカーの引文。第5章原注[33]の表記と内容が食い違うため、別途出所を調査。原文の幕番号も改変しない。')
ch('p46',5424,5432,'舞台外の時間でいちばん扱いにくいのは、幕の途中や幕と幕のあいだではない。芝居が始まる前の時間である。そこでは、観客が芝居を分かって追っていくには、幕が開くとすぐに知らなければならない出来事が起きている。物語から筋立てへ進むとき、すべての劇作家にこの問題がある。芝居を理解する土台になる過去の出来事と、人物にかかわる事実を、どう観客の頭に入れるかである。初期の劇作家たちは、ここでもコロスと無言劇で、この問題を不器用に解いた。')
ch('troilus-prologue-title',5434,5434,'前口上',form='stage_direction')
v=["舞台はトロイア。ギリシアの島々から、","傲慢な王子たちが、高貴な血をたぎらせて、","アテナイの港に船を送り集めた。","むごい戦の手先と道具を、","ぎっしり積んで。小王冠をかぶる六十九人は、","アテナイの湾を出て、","フリュギアへ向かった。そして誓った。","トロイアを蹂躙すると。その強固な城壁の内では、","奪われたヘレネー、メネラオスの妃が","放埒なパリスと眠っている。それが争いのもとだ。","一行はテネドスに着き、","深く水に沈む船はそこで吐き出す、","戦のために積んだ品々を。さてダルダノスの原野に、","元気でまだ傷のないギリシア勢が","見事な陣幕を張る。プリアモスの都の六つの門、","ダルダン、ティンブリア、ヘリアス、ケタス、トロイエン、","アンテノリデスの門は、重いかすがいと","ぴたりとかみ合う閂で、","トロイアの子らを堅く閉じ込める。","いま「期待」が落ち着かない心をくすぐり、","トロイア方もギリシア方も、","すべてを賭けさせる。そして、ここへ私が来た。","武装した前口上役だが、作者の筆や","役者の声に頼るのではなく、この題材に","合わせた身なりで、","見てくださる皆さまにお伝えする。","私たちの芝居は、それらの争いの意気込みも発端も飛び越え、","途中から始め、そこを出発点に、","芝居に収められるところまで進みます。","気に入るも、あらを探すも、お好きなように。","さて、うまく行くか、行かないか。戦の運しだい。［34］"]
assert len(v)==5466-5436+1
s=ch('troilus-prologue',5436,5466,'\n'.join(v),form='verse',multiline=True)
whole(s,'ウィリアム・シェイクスピア','William Shakespeare','『トロイラスとクレシダ』の前口上。ベイカー第5章原注[34]。','[34]','［34］')
cite(s,'shakespeare-first-folio-1623')
ch('p47',5468,5471,'技法が成長するにつれ、欠かせない事情を先に知らせるために、劇作家たちは無言劇やコロスを離れ、独白に進んだ。『リチャード三世』の幕開けのグロスター公リチャードは、名前を変えたコロスと、さほど違うものだろうか。',['リチャード三世'])
d['scope']['included'][0]['description_ja']='標題・献辞・著者序文、第1～4章本文・原注全92件、第5章の幕間と開幕前の事情説明（『ヘンリー五世』『トロイラスとクレシダ』の引用、電子翻刻5471行）まで初稿収録。'
d['scope']['known_gaps'][0]['description_ja']='第5章の続き（電子翻刻5473行、『リチャード三世』冒頭独白）以降と索引は未収録。第5章原注[1]～[34]は呼出しを保持し、注定義とリンクは章末収録予定。原注[33]の文献と本文引用の食い違いを調査中。所収英訳者・編集者の関わる引用の利用根拠、扉・反復飾り・図案・索引の照合、完稿後の全文対照も未了。'

ranges={}
for s in d['segments']:
 if s['section_id'] =='dt-c05':
  a=s['source_locations'][0]['line_start']; b=s['source_locations'][0]['line_end']
  for i in range(a,b+1):assert i not in ranges; ranges[i]=s['id']
assert not [(i,ls[i-1]) for i in range(4575,5472) if ls[i-1].strip() and i not in ranges]
class Dumper(yaml.SafeDumper):
 def ignore_aliases(self,data):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
def scalar(dr,s):return dr.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s and not any(l.endswith(' ') for l in s.splitlines()) else '"')
Dumper.add_representer(str,scalar)
rv=yaml.dump(d,Dumper=Dumper,allow_unicode=True,sort_keys=False,width=168).encode('utf-8')
assert yaml.safe_load(rv)==d and len(d['segments'])==828
sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')))
from translation_yaml import validate_document
err=validate_document(d,p.parent)
if err:raise ValueError(err)
assert p.read_bytes()==ob
tmp=p.with_suffix('.yaml.new');assert not tmp.exists();tmp.write_bytes(rv);tmp.replace(p)
print('Baker',len(d['segments']),'through line 5471; next 5473',sha256(rv).hexdigest())














