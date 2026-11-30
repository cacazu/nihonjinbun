from pathlib import Path
from hashlib import sha256
from datetime import date,timedelta
import sys,re,yaml
work=Path(__file__).resolve().parent
p=work.parent/'drafts/baker/dramatic-technique-en-ja.yaml'
fixed=(work/'theater-drama-36580.source').read_bytes()
ls=fixed.decode('latin1').splitlines()
ob=p.read_bytes(); assert sha256(ob).hexdigest()=='5a0dab8dc48c604e142c4b7f674f98b22fecfd4ca2ba2f04cd73ceed49afffd4'
d=yaml.safe_load(ob); assert len(d['segments'])==641 and d['segments'][-1]['id']=='dt-c04-p37'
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
compare('pinero-magistrate-heinemann','The Magistrate','en','https://archive.org/details/magistratefarcei00pinerich','アーサー・ウィング・ピネロ、William Heinemannのロンドン版。対照用デジタル化はProject Gutenberg #41750。ベイカーの原注[28]はボストンWalter H. Baker版とロンドン版を併記。','作者1855–1934、上演1885年、両地に早期刊本。本文の保護期間は日米とも満了。','https://www.gutenberg.org/ebooks/41750')
seg('dt-c04-p38',4104,4123,'サー・アーサー・ピネロの『治安判事』［28］第2幕の中心となる状況は、おおむねこうである。シス・ファリンドンは、その母が自分の年齢を明かしたくないため、継父のポスケット氏には十四歳と言ってあるが、じつは十九歳で、しかもませている。彼はポスケット氏を、自分がよく行くロンドンのミーク街、ホテル・デ・プランスの夜食の個室へ連れてきて、二人で夜食をとる。ポスケット氏は治安判事なので、その晩は「取引所のスキナー」と名乗るように仕向けられている。二人が来てすぐ、二十年前にこの店へ通いつけ、今ロンドンに戻った人が、昔を懐かしんで、二人が選んだ部屋で食事をしたいと言ってくる。そこでポスケット氏とシスは隣の部屋へ移る。戻ってきた客のラキン大佐と、その友人ヴェイル大尉が入る。ちょうど夜食を注文するところへ、女友達を連れたポスケット夫人が階下にいて、旧知のラキン大佐と話したいと言っている、という知らせが来る。夫人が二人きりの面会を求めるので、ヴェイル大尉はバルコニーに出される。ポスケット夫人に伴ってくるのは妹のシャーロットだ。ヴェイルの話で、シャーロットはもう自分を好きではないと思い、すっかり気落ちしていることはすでに分かっている。ポスケット夫人は、未亡人になる前から自分を知っているラキン大佐に、本当の年齢を明かさないでほしいと頼みに来たのだ。',['治安判事'])
seg('dt-c04-p39',4125,4143,'さて、この大枠から作者がどんな変化や組み合わせを引き出すかを見てほしい。シスが部屋に入るやいなや、イザドールがこれまでの飲食の勘定を出す。シスは継父から金を借り、長く延ばした支払いを済ませる好機と見る。三人がそれぞれ抜け目のなさ、悪知恵、だまされやすさに動かされ、私たちを笑わせる。これが状況I。支払いを済ませるか済ませないうちに、シスはイザドールに「銀貨を寝かせる」手品をスキナー氏に見せてくれと頼む。手品をおもしろがるか興味を持つ三人が、私たちを笑わせる。状況II。アレグザンダー・ラキンの知らせが来て、シスとスキナーことポスケット氏が隣室に移されると、いずれもつれが起きそうだと感じておかしい。状況III。ラキンとヴェイルが入る。前者はこの店の思い出にしみじみし、後者はシャーロット・ヴェリンダーが心変わりしたと思い、笑えるほど落ち込んでいる。こうして状況IVになる。ポスケット夫人が女友達と階下に来ていて、二人きりで話したいという知らせが、状況Vを生む。戸一枚向こうにポスケット氏とシスがいて、何が起きるか考えるとおかしいからだ。ヴェイルをバルコニーへ出すと状況VIになる。夜食がお預けになったのを残念がる姿がおかしい。')
seg('dt-c04-p40',4145,4148,'ここまでの状況はいずれも、これから展開させるべき中心状況の一部といえる。店主のブロンがご婦人方を案内したところで、外に雨がぱらぱら降る音が聞こえる。')
rows=[
[4150,4150,'ラキン　いやはや、ブロン！　あれは何だ？','dialogue'],
[4152,4152,'ブロン　外の雨です。土砂降りですよ。','dialogue'],
[4154,4156,'ラキン（ぞっとして）　なんだって、そうか？（窓のほうを見て、独り言）気の毒に！（ブロンに）あのバルコニーから出る手はないだろうね？','dialogue'],
[4158,4158,'ブロン　ええ、入ってきたほうへ出るしかありません。','dialogue'],
[4160,4160,'ラキン　どういうことだ？','dialogue'],
[4162,4162,'ブロン　あそこはぜんぜん安全ではありません。使わないでください。','dialogue'],
[4164,4165,'（ラキンは仰天して立ち尽くす。ブロン退場。激しい雨の音。）──状況VII。','stage_direction']]
def pin(group,rows):
 for k,(a,b,j,sk) in enumerate(rows,1):
  s=seg(f'dt-c04-pinero-{group}-{k:02}',a,b,j,form=sk)
  w='ピネロ『治安判事』第2幕、ベイカー所収抜粋。番号は引用外のベイカーの記述。'
  if '--Situation ' in s['source_text']:whole(s,'アーサー・ウィング・ピネロ','Arthur Wing Pinero',w,'--Situation','──状況')
  else:whole(s,'アーサー・ウィング・ピネロ','Arthur Wing Pinero',w)
  cite(s,'pinero-magistrate-heinemann')
