from pathlib import Path
from hashlib import sha256
from datetime import date,timedelta
import sys,re,yaml
work=Path(__file__).resolve().parent
p=work.parent/'drafts/baker/dramatic-technique-en-ja.yaml'
fixed=(work/'theater-drama-36580.source').read_bytes()
ls=fixed.decode('latin1').splitlines()
ob=p.read_bytes(); assert sha256(ob).hexdigest()=='266d0ab09d9f119a6d6c4069ed42000d1e8780a1c98b00327274c0cee381fa81'
d=yaml.safe_load(ob); assert len(d['segments'])==546 and d['segments'][-1]['id']=='dt-c04-p25'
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
compare('shakespeare-first-folio-1623','Mr. William Shakespeares Comedies, Histories, & Tragedies','en','https://www.loc.gov/item/2021666879/','1623年ファースト・フォリオ。ベイカー所収英語と版が同一とはみなさず、同作品の初期刊本として参照。','近世の原作と刊本は日米とも保護期間満了。')
def pick(key):return next(x for x in d['segments'] if x['id']==key)
def rename(t,o,n):
 j=t['translation_ja']; a=j.index(o); assert j.count(o)==1
 b=a+len(o); k=len(n)-len(o); out=j[:a]+n+j[b:]
 t['translation_ja']=out
 for x in t.get('annotations',[]):
  if x['side']!='translation':continue
  s=x['span']
  if s['end']<=a:continue
  if s['start']>=b:s.update(start=s['start']+k,end=s['end']+k)
  else:
   assert s['start']<=a and b<=s['end']
   s.update(end=s['end']+k,exact=out[s['start']:s['end']+k])
for key in ('dt-c04-p10','dt-c04-p11'):rename(pick(key),'田舎の青年','田舎から来た青年')
for t in d['segments']:
 i=t['id']
 if i.startswith(('dt-c04-changeling-','dt-c04-oberle-','dt-c04-storm-')) and 'source_kind' not in t:
  t['source_kind']='stage_direction' if i in ('dt-c04-oberle-1-01','dt-c04-oberle-2-01','dt-c04-storm-02') else 'dialogue'
