from pathlib import Path
from hashlib import sha256
import sys,re,yaml
work=Path(__file__).resolve().parent
p=work.parent/'drafts/baker/dramatic-technique-en-ja.yaml'
fixed=(work/'theater-drama-36580.source').read_bytes(); ls=fixed.decode('latin1').splitlines()
ob=p.read_bytes(); assert sha256(ob).hexdigest()=='9d99305eb12c46f712966f4313d380b36693243053f5f784574cac6cebef036f'
d=yaml.safe_load(ob); assert len(d['segments'])==139 and d['segments'][-1]['id']=='dt-c02-p13'
sid='pg-36580-2011'; sc='dt-c02'
assert next(s for s in d['sources'] if s['id']==sid)['sha256']==sha256(fixed).hexdigest()
witness='https://upload.wikimedia.org/wikipedia/commons/e/ea/Home%3B_a_comedy_in_three_acts_%28IA_homecomedyinthre00robe%29.pdf'
d['sources'].append(dict(id='robertson-home-de-witt',role='comparison',title='Home: A Comedy in Three Acts',languages=['en'],url=witness,edition='Thomas William Robertson、米国ニューヨーク、R. M. De Witt版。1869年にニューヨーク、ウォラック座で上演。',
 work_rights=dict(status='public_domain',jurisdiction='日本・英国・米国',evidence_url='https://www.ibdb.com/broadway-production/home-394337',note_ja='作者ロバートソン1871年没。ベイカーの引用するデ・ウィット版と米国の上演は1919年以前。日本・英国・米国で上演台本本文の保護期間を経過。'),
 transcription_rights=dict(status='unknown'),description_ja='第2章原注[9]の出版者であるR. M. De Wittの戯曲刊本。ベイカーが引く本文を底本とする。'))
def sp(t,s,n=0):
 a=-1
 for _ in range(n+1): a=t.index(s,a+1)
 return dict(start=a,end=a+len(s),exact=s)
def seg(i,a,b,k,j,form=None,marked=()):
 raw=('\n' if k=='verse' else ' ').join(x.strip() for x in ls[a-1:b])
 src=raw.replace('_',''); assert src.strip()
 t=dict(id=i,section_id=sc,kind=k,origin='source',source_text=src,source_languages=['en'],
 source_locations=[dict(source_id=sid,precision='line',line_start=a,line_end=b)],translation_ja=j,translation_status='draft')
 if form:
  t['source_kind']=form
  if i.startswith('dt-c02-home-'):t['source_locations'].append(dict(source_id='robertson-home-de-witt',precision='work',url=witness))
 for m in re.finditer(r'_([^_]+)_',raw):
  start=len(raw[:m.start()].replace('_','')); end=start+len(m[1])
  t.setdefault('annotations',[]).append(dict(side='source',kind='emphasis',span=dict(start=start,end=end,exact=m[1])))
 for e in marked:
  t.setdefault('annotations',[]).append(dict(side='translation',kind='emphasis',span=sp(j,e)))
 d['segments'].append(t)
 return i
seg('dt-c02-p14',1230,1234,'paragraph','次に引くのは、ロバートソンの『家庭』から取った二つのくだりだ。そこでは身体の動きが、なるほどばかばかしくはあっても、人柄を浮かび上がらせる仕事をする。最初のくだりは、観客を楽しませながら、気の弱いバーティーを描く。二つ目では、中心の二人の気立てが穏やかでありながら、ひどくうろたえているのが分かる。',marked=('家庭',))
ex1=[]; ex2=[]
def add(xs, a,b,j,name=None,k='paragraph',form='dialogue',stuff=()):
 xs.append(seg(f'dt-c02-home-{"i" if xs is ex1 else "ii"}-{len(xs)+1:02d}',a,b,k,j,form,tuple(([name] if name else []) + list(stuff))))