pin('a',rows)
seg('dt-c04-p41',4167,4183,'ポスケット夫人が、自分の嘘のせいでどんなもつれに巻き込まれたかをラキンに明かすあいだ、隣室から声が聞こえる。舞台上の人物にははっきり分からないが、私たちにはシスとスキナーことポスケット氏の声と分かる。状況VIII。ラキンがなんとか女性たちを帰らせ、ヴェイルを外に出そうと必死になっているところで、空腹に耐えかねたシャーロットが勝手に夜食を食べることにする。状況IX。二人の女性が食べるあいだ、ラキンは絶望し、あれこれ気をもむあまり、ときには客を忘れている。それが状況Xを生む。ヴェイルがバルコニーのカーテンの向こうから手を伸ばし、シャーロットのほしい皿を配膳台から取り、うわの空のラキンへ渡す。シャーロットが急に振り向き、伸びた腕を見ると、状況XIである。すっかり腹を立てたヴェイルが戻り、ラキンと口論する。状況XII。シャーロットとヴェイルの再会が十三番目の状況を作る。つまり初めの六つの状況で全員が舞台にそろう中心状況が生まれたとすれば、サー・アーサーは六番目から七つの新しい状況を引き出した。今度は新しい人物で別のもつれを加え、さらに六つの状況を展開させる。')
seg('dt-c04-p42',4185,4199,'ラキン、ポスケット夫人、シャーロット、ヴェイルが、仲直りして帰ろうとしたとき、ブロンが駆け込んで、決められた閉店時刻が過ぎたので階下に警官がいる、と知らせる。店にいた者は全員、名前と住所を控えられることになる。状況XIV。ラキン、ヴェイル、ポスケット夫人、シャーロットは明かりを消し、部屋のあちこちに隠れる。状況XV。暗闇の中へ、ブロンがシスとスキナーことポスケット氏を連れて入る。もう一つの部屋が調べられても大丈夫にするためだ。ついに皆の隠れる部屋を警官が調べる。皆が息を殺そうとするが、むだで、警官が誰かの息づかいに気づく。状況XVI。その騒ぎでシスは継父を引っぱって逃げ出す。状況XVII。捕らえられた残り四人は、愚かにも偽名を名乗る。警官にすっかり腹を立てたラキンが、その一人を突きのけて無理に出ようとすると、ラキンも一行もすぐに暴行で逮捕される。状況XVIII。')
rows=[
[4201,4201,'ラキン　よくも我々を一晩中閉じ込めるつもりだな？','dialogue'],
[4203,4204,'メシター　もう一時です、大佐。朝いちばんに出廷していただきます。','dialogue'],
[4206,4206,'ラキン　出廷？　どこの裁判所へ？','dialogue'],
[4208,4208,'メシター　マルベリー街です。','dialogue'],
[4210,4210,'アガサ・ポスケット　あっ！　そこの判事は？','dialogue'],
[4212,4212,'メシター　ポスケット氏です、奥さん。','dialogue'],
[4214,4215,'（アガサ・ポスケットは椅子に沈み、シャーロットは足もとに崩れる。ラキンは打ちのめされてヴェイルの肩に倒れかかる。）──状況XIX。','stage_direction']]
pin('b',rows)
seg('dt-c04-p43',4217,4221,'十九ある状況のうち、五つが六番目に通じる。その六番目から、四人を使って七つが展開する。そこへ、警察がレストランを捜索し、全員が一部屋に集まるという新たなもつれが加わることで、さらに六つの状況が生まれる。サー・アーサーはまことに「状況を持続させる」ことをわきまえている。')
d['scope']['included'][0]['description_ja']='原書の標題・献辞・著者序文、第1～3章全文（原注50件）、第4章途中ピネロ『治安判事』第2幕の19状況の分析（電子翻刻4221行）まで初稿収録。'
d['scope']['known_gaps'][0]['description_ja']='第4章の続き（電子翻刻4223行、H・A・ジョーンズ『デイン夫人の弁明』の例）から巻末まで未訳。第4章原注[1]～[28]の定義とリンクは同章末で収録する。『ジョルジュ公妃』『オベルレ家』『雷雨』のベイカー所収英訳の訳者・利用根拠は調査中。完稿後の全文対照、標題紙の意匠・反復区切り飾り・図案・巻末索引の照合は未実施。'

ranges={}
for s in d['segments']:
 if s['section_id']=='dt-c04':
  a=s['source_locations'][0]['line_start']; b=s['source_locations'][0]['line_end']
  for i in range(a,b+1):assert i not in ranges; ranges[i]=s['id']
assert not [(i,ls[i-1]) for i in range(2933,4222) if ls[i-1].strip() and i not in ranges]
class Dumper(yaml.SafeDumper):
 def ignore_aliases(self,data):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
def scalar(dr,s):return dr.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s and not any(l.endswith(' ') for l in s.splitlines()) else '"')
Dumper.add_representer(str,scalar)
rv=yaml.dump(d,Dumper=Dumper,allow_unicode=True,sort_keys=False,width=168).encode('utf-8')
assert yaml.safe_load(rv)==d and len(d['segments'])==661
sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')))
from translation_yaml import validate_document
err=validate_document(d,p.parent)
if err:raise ValueError(err)
assert p.read_bytes()==ob
tmp=p.with_suffix('.yaml.new');assert not tmp.exists();tmp.write_bytes(rv);tmp.replace(p)
print('Baker',len(d['segments']),'through line 4221; next 4223',sha256(rv).hexdigest())






