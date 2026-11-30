from pathlib import Path
from hashlib import sha256
import sys,re,yaml
work=Path(__file__).resolve().parent
p=work.parent/'drafts/baker/dramatic-technique-en-ja.yaml'
fixed=(work/'theater-drama-36580.source').read_bytes(); ls=fixed.decode('latin1').splitlines()
ob=p.read_bytes(); assert sha256(ob).hexdigest()=='967394dcffdc4bd79a84e419b010a6a55002a7da66182c2f68f5e00b720471c3'
d=yaml.safe_load(ob); assert len(d['segments'])==66
sid='pg-36580-2011'; sc='dt-c02'
assert next(s for s in d['sources'] if s['id']==sid)['sha256']==sha256(fixed).hexdigest()
moul='https://archive.org/details/e2ancientclass00moul'; matt='https://archive.org/details/cu31924025945464'
for i,t,u,ed,jur,law in [
 ('moulton-classical-drama-1890','The Ancient Classical Drama',moul,'Richard Green Moulton、Clarendon Press、オックスフォード、1890年。3～4頁。','日本・英国・米国','刊行1890年、著者は1924年没。英米および日本の保護期間を経過。'),
 ('matthews-development-1903','The Development of the Drama',matt,'Brander Matthews、Charles Scribner’s Sons、ニューヨーク、1903年。10～11頁。','日本・米国','米国初刊1903年、著者は1929年没。米国の期間上限と日本の戦時加算を考慮しても満了。')]:
 d['sources'].append(dict(id=i,role='comparison',title=t,languages=['en'],url=u,edition=ed,work_rights=dict(status='public_domain',jurisdiction=jur,evidence_url=u,note_ja=law),transcription_rights=dict(status='unknown'),description_ja='ベイカーの原注に記される引用の典拠。引用の底本はベイカー本文。'))
def span(t,s,n=0):
 p=-1
 for _ in range(n+1):p=t.index(s,p+1)
 return dict(start=p,end=p+len(s),exact=s)
def seg(i,a,b,j,marks=(),src_ja=()):
 prior,last=ls[a-2],ls[b];assert not prior.strip() and not last.strip()
 raw=' '.join(x.strip() for x in ls[a-1:b]); src=raw.replace('_','')
 em=list(re.finditer(r'_([^_]+)_',raw));assert len(em)==len(marks),(i,[m[1] for m in em],marks)
 t=dict(id=f'dt-c02-p{i:02d}',section_id=sc,kind='paragraph',origin='source',source_text=src,source_languages=['en'],
 source_locations=[dict(source_id=sid,precision='line',line_start=a,line_end=b)],translation_ja=j,translation_status='draft')
 for m,(jmark,n) in zip(em,marks):
  k=len(raw[:m.start()].replace('_','')); e=m[1]
  t.setdefault('annotations',[]).extend([dict(side='source',kind='emphasis',span=dict(start=k,end=k+len(e),exact=e)),dict(side='translation',kind='emphasis',span=span(j,jmark,n))])
 d['segments'].append(t);return t
def attach(t,en,ja,original,jname,evidence,ls):
 t['attributions']=[dict(voice='quoted_person',name_ja=jname,name_original=original,source_span=span(t['source_text'],en),translation_span=span(t['translation_ja'],ja),evidence_ja=evidence)]
 t['source_locations'].append(ls)