add(ex1,1236,1238,'ドリソン氏　大佐、ピンチベック夫人に腕をお貸し願えませんか。ドラ、さあ。（ドラの腕を取る。）ルーシー、マントラフ大尉が……。（大尉が居眠りしているのに気づく。）ああ、ルーシー、ひとりでついてきなさい。','ドリソン氏',stuff=('（ドラの腕を取る。）','（大尉が居眠りしているのに気づく。）'))
s='（大佐はピンチベック夫人を、ドリソンはドラを連れて退場。そのときバーティーが右手の窓から入り、ルーシーに駆け寄り、足もとにひざまずき、手に口づけしかける。マントラフがあくびをして、バーティーはぎくりとする。バーティーが逃げ出すところで幕が素早く下りる。）'
add(ex1,1240,1243,s,s,form='stage_direction')
s='第1幕終わり'
add(ex1,1245,1245,s,s,form='stage_heading')
add(ex2,1247,1249,'大佐　この娘と五分だけ二人きりになれるなら、いつだって何でも差し出す。ところが、いざ二人きりになると一言も出てこない。（声に出して。）その楽譜ですか、ソーンホーさん？','大佐',stuff=('（声に出して。）',))
add(ex2,1251,1251,'ドラ　（ピアノのところで。）ええ。','ドラ',stuff=('（ピアノのところで。）',))
add(ex2,1253,1254,'大佐　（傍白。）楽譜以外に何がある。なんてばかなことを。（声に出して。）新しい楽譜ですか。','大佐',stuff=('（傍白。）','（声に出して。）'))
add(ex2,1256,1256,'ドラ　ええ。','ドラ')
s='（ドラはピアノの前で腰掛けに座る。この場面は互いにすっかりかしこまって演じる。大佐はピアノのところにいるドラへ身をかがめる。）'
add(ex2,1258,1261,'大佐　産みたての……いや、田舎から出たての……ロンドンから届きたての、あるいは……そう……私は……。'+s+'いま、何か弾くのですか。','大佐',stuff=(s,))
add(ex2,1263,1263,'ドラ　いいえ。先に練習しなくては。初見では弾けないんです。','ドラ')
add(ex2,1265,1265,'大佐　本当ですか。じゃあ、「ひと目の」……音楽を信じないのですか。','大佐')
s='（ドラが楽譜を落とす。大佐が拾う。ドラも拾おうとする。二人は頭をぶつけ、お互いにうろたえる。起き上がると、二人とも楽譜をつかんでいる。）'
add(ex2,1267,1269,s,s,form='stage_direction')
add(ex2,1271,1272,'ドラと大佐　失礼しました。（二人とも震えながら。）',form='simultaneous_dialogue',stuff=('ドラと大佐','（二人とも震えながら。）'))
add(ex2,1274,1274,'ドラ　何でもありません。','ドラ')
add(ex2,1276,1276,'大佐　ええ、まったく。何でもありません。','大佐')
s='（ドラはピアノの腰掛けに座る。座るとき、二人とも楽譜を手放すので、また落ちる。）'
add(ex2,1278,1279,s,s,form='stage_direction')
add(ex2,1281,1281,'ドラ　あなたが楽譜を持っていらっしゃると思いました。','ドラ')
add(ex2,1283,1286,'大佐　（楽譜を拾いながら。）私はあなたが持っていらっしゃると思いまして。どうやらどちらも持っていなかったらしい。ははは！（傍白。）なんてばかなのだ。（ドラはもの思いにふけって座り、大佐はその上に身をかがめる。間。）何か弾いていただけませんか。','大佐',stuff=('（楽譜を拾いながら。）','（傍白。）','（ドラはもの思いにふけって座り、大佐はその上に身をかがめる。間。）'))
add(ex2,1288,1288,'ドラ　わたし、弾き方が分かりません。','ドラ')
add(ex2,1290,1291,'大佐　ああ、では、もう一つのを。（二人は先ほどの姿勢に戻る。間。）今日はとても暖かかったですね。','大佐',stuff=('（二人は先ほどの姿勢に戻る。間。）',))
add(ex2,1293,1293,'ドラ　とても。','ドラ')
add(ex2,1295,1295,'大佐　雷が来そうに見えますがね。','大佐')
add(ex2,1297,1297,'ドラ　来ますか。','ドラ')
add(ex2,1299,1301,'大佐　雷はお好きですか。いや、音楽はお好きですか。いや、稲妻はお好きですか、と言うべきでした。（ドラは無意識に鍵盤に触れる。）どうか何か弾いてください。','大佐',stuff=('（ドラは無意識に鍵盤に触れる。）',))
add(ex2,1303,1304,'ドラ　いいえ、わたし……わたし、何をしているか考えていなかったのです。何のお話でしたか。','ドラ')
add(ex2,1306,1306,'大佐　何の？　あなたの……私の……いえ！　雷の……音楽の……そう、稲妻の。','大佐')
add(ex2,1308,1308,'ドラ　わたし、稲妻は怖いのです。（第2幕。）［9］','ドラ')
for n,xs in enumerate([ex1,ex2],1):
 d['groups'].append(dict(id=f'dt-c02-home-excerpt-{n}',kind='quotation',members=[dict(segment_id=x) for x in xs],separator='\n'))
