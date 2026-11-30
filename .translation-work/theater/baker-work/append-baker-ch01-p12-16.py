from pathlib import Path
from hashlib import sha256
import sys,yaml,re
work=Path(__file__).resolve().parent
p=work.parent/'drafts/baker/dramatic-technique-en-ja.yaml'
fixed=(work/'theater-drama-36580.source').read_bytes()
ob=p.read_bytes(); assert sha256(ob).hexdigest()=='59b4c85eea4ede3066e52f25d458227e27578d62df687e258d6319a5c137a8df'
d=yaml.safe_load(ob); assert len(d['segments'])==31 and d['segments'][-1]['id']=='dt-c01-p11'
sid='pg-36580-2011'
assert next(s for s in d['sources'] if s['id']==sid)['sha256']==sha256(fixed).hexdigest()
lines=fixed.decode('latin1').splitlines()
less='https://archive.org/details/selectedprosewo00lessgoog/page/330/mode/1up'
d['sources'].append(dict(id='lessing-zimmern-bohn-1890',role='comparison',title="Selected Prose Works of G. E. Lessing: Dramatic Notes",languages=['en'],url=less,edition="George Bell & Sons、ロンドン、1890年（Bohn’s Standard Library）。Helen Zimmern英訳、329～330頁。ベイカー原注[2]はBohn版を指定し、刷年は記さない。",
 work_rights=dict(status='public_domain',jurisdiction='日本・英国・米国',evidence_url='https://www.loc.gov/resource/gdcmassbookdig.italyofitalians00zimm/?st=text',note_ja='1890年刊で確認できる英訳。ヘレン・ツィンメルン（1934年没）の保護期間は日本・英国で満了。米国も刊行後の期間を経過。'),
 transcription_rights=dict(status='unknown'),description_ja='ベイカーの引用と対照。ジンメルン英訳ではリュカスの発言はラテン語引用だが、ベイカーは英語で示す。底本形を保持する。'))
def span(x,t):
 assert x.count(t)==1,(t,x)
 start=x.index(t)
 return dict(start=start,end=start+len(t),exact=t)
def seg(n,a,b,ja,paired=()):
 assert lines[a-2].strip()==lines[b].strip()==''
 raw=' '.join(t.strip() for t in lines[a-1:b]); source=raw.replace('_','')
 assert source.strip()
 markup=re.findall(r'_([^_]+)_',raw)
 assert [s for s,_ in paired]==markup,(n,markup)
 t=dict(id=f'dt-c01-p{n:02d}',section_id='dt-c01',kind='paragraph',origin='source',source_text=source,source_languages=['en'],
    source_locations=[dict(source_id=sid,precision='line',line_start=a,line_end=b)],
    translation_ja=ja,translation_status='draft')
 if paired:
  t['annotations']=[dict(kind='emphasis',side=side,span=loc) for e,j in paired for side,loc in [('source',span(source,e)),('translation',span(ja,j))]]
 d['segments'].append(t)
 return t