seg('dt-c04-p26',3607,3613,'しかし劇作家を志す人がしばしば苦しむのは、題材に関係する材料がありすぎることではなく、足りないことだ。「登場人物は決まっていますし、劇的な状況もある。けれど物語が見つかりません。それを仕上げるのに十分な劇的状況がないんです」という嘆きを何度となく聞く。ブルワー＝リットンが『リシュリュー』を準備したとき、まさにこの難題に悩まされた。マクレディにこう書いている。',['リシュリュー'])
t=seg('dt-c04-lytton-02a',3615,3626,'お手紙をありがとうございました。筋立てについてはおっしゃるとおりです。詰め込みすぎで、関心が分かれすぎている。ただ、リシュリューを際立たせるよい筋立てが見つかり、家庭の問題と結べたなら、舞台ではすばらしい人物になります。機知、軽やかさ、如才なさは、彼の深い明察、聖職者の誇り、執念深い報復心、そしてそれらを高めたフランスの栄光への崇高な情熱を、実によく引き立てる。演劇に新しい歴史的人物像を加えるでしょう。ただし彼が舞台を一身に担い、家庭の問題が歴史の問題とつながる筋立てでなければなりません。残念ながらまだそういう物語がないので、ひとまず置いておかねばなりません。すっかりあきらめるつもりはありませんが……。')
whole(t,'エドワード・ブルワー＝リットン','Edward Bulwer-Lytton','マクレディ宛書簡。第4章原注[25]。')
cite(t,'lytton-macready-letters-1911',36,37)
t=seg('dt-c04-lytton-02b',3628,3629,'……私が頭をしぼり続けているのは確かです。いずれ何か浮かぶに違いありません。［25］')
whole(t,'エドワード・ブルワー＝リットン','Edward Bulwer-Lytton','前段の書簡の続き。第4章原注[25]。')
cite(t,'lytton-macready-letters-1911',36,37)
seg('dt-c04-p27',3631,3652,'こういう難題は、書き手が劇作の第一原則の一つを忘れたか、知らないために起きる。人物に合ったよい状況が三つ四つあるなら、すでにある状況が感情の点でどんな可能性を持つか、その全容をつかむまでは、新たな状況を探すべきではない。手もとの状況を隅々まで吟味したうえで他にも必要だと判断するのと、経験の浅い作者が、思い描いた場面で最も強く盛り上がる瞬間を一刻も早く見せ、また一刻も早く、別の激しい盛り上がりに飛ぶのとは違う。その結果、劇的な瞬間がひどく足りなくなると、状況だけをお目当てに探しに歩く。感情を強く揺さぶる効果を意気揚々と持ち帰ると、先の場面の人物をそこへどうしても入れなくてはならない。たいていは新しい場面にその人物の本当の役目がないので、扱いにくくなる。新しい場面を練り直し、元の人物に合わせられることもある。しかしふつうは、場面を元の人物に押しつけて、いかにも取ってつけたものにするか、新しい場面に合うよう元の人物のほうを変えてしまう。ところが人物を変えたとたん、元の場面にぴったり合わなくなる。人物と物語のあいだを行ったり来たりして、このやり方をとる劇作家はしばしば絶望し、試みを放り出す。「どうにもならない。私の人物からは筋立てが生まれないんだ」。')
seg('dt-c04-p28',3654,3664,'困るのは、経験の浅い劇作家が、いちばんの頂点こそ状況の値打ちだと考えて扱うことだ。しかし観客にとっては、頂点に向かうあいだにも、頂点そのものと同じほど心を動かされる楽しみがあることが多い。「状況を持続させる」、つまり関係する人物がそこで持つ劇的な可能性を余さず取り出すには、そこでの感情が及ぶ範囲を見きわめるまで、人物を状況のなかでよく調べなくてはならない。そうすれば元の状況のなかに新しい状況が次々に見つかるだけでなく、同じ人が出るほかは一見何の関係もない状況を橋渡しし、一つにする場面が得られる。たとえば次の話を考えてほしい。')
q='劇作家は一つの状況を作るごとに、三つの問いを自分に発しなければならない。この状況で私ならどうするか。ほかの人ならどうするか。どうするのが正しいか。この吟味をする気にならない作者はみな演劇をあきらめたほうがよい。劇作家には決してなれないからだ。'
t=seg('dt-c04-p29',3666,3696,'心やさしい中年の女性が、ひどい金詰まりなのに誇りの高い男に、娘を自分の家で預かろうかと、心から親身になって申し出る。経験の浅い作者の扱いでは、女性はしたいことをすぐはっきり口にし、娘を人に渡したくないほどかわいがる父親も、すぐ激しく申し出を拒む。このやり方では、場面のいちばんよいところがなくなる。実際には世慣れた女性は、こういう男に話すとき、気を配って申し出まで話を運ぶ。そのあいだに劇的な瞬間もいくつもあり、女性と男の人柄にも、興味深いところがいくつも見えるはずだ。男を大切に思い、娘を心からかわいがっていれば、断られてもすぐには引き下がらない。男が初め断ったあと、なだめすかし、納得させ、押し切ろうとして手を替えるうちに、劇的な対立が強く現れ、またも人柄の興味深いところが明らかになる。何か一つ起きたとき、かかわる人間の性質で、その出来事の見え方が変わる。二人目がかかわると、いっそう変わる。同じ出来事の影響を受けた二人が互いに影響し合えば、もとの状況はさらに三通り目の姿を見せる。よさそうな状況を得たら、早く次へ進もうとせず、それが関係者一人ひとりにどんな感情の組み合わせや入れ替わりをもたらすか残らず分かるまで、よく調べることだ。状況が人物の一人ひとりに作用するだけでなく、一人ひとりがほかの全員に作用しうるからだ。そうすれば「状況を持続させる」ことが分かる。デュマ・フィスは言う。「'+q+'」［26］。すべての書き手がこのような決まった問いで材料を調べるとは限らないが、どうにかしてデュマの求めるだけの十分な知識を得なくてはならない。そうして初めて、考えたことのうち、芝居の目的をいちばんよく果たすものを選べる。')
att(t,'Younger: "','"[26]',q,'アレクサンドル・デュマ・フィス','Alexandre Dumas fils','『ジョルジュ公妃』序「公衆へ」。第4章原注[26]。')
seg('dt-c04-p30',3698,3735,'中心にたいへんよい状況を持つ一幕物が、作者が今述べた原則をつかんでいなかったために、ものにならなかったことがある。駆け落ちする若い男と娘が、小さな町の駅へ来る。あたりには誰もいないが、切符売場の戸が少し開いていて、係がちょっと外へ出たように見える。娘の父と母、もしかすると別の求婚者も追ってきているのではないかと、二人は心配している。好奇心もあれば、汽車が来るまで見つかりたくもないので、切符売場に入り、後ろ手に戸を閉める。そこで閉じ込められたと気づく。内側からでも合った鍵がなければ開けられないのだ。ちょうどそのとき父母が着き、逃げた二人の跡が少しも見当たらないのに驚く。切符売りの姿がないのを二人ともいぶかしむ。探しに行こうとしたところへ、駅を空けたのを詫びながら当人が現れる。二人の話には少し興味を持つが、そんな若い男女は見なかったし、じき汽車が来るので、切符売場に入ろうとする。そこで戸が閉じているのに気づき、朝、駅を開けてからどこかで落としたらしい鍵を探しに出たのだと打ち明ける。当然、劇的な可能性が大きい状況だが、芝居ではほとんど今述べたとおりに扱うだけだった。切符売場に閉じ込められ、両親と駅の係と汽車が来るのを待つ二人の気持ちから、ほかの誰かが現れる前にも、喜劇的な一場面が出てくるはずだ。閉じ込められたと知ったことが娘にどうこたえるか、男にはどうこたえるか、そこでそれぞれに生まれた感情が相手にどう響くか。切符売場のなかの状況がはらむ喜劇を余さず生かすには、その全部を見せなくてはならない。父母が着くことは、両人それぞれの気持ちや互いへの作用に加え、聞き慣れた声を耳にして親がどれほど怒っているかを知る、隠れている二人の気持ちを描く機会を与える。駅長が現れる前に、ある程度長さのあるよい場面ができる。駅長が出れば、本人が興味深いだけでなく、父、母、娘、若い男に及ぼす作用と、四人のあいだに新たに起こす感情のやりとりでも、観客の興味を引かなければならない。それに、駆け落ちの二人がこの駅へ向かった証拠をつかんだ、かつての求婚者の登場を加えよう。その登場で新たなもつれが形を取るとき、線路の遠くから汽車の音を聞かせる。こうして見込みのきわめて大きい状況がいくつもそろう。')
seg('dt-c04-p31',3737,3747,'これほど劇的な可能性いっぱいの芝居なのに、作者はもっとも劇的な瞬間だけを認め、そこから次の瞬間にどんどん飛んだ。結果は失敗だった。小さな状況が幾つも集まった劇的な状況は、仕切り棚を書簡や私文書で埋めた大きな机のようなものだ。机の前に座る伝記作家は、まず資料全部を詳しく調べる。それから、自分が書こうとしている伝記の目的にとって価値のあるものだけを選んで使う。劇作家にとって、状況のなかにいる人々は人間を知るための資料である。その人々の持つもののうち、自分の目的に役に立つものと立たないものをはっきり分けられるまで、よくよく調べなくてはならない。')
seg('dt-c04-p32',3749,3755,'シェイクスピアでさえ、最初期の作品では「状況を持続させる」大切さをつかんでいなかった。『ヘンリー六世・第1部』の一場面に、このことが見える。タルボットがなぜオーヴェルニュ伯爵夫人のもとへ出かけるかを第2幕第2場で観客に知らせることは心得ている。この場の最後から二行目の「耳打ちする」で、次の場でタルボットが伯爵夫人を驚かす伏線まで置く。しかし第3場そのものは、状況の大筋と少しの雄弁を示すためにしか扱っていない。',['ヘンリー六世・第1部','耳打ちする'])
seg('dt-c04-p33',3757,3758,'イングランドの陣営へ来た使者が、目の前にいる人々のうち、名高いタルボットはどなたかと、たったいま尋ねたところである。')
d['scope']['included'][0]['description_ja']='原書の標題・献辞・著者序文、第1～3章全文（原注50件）、第4章の途中『ヘンリー六世・第1部』の第2幕第2–3場の引用導入（電子翻刻3758行）まで初稿収録。'
d['scope']['known_gaps'][0]['description_ja']='第4章の続き（電子翻刻3760行、『ヘンリー六世・第1部』タルボットと伯爵夫人の例）から巻末まで未訳。第4章原注[1]～[26]は参照番号を保持、注定義とリンクは章末に収録する。『ジョルジュ公妃』『オベルレ家』『雷雨』のベイカー所収英訳の訳者・利用根拠は別途調査中。完稿後の全文対照、標題紙の意匠・反復区切り飾り・図案・巻末索引の照合は未実施。'

ranges={}
for s in d['segments']:
 if s['section_id']=='dt-c04':
  a=s['source_locations'][0]['line_start']; b=s['source_locations'][0]['line_end']
  for i in range(a,b+1):assert i not in ranges; ranges[i]=s['id']
assert not [(i,ls[i-1]) for i in range(2933,3759) if ls[i-1].strip() and i not in ranges]
class Dumper(yaml.SafeDumper):
 def ignore_aliases(self,data):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
def scalar(dr,s):return dr.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s and not any(l.endswith(' ') for l in s.splitlines()) else '"')
Dumper.add_representer(str,scalar)
rv=yaml.dump(d,Dumper=Dumper,allow_unicode=True,sort_keys=False,width=168).encode('utf-8')
assert yaml.safe_load(rv)==d and len(d['segments'])==556
sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')))
from translation_yaml import validate_document
err=validate_document(d,p.parent)
if err:raise ValueError(err)
assert p.read_bytes()==ob
tmp=p.with_suffix('.yaml.new');assert not tmp.exists();tmp.write_bytes(rv);tmp.replace(p)
print('Baker',len(d['segments']),'through line 3758; next 3760',sha256(rv).hexdigest())