seg('dt-c02-p15',1310,1322,'paragraph','『ロミオとジュリエット』の第1幕第1場は、いさかい、斬り合い、怒った大公がそれをやめさせる場面と、興味を引く身体の行動でいっぱいだ。しかしどの行動も、両家の召使いからティボルト、ベンヴォーリオ、キャピュレット家とモンタギュー家の人々、大公に至るまで、それぞれの人柄を表している。人柄を表すことでこの行動はいっそう面白くなるが、さらに第三に、どの行動も物語を理解する助けになるから面白い。両家の憎しみはあまりに深く、召使い同士でさえ街で出会えば口論せずにいられないことが分かる。人物描写によって、後の場面でベンヴォーリオとティボルトが担う役割が準備される。さらに、この芝居の悲劇が起きるために欠かせない追放令が出る理由も示す。',marked=('ロミオとジュリエット',))
d['scope']['included'][0]['description_ja']=d['scope']['included'][0]['description_ja'].replace('人物描写への接続まで','人物描写を示す『家庭』二抜粋と『ロミオとジュリエット』導入まで')
d['scope']['known_gaps'][0]['description_ja']='第2章の続き（電子翻刻1324行、シェイクスピア『ロミオとジュリエット』の抜粋）から巻末まで未訳。同章原注[1]～[9]は参照番号を保持し、本文とリンクは章末で収録する。完稿後の全文見直しは未実施。'
d['provenance']['chapter_2_progress'].update(first_waiting_id='dt-c02-romeo-01',next_source_line=1324,coverage_end_source_line=1322,home_quote_units=[len(ex1),len(ex2)],home_comparison=witness)
class Dumper(yaml.SafeDumper):
 def ignore_aliases(self,d):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
def scalar(dr,s):return dr.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s and not any(l.endswith(' ') for l in s.splitlines()) else '"')
Dumper.add_representer(str,scalar)
rv=yaml.dump(d,Dumper=Dumper,allow_unicode=True,sort_keys=False,width=168).encode('utf-8')
assert yaml.safe_load(rv)==d and len(d['segments'])==139+2+len(ex1)+len(ex2)
sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')))
from translation_yaml import validate_document
err=validate_document(d,p.parent)
if err:raise ValueError(err)
assert p.read_bytes()==ob
tmp=p.with_suffix('.yaml.new');assert not tmp.exists();tmp.write_bytes(rv);tmp.replace(p)
print('Baker',len(d['segments']),'PG 1322 next 1324 Romeo',sha256(rv).hexdigest())