q='『エフェソスの寡婦』を例に取ろう。この毒のある寓話はよく知られている。女性の移り気をこれほど手ひどくあざけった風刺は、おそらくない。ペトロニウス以来、繰り返し語り直され、どんな下手な模倣でも喜ばれたので、舞台にも同じようにうってつけの題材だろうと思われた。……物語の寡婦には、夫婦の愛のなんと大胆なことかと、どこか楽しい皮肉な笑みを誘われる。しかし芝居では、それがうとましく、おぞましい。兵士の口説き方も、物語ほど巧妙でしつこく、効果的には感じられない。物語を読めば、悲しみは本物なのに誘惑と気質に負けてしまう、感じやすい一人の女を心に描く。その弱さは女性一般の弱さに見えるから、彼女をとりたてて憎みはしない。たいていの女性は同じことをしただろうと思う。亡くなった夫を使って生きている恋人を救おうという提案も、その機転と落ち着きに免じて許せそうな気がする。というより、その機転があまりに鮮やかなので、最後にとびきり毒のある一刺しで話を結ぼうとした悪意ある語り手が、あとから付け加えたのではないかと思えてくる。ところが芝居では、そんな疑いを抱く余地がない。物語で起きたと聞くことが、ここでは現に目の前で起こる。物語なら疑いを差し挟めたことも、舞台では目の前の証拠によって決着してしまう。そんなこともありうると考えるだけなら面白いが、現実となれば、残酷さがあらわになる。思いつきには想像力をくすぐられたのに、それが行われると気持ちが反発する。私たちは舞台に背を向け、ペトロニウスのリュカスと同じ立場にいるわけでもないのに、彼と同じことを言う。『皇帝が正義を重んじる人なら、父親の遺体を墓に戻し、あの女を磔にしただろう。』詩人が寡婦の心が傾く過程を巧みに描かなければ描かないほど、彼女はこの罰に値すると思えてくる。それでは私たちがとがめる相手が、弱さを抱えた女性一般ではなく、とりわけ移り気で見下げ果てた一人の女になるからだ。'
t=seg(12,462,502,'舞台に載せた芝居は、具体的だからこそ生々しい。新聞や雑誌や小説の中ならわりあい平然と読めることでも、劇場で見聞きするのをいやがるのはそのためだ。毎日、驚くほどむごい出来事を次々と新聞で読んでも、脈は速くならない。だが、馬の暴走や自動車の事故で人が死ぬのを一度でも見れば、むかむかしたり、気が動転したりして家に帰ることになる。アンドレーエフの『赤い笑い』も、恐ろしさに耐えながら最後まで読む。だが、本の恐ろしさを舞台でそっくり再現したら、観客の中には、物語の人物と同じように正気を失う者が出るかもしれない。同じことは、本で扱う場合と舞台で扱う場合とで、道徳上の問題を受け止める態度にもいえる。「'+q+'」［2］。',[('Red Laugh','赤い笑い'),('Matron of Ephesus','エフェソスの寡婦')])
eq=t['source_text'].split(' "Let us instance ',1)[1].split('"[2]',1)[0];eq='Let us instance '+eq
t['attributions']=[dict(voice='quoted_person',name_ja='ゴットホルト・エフライム・レッシング（ヘレン・ツィンメルン英訳）',name_original='Gotthold Ephraim Lessing (English translation by Helen Zimmern)',source_span=span(t['source_text'],eq),translation_span=span(t['translation_ja'],q),evidence_ja='原注[2]（電子翻刻699行）。Bohn版329～330頁を1890年刷と照合。ベイカー英語本文の訳で、発話のラテン語への差し替えはしない。')]
t['source_locations'].append(dict(source_id='lessing-zimmern-bohn-1890',precision='page',printed_page='329',printed_page_end='330',url=less))
seg(13,504,544,'レッシングが指摘するように、紙面なら社会の問題をいくつも遠慮なく扱っても読み続けられるが、舞台でそれを見れば嫌悪を覚える。新聞や大衆雑誌を脚色して舞台に載せたら、どれほど恐れられ、非難の声が上がるか、想像してみるとよい。舞台の力のかなりの部分は、この強烈な生々しさと、効果の確かな現実味にある。他方で、この生々しさそのものが難題を生む。小説家なら「こうして、ほとんど途切れることのない沈黙のうちに、長い時間が過ぎた」と書ける。しかし小説のその場面を舞台で見る私たちには、せいぜい数分しかたっていないことがよく分かる。この難しさから、時間が経ったと感じさせるために、エリザベス朝の合唱役、今日の幕間の休止、本筋から注意をそらすために挟む場面など、多くの仕掛けが生まれた。それでも昔からの工夫を総動員したところで、一幕物や一つの装置だけで進む幕で長い時間がたったと感じさせるのは、ほとんど不可能だ。スティーヴンソンの愉快な短編『マレトロワ卿の扉』を一幕に仕立てようと何度も試みられたが、ことごとく失敗した。舞台が小説より生々しいため、本来相当な時間を要するはずの変化なのに、舞台ではそれほどの時間がたっていないと露骨に分かるからだ。物語の語り手なら、その日の夜更けから翌朝早くまでに、ブランシュ・ド・マレトロワがある男への思いをすっかり失い、その晩初めて屋敷に入ってきたドニ・ド・ボーリューと喜んで結婚するようになったと信じさせるのは難しくない。舞台では、演じる時間のうちにこの急な心変わりが起きても十分に納得できるよう、動機とせりふを作らなくてはならない。ドニの魅力ある言葉や説得力のある行動にブランシュがどれほど打たれたかを説明する小説家なら動機づけはたやすい。しかし、目の前で見聞きしたドニの言動が私たちにとっても同じように魅力的で説得力のあるものでないかぎり、舞台ではほとんど無理だ。この物語の時間の難しさは、ブランシュの心変わりに筋を通すための、さまざまなおかしな工夫を生んだ。ある若い作者は、最初の恋人が舞台裏で女中にひどく言い寄り、嫉妬した下男がそれを知らせるというところまでやった。それがとどめとなってブランシュの心が変わるというのだ。実際の難点に取り組みはしたが、原作を卑俗にしてしまい、うまくいかなかった。結局、舞台の見せ方が生々しいために生じるこの時間の難しさは、一連の歴史的事件や、人物の成長や堕落を書こうとする劇作家の前に、大きな障害として残る。ここでも技法の違いが予想できる。今回それを生むのは劇場と舞台、とりわけ舞台の強烈な生々しさだ。',[("entr'acte",'幕間'),("The Sire de Maletroit's Door",'マレトロワ卿の扉')])
seg(14,546,570,'小説はいわば個人の仕事だが、芝居は作者、俳優、演出家、さらには観客までが関わる共同作業である。戯曲は作者が書くものの、演出家が舞台に載せ、俳優が演じ、観客がよしあしを示すまでは、本当の評価はできない。俳優の身ぶり、表情、声の調子や動きは、小説の描写や語り、場合によってはせりふの一部さえも大いに肩代わりできる。戯曲のせりふが小説のせりふとずいぶん違うのは当然だ。「わたしは本心と違う顔をするわ。アントニーなら、ありのままでいくもの」とクレオパトラが言うのは、小説にも通用するよいせりふである。ここでは、事実と人物の描写がものを言う。同じ場面で、クレオパトラに夢中のアントニーがローマから来た使者にさえぎられ、「うるさい。要点を言え」と叫ぶ。このせりふの真価を受け取るには、話し手の動き、声の調子、表情が必要だ。この場面の流れでは、しかし、演劇のせりふとして完璧である。物語や小説なら、明瞭さを求めるだけでも、もっと多くのことを書かなければならない。言葉に伴う調子や身ぶりを読者が正しく感じ取るとはかぎらないからだ。芝居のせりふは一種の速記で、劇作家が書き、俳優が内容を満たしていく。だからこそたいていの人には、小説より戯曲を読むほうが難しい。訓練のない想像力では、印刷された戯曲に込められた意味のすべてを、すぐには捉えられない。逆に、戯曲を読み慣れ、感情がこもった言葉を適切に記したせりふに即座に反応できる人には、小説は必要以上にくどいと感じられることがよくある。')
seg(15,572,587,'舞台のせりふが俳優なしでは完成しないように、ト書きにも補ってもらうところがある。劇作家はできるかぎり簡潔にト書きを記し、俳優にとっても演出家にとっても意味が詰まったものにする。ト書きが示唆する舞台の環境や雰囲気を、手持ちの手段や自分の考えが許すかぎり細かく実現していくのは、演出家に任される。舞台装置、照明、小道具はすべて演出家の手にかかっている。小説家なら、そのすべてを細部まで自分で用意する。理解力のある演出家でも、戯曲をよく読みながらト書きの字面だけに従えば、上演はせいぜい合格点にとどまる。理解を欠く独りよがりの演出家は、うまく書かれた戯曲の大事なところを取り違え、成功の可能性をつぶしてしまいかねない。深く共感できる繊細な想像力を持つ演出家なら、同じ資質を持つ俳優と同じく、劇作家自身さえ気づかない作品の魅力を引き出せる。ト書きを書くことは、小説の語りや描写とは当然違ってくる。')
seg(16,589,612,'先にも述べたとおり、小説家が相手にするのは一人の読者か、その読者を通じた少人数の集まりである。これまでに見たとおり、劇作家は直接働きかけるのではなく、俳優と演出家を介して働く。それだけではない。一人ひとりを動かそうとするのも、小説家のようにその人自身のためではなく、劇場を満たす大勢の人の一人だからである。大まかにいえば、小説家は個人を通して、劇作家は集団を通して働きかける。劇作家と観客の関係を細かく論じるのはここではない。ただ、劇場に集まった群衆の心理が、ある劇的な出来事に観客の一人ひとりがどう感じるかを足し合わせたものと、そっくり同じでないことは確かだ。個人の心理と群衆の心理とは一つではない。小説家の評判は、一人ひとりの読者の判定に負うところがきわめて大きい。劇作家は、かなりの人数を個別に動かすだけでは足りず、少なくとも観客の大多数を動かさねばならない。しかも、かなりの人数が各自ばらばらに抱く感情に訴えるのではなく、自然に共有する感情、あるいは劇作の技によって共有させられる感情に訴える必要がある。個人や小集団の心理しか知らない劇作家にも、人物をよく描いた戯曲は書けるかもしれない。しかし群衆の心理を深く学び、劇場の観客という集団から望む感情の反応を引き出すよう、選んだ題材を見せられるようになるまでは、成功する戯曲は書けない。')
d['scope']['included'][0]['description_ja']=d['scope']['included'][0]['description_ja'].replace('冒頭11段落','冒頭16段落')
d['scope']['known_gaps'][0]['description_ja']='第1章第17段落（電子翻刻614行、小説と戯曲の違いの整理とエドワード・ノブロックの書簡）から巻末まで未訳。原注[1]・[2]は引用と典拠を記録済み。章末の定義とリンクは同章完稿時に収録する。完稿後の全文見直しは未実施。'
d['provenance']['chapter_1_progress']=dict(first_waiting_id='dt-c01-p17',next_source_line=614,chapter_note_lines_resolved=[696,697,699],coverage_end_source_line=612,chapter1_lessing_comparison=less)
class Dumper(yaml.SafeDumper):
 def ignore_aliases(self,d):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
def scalar(dr,s):return dr.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s and not any(l.endswith(' ') for l in s.splitlines()) else '"')
Dumper.add_representer(str,scalar)
rv=yaml.dump(d,Dumper=Dumper,allow_unicode=True,sort_keys=False,width=168).encode('utf-8')
assert yaml.safe_load(rv)==d and len(d['segments'])==36
sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')))
from translation_yaml import validate_document
err=validate_document(d,p.parent)
if err:raise ValueError(err)
assert p.read_bytes()==ob
tmp=p.with_suffix('.yaml.new');assert not tmp.exists();tmp.write_bytes(rv);tmp.replace(p)
print('Baker',len(d['segments']),'dt-c01-p16 ends 612; next 614',sha256(rv).hexdigest())