q='言葉と音楽、そしてほかに適切な呼び名がなく、踊りと呼ぶしかない模倣の身ぶりを組み合わせたものである。ただし、現代の踊りを思い浮かべないよう注意することがきわめて大切だ。男女が一緒に踊ることは古代ギリシャではほとんど知られていなかった。宴席の客が踊ったと言えば、酔っていたと取られただろう。ギリシャ人の真の踊りは今日失われた芸術で、いまのバレエはその変質した姿、弁論家の身ぶりはかすかに残った名残だ。その芸術は、体の動きで考えを伝えた。話すときは舌が言葉を形づくるように、踊るときは体が揺れ、身ぶりをして意味を形づくった。……考えを単純な物語の形で伝える叙事詩では、歌舞の三要素のうち言葉（ギリシャ語でエポス）がほかの二つに勝る。抒情詩は物思いや技巧を凝らした描写からなり、頌歌、ソネット、賛歌といった形をとる。精巧な韻律や音楽的な工夫になじむ詩であり、ここで前面に出るのは歌舞の音楽である。第三の詩の部門では、言葉にも音楽にも模倣の身ぶりが勝った。演劇とは、行動で表された考えである。'
t=seg(3,801,823,'イングランドの演劇に当てはまることは、もちろん同じように典礼の挿入唱と聖史劇から始まったヨーロッパ大陸の演劇にも当てはまる。さらに時代をさかのぼり、物語を歌い踊る歌舞に生まれたギリシャ劇の起源に目を向けても、同じことが分かる。その歌舞は「'+q+'」［2］。',[('エポス',0)])
en=t['source_text'].split(' "in the combination',1)[1].split('"[2]',1)[0]
attach(t,'in the combination'+en,q,'Richard Green Moulton','リチャード・グリーン・モールトン','第2章原注[2]、『古典古代の演劇』3～4頁、1890年版と照合。',dict(source_id='moulton-classical-drama-1890',precision='page',printed_page='3',printed_page_end='4',url=moul))
seg(4,825,825,'いわゆる「未開」の民の演劇も、ものまねの動きを用いる。')
q='弓を持ったアレウトの一人が猟師を、もう一人が鳥を表した。猟師はこんな立派な鳥を見つけてどれほどうれしいかを身ぶりで示す。それでも鳥を殺そうとはしない。鳥役は猟師から逃れようとする鳥の動きをまねる。猟師はずいぶんためらった末、ついに弓で鳥を射た。鳥はよろめき、倒れて死んだ。猟師は喜んで踊ったが、やがて心が曇り、これほど立派な鳥を殺したことを悔やみ、嘆く。すると突然、死んだ鳥が起き上がり、美しい女に姿を変えて、猟師の腕の中に倒れ込んだ。'
t=seg(5,827,835,'「'+q+'」［3］。')
attach(t,t['source_text'].split('"',2)[1],q,'Brander Matthews','ブランダー・マシューズ（引き伝える上演例）','第2章原注[3]。マシューズ『演劇の発展』1903年ニューヨーク刊、10～11頁。ベイカーは引用として紹介する。',dict(source_id='matthews-development-1903',precision='page',printed_page='10',printed_page_end='11',url=matt))
seg(6,837,895,'ギリシャ劇の始まりを見ても、何世紀か後のイングランドを見ても、今日いわゆる「未開」と呼ばれる民を見ても、観客の注意を引いて保つのに何より欠かせないのは、演じる人たちが何かをまねて動くこと、つまり身体の行動だった。演劇が発達してからも、身体の行動が中心でなくなったわけではない。聖史劇の中でももっとも手のこんだタウンリー連作の『第二羊飼い劇』と、ブローム写本の『アブラハムとイサク』［4］がそれを示している。前者では羊飼いたちやマックの描き方ももちろん面白い。しかし羊が盗まれ、マックの家に隠され、そこで見つかるまでのさまざまな動きがなかったら、関心は続くだろうか。『アブラハムとイサク』では、人物描写がもっと大きな役割を果たすのは確かだ。だがそこには、山への道のり、いけにえの支度、少年の目隠し、何度も振り上げられる剣、別れの抱擁、劇的な天使の出現、そして子どもが解放され、喜びのうちに羊がささげられる一連の出来事がある。話の軸となるこれらの行動がなければ、この芝居の優れた人物描写も意味を失う。シェイクスピアの時代、デッカーやヘイウッドその他の劇作家の芝居を観た観客は、行動がおもしろいかぎり、人物描写が不十分でも、せりふが弱くても、繰り返し喜んで受け入れた。たとえば『四人の徒弟』やトマス・ヘイウッドのさまざまな『時代』劇［5］のこうした面白がられ方を、フランシス・ボーモントは『燃えるすりこぎの騎士』で茶化している。ラシーヌやコルネイユ、イングランドの王政復古期の喜劇では、人物描写やせりふのほうが中心だという反論もあるだろう。だがコルネイユもラシーヌも、王政復古期の喜劇作家も、広く一般に向けてではなく、主として宮廷の人々に向けて書いたことを忘れてはいけない。彼らの観客は当時の教養ある人々で、独自の文学や演劇の基準を誇りにしていた。こうした劇作家の周りには、行動を頼りにした大衆娯楽の書き手がいた。イングランドでは、エサリッジやコングリーヴと同じく、芝居に行動が乏しいとはいえないウィチャリーやヴァンブラも、王政復古期の喜劇作家である。行動を絶対的な中心とした英雄劇も、風俗喜劇と人気を二分し、宮廷でさえそれは同じだった。実際、演劇史を見れば、たとえ短いあいだ、一部の人たちだけとしても、行動の芝居より人物描写やせりふの芝居を好むことは、まれでしかない。いつの時代も大多数の観客は、教養のある人もそうでない人も、まず行動を好み、次に物語の行動をもっとよく理解する手がかりとして人物描写とせりふを好んだ。行動だけで成り立つ芝居は一世紀以上も人気を集め、メロドラマという独特の形式として認められるまでになった。この型の芝居では、人物描写とせりふはふつう行動にすっかり従属し、もっとも多くの観客を集めた。いまでは活動写真がそうした単純なメロドラマを劇場から追い出した。だが、いまの「映画」も、何もかも行動に従属させていることを、誰が否定できるだろう。『カビリア』や『國民の創生』のようなもっとも意欲的な映画でさえ、動きで明瞭に示せないものを説明する「字幕」をしきりに出すと観客が落ち着かなくなるので、たちまち人狩りを、切り立った崖から海に飛び込む場面を、あるいはクー・クラックス・クランの白装束の一団が馬で猛然と駆けてくる場面を映す。何世紀もの実践を経て、先入観なく戯曲を書く人の多くは、演劇の中心は行動であると本能的に感じるようになった。初めて戯曲を書く子どもを見てみよう。百人のうち九十九人の芝居には、ほとんど行動しか出てこない。人物描写は、あってもわずかで、せりふもせいぜい平凡だ。その子はほとんど行動だけに頼る。演劇と聞いて本能的に行動を思い浮かべるからである。',[('第二羊飼い劇',0),('アブラハムとイサク',0),('アブラハムとイサク',1),('四人の徒弟',0),('時代',0),('燃えるすりこぎの騎士',0),('カビリア',0),('國民の創生',0)])
seg(7,897,929,'考えてみれば、演劇がこうして行動に頼るのは驚くことではない。優れた芝居の公式は「感情から感情へ」である。幾何学の原理を言い換えれば、「芝居とは感情から感情へ至る最短距離である」。届け先は観客の感情だ。届けるのは、舞台上の人物の感情か、描こうとする人々を見つめた劇作家の感情である。行動が劇作家にとって重要なのはまさにこの点で、観客の感情を呼び起こすもっとも早い手段なのである。大衆に人気があるのは行動する人か、それとも考える人か。一般に「行動は言葉よりも雄弁だ」と世間は考える。もっともなことだ。劇作家は、人が自分で何を考えているつもりかより、危機に直面して無意識に、おのずと何をするかのほうが、その人の性格をよく示すと知っている。愛国心を抽象的に論じていると、自分は確かな考えを持つと思えるかもしれないが、本当の信念を示すのは国の転機でどう行動するかだということも、劇作家は知っている。ドイツの社会主義者の発言を聞いて、戦争になれば政府を支持しないと考えた人は多かった。だが彼らの本当の信念は、言葉よりはるかにはっきりと行動に現れた。少し前までアルスターはイングランドにどこまでも敵対しているようだったが、忠誠が試されたときには裏切らなかった。だから、感情をもっともよく明らかにするのは行動だというのが人々の判断であり、劇作家がまず行動を頼りに芝居を書くのも、不思議ではない。行動を好むのは大衆や教養の浅い人たちだけだと異を唱えたい人は、こう自問するとよい。「ほかの人たちの何にまず興味がわくだろう。何をするか、それともなぜそうするか」。たとえ人間全体から見ればごくわずかな、「なぜそんなことをしたのか」にもっとも関心がある人々に属していても、何をしたかがはっきり分からなければ、いっそう関心のある問いに移れないと認めざるをえまい。たいていの観客にとって、芝居でもっとも重要なのは行動である。人物描写やせりふのほうをよほど好む人々にとっても、こだわるその人物描写やせりふに道を開くには、行動が必要なのだ。')
seg(8,931,948,'劇作家が呼び起こせる注意とは、どんなものだろうか。歴史や科学の講演を聴くときの注意と、まったく同じこともあるだろう。聴衆は話に耳を傾け、これから示されることを理解しようと身構える。注意深いが感情を伴わない集中である。だが感情の働きかけがなければ、注意を長く保てる人は比較的少ない。一時間を超えて続く講演がいくつあるだろう。「人気講師」に人気があるのは、気を張りつめたまま集中する負担を避けたり軽くしたりするために、逸話や劇的な実例をいくつも話に織り込むからではないだろうか。感情を揺さぶる話に耳を傾けるとき多くの人が味わうのと同じ深い楽しみを、考えを聞くだけで感じられる聴衆も、確かにいる。とはいえ、一般の聴衆と比べればごく少数だ。これを知っている劇作家は、手にしているもっとも具体的な手段、つまり人の心から人の心へもっともすばやく伝わる行動によって、聞き手の感情を動かす。行動そのもので働きかけるか、行動で人物の性格を浮かび上がらせる。面白さを生む力で、ただ事情を説明するだけの部分が行動に及ばないことは、次の二つの抜粋を見ればよく分かる。')
d['scope']['included'][0]['description_ja']=d['scope']['included'][0]['description_ja'].replace('直後の解説まで','行動・人物描写・せりふの歴史的検討と二つの抜粋の導入まで')
d['scope']['known_gaps'][0]['description_ja']='第2章の続き（電子翻刻950行、『シンベリン』第一幕第一場の引用）から巻末まで未訳。同章原注[1]～[5]の参照番号は保持し、原注本文とリンクは章末で収録する。完稿後の全文見直しは未実施。'
d['provenance']['chapter_2_progress'].update(first_waiting_id='dt-c02-cymbeline-01',next_source_line=950,coverage_end_source_line=948,chapter_sources_2_and_3=[moul,matt])
class Dumper(yaml.SafeDumper):
 def ignore_aliases(self,d):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
def scalar(dr,s):return dr.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s and not any(l.endswith(' ') for l in s.splitlines()) else '"')
Dumper.add_representer(str,scalar)
rv=yaml.dump(d,Dumper=Dumper,allow_unicode=True,sort_keys=False,width=168).encode('utf-8')
assert yaml.safe_load(rv)==d and len(d['segments'])==72
sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')))
from translation_yaml import validate_document
err=validate_document(d,p.parent)
if err:raise ValueError(err)
assert p.read_bytes()==ob
tmp=p.with_suffix('.yaml.new');assert not tmp.exists();tmp.write_bytes(rv);tmp.replace(p)
print('Baker',len(d['segments']),'PG line 948, next 950 Cymbeline',sha256(rv).hexdigest())
