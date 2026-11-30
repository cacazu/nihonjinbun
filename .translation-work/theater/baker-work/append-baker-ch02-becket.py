from pathlib import Path
from hashlib import sha256
import sys,re,yaml
work=Path(__file__).resolve().parent
p=work.parent/'drafts/baker/dramatic-technique-en-ja.yaml'
fixed=(work/'theater-drama-36580.source').read_bytes(); ls=fixed.decode('latin1').splitlines()
ob=p.read_bytes(); assert sha256(ob).hexdigest()=='a395201a3c77ee030e1c1b9f36dcf3b6084d9b18468ad6ae42c85894f56880ba'
d=yaml.safe_load(ob); assert len(d['segments'])==94 and d['segments'][-1]['id']=='dt-c02-p09'
sid='pg-36580-2011'; sc='dt-c02'
assert next(s for s in d['sources'] if s['id']==sid)['sha256']==sha256(fixed).hexdigest()
previous={s['id']:s for s in d['segments']}
previous['dt-c02-cymbeline-13']['translation_ja']=previous['dt-c02-cymbeline-13']['translation_ja'].replace('カッシベランとローマ勢を相手に戦い','カッシベランとともにローマ勢を相手に戦い')
previous['dt-c02-cymbeline-07']['translation_ja']=previous['dt-c02-cymbeline-07']['translation_ja'].replace('しかめずにはいられないその出来事','顔をしかめてみせるその出来事')
witness='https://archive.org/details/cu31924013558972'
d['sources'].append(dict(id='tennyson-irving-becket-1893',role='comparison',title='Becket: A Tragedy',languages=['en'],url=witness,edition='アルフレッド・テニスン。ヘンリー・アーヴィングが舞台用に編み、1893年2月6日ライシアム座上演。Macmillan、ロンドン・ニューヨーク、1893年。',
 work_rights=dict(status='public_domain',jurisdiction='日本・英国・米国',evidence_url=witness,note_ja='テニスン1892年没、舞台用編集をしたアーヴィング1905年没、出版1893年。本文・舞台用改訂の保護期間は各国で満了。'),
 transcription_rights=dict(status='unknown'),description_ja='原注[7]で引用元として記載のあるアーヴィング舞台本系統の原冊。本文はベイカー1919年版が引く英語に従う。'))
def span(t,s):
 a=t.index(s); return dict(start=a,end=a+len(s),exact=s)
def seg(i,a,b,k,j,form=None,marked=()):
 raw=('\n' if k=='verse' else ' ').join(x.strip() for x in ls[a-1:b])
 src=raw.replace('_',''); assert src.strip()
 t=dict(id=i,section_id=sc,kind=k,origin='source',source_text=src,source_languages=['en'],
 source_locations=[dict(source_id=sid,precision='line',line_start=a,line_end=b)],translation_ja=j,translation_status='draft')
 if form:
  t['source_kind']=form;t['source_locations'].append(dict(source_id='tennyson-irving-becket-1893',precision='work',url=witness))
 for m in re.finditer(r'_([^_]+)_',raw):
  start=len(raw[:m.start()].replace('_','')); end=start+len(m[1])
  t.setdefault('annotations',[]).append(dict(side='source',kind='emphasis',span=dict(start=start,end=end,exact=m[1])))
 for e in marked:
  t.setdefault('annotations',[]).append(dict(side='translation',kind='emphasis',span=span(j,e)))
 d['segments'].append(t)
 return i
items=[]
def add(a,b,j,mark=None,kind='verse',form='dialogue'):
 items.append(seg(f'dt-c02-becket-{len(items)+1:02d}',a,b,kind,j,form,(mark,) if mark else ()))
def act(a,b,j):
 add(a,b,j,j,'paragraph','stage_direction')
add(1056,1057,'フィッツ・アース　（逃げ去る修道士の最後の一人をつかまえて。）裏切り者ベケットはどこだ。','フィッツ・アース　（逃げ去る修道士の最後の一人をつかまえて。）')
add(1059,1063,'ベケット　ここにいる。\n王を裏切る者ではない。神の司祭、イングランドの首座大司教だ。\n（翼廊へ下りる。）お前たちが捜しているのはこの私だ。\n何の用だ。','ベケット')
add(1065,1065,'フィッツ・アース　お前の命だ。','フィッツ・アース')
add(1067,1067,'ド・トレイシー　お前の命だ。','ド・トレイシー')
add(1069,1069,'ド・モルヴィル　司教たちの破門を解くというなら別だ。','ド・モルヴィル')
add(1071,1073,'ベケット　決して解かない。\nあの者たちが教会に服するなら別だ。\nその求めには前にも答えたはずだ。','ベケット')
add(1075,1075,'ド・モルヴィル　ならば死ぬぞ。逃げろ！','ド・モルヴィル')
add(1077,1083,'ベケット　逃げぬ。\nお前に人を殺す覚悟がある以上に、私には殺される覚悟がある。\nヒュー、この聖なる床を私の血で染める気になど、半分もなれぬことをよく知っている。\n神がお前とこの者たちを赦されるように。だが私の群れの一人にでも手を出すなら、\n神の呪いがお前たちすべてを打ち砕くように！','ベケット')
add(1085,1086,'フィッツ・アース　捕らえて連れて行け！\n一緒に来い。いや、お前は囚われの身だ。来い！','フィッツ・アース')
act(1088,1088,'（フィッツ・アースが大司教の肩帯をつかむ。）')
add(1090,1090,'ベケット　下がれ！','ベケット')
act(1092,1092,'（フィッツ・アースを突き倒す。）')
add(1094,1094,'ド・モルヴィル　そうだ、捕らえろ。だが危害を加えるな。','ド・モルヴィル')
add(1096,1097,'フィッツ・アース　（抜き身の剣を手に進み出て。）お前のことは忘れぬと言ったはずだ！','フィッツ・アース')
add(1099,1099,'ベケット　淫らな取り持ちめ！','ベケット')
add(1101,1101,'フィッツ・アース　聞いたか。斬れ、斬れ。','フィッツ・アース')
act(1103,1103,'（大司教は斬りつけられ、額に傷を負う。）')
add(1105,1106,'ベケット　（手で目を覆い。）わが身を神の裁きに委ねます。','ベケット')
add(1108,1108,'フィッツ・アース　斬れ、トレイシー！','フィッツ・アース')
add(1110,1112,'ロザムンド　（内陣から階段を駆け下りて。）いけません、いけません、いけません、いけません。\nどうか、お慈悲を。\nご自分がお慈悲を受けたいと思うように。','ロザムンド')
add(1114,1114,'フィッツ・アース　斬れと言っている。','フィッツ・アース')
add(1116,1116,'グリム　ああ、神よ。ああ、高貴な騎士よ。なんという冒瀆だ！','グリム')
add(1118,1118,'フィッツ・アース　斬れ！　そう言っている。','フィッツ・アース')
add(1120,1120,'ド・トレイシー　ならば、これが返事だ。','ド・トレイシー')
act(1122,1122,'（剣がグリムの腕を打ち、そのはずみでベケットも傷を負う。）')
add(1124,1124,'これがとどめだ。世の争いから解き放ってやる！')
add(1126,1127,'ベケット　（膝をついて。）み手に、主よ、み手に……！（うつぶせに倒れる。）','ベケット')
add(1129,1129,'ド・ブリト　裏切り者は死んだ。もう二度と起き上がるまい。','ド・ブリト')
add(1131,1133,'（ド・ブリト、ド・トレイシー、フィッツ・アースは「王の者だ！」と叫び、駆け出る。ド・モルヴィルはゆっくり後に続く。稲妻が大聖堂を照らす。ベケットの遺体の傍らにひざまずくロザムンドの姿が見える。）［7］','（ド・ブリト、ド・トレイシー、フィッツ・アースは「王の者だ！」と叫び、駆け出る。ド・モルヴィルはゆっくり後に続く。稲妻が大聖堂を照らす。ベケットの遺体の傍らにひざまずくロザムンドの姿が見える。）','paragraph','stage_direction')
d['groups'].append(dict(id='dt-c02-becket-excerpt',kind='quotation',members=[dict(segment_id=x) for x in items],separator='\n'))
seg('dt-c02-p10',1135,1139,'paragraph','この抜粋では、身体の行動がたちまち観客の注意をとらえる。行動にまず興味を引かれた私たちは、やがて考える間もなく先へ先へと引き込まれ、ますます強く感情を動かされる。この抜粋のいたるところに行動がある。行動のない『シンベリン』のくだりは劇的でない。こちらの抜粋は、強烈に劇的である。',marked=('シンベリン',))
seg('dt-c02-p11',1141,1146,'paragraph','だが、演劇にそれほど欠かせない行動とは、正確には何か。多くの人にとって、観客の同情や反感を呼び起こす、物理的な、つまり身体の行動を意味する。たしかにメロドラマの行動は、たいてい行動そのもののためにある。有名なメロドラマ『命をかけた競走』のような宣伝を見れば、身体の行動そのもの以外はほとんど期待しないし、目にするものもほとんどそればかりだ。',marked=('命をかけた競走',))
d['scope']['included'][0]['description_ja']=d['scope']['included'][0]['description_ja'].replace('『シンベリン』の抜粋全体と第二の抜粋の導入まで','『シンベリン』と『ベケット』の抜粋全体、メロドラマの導入まで')
d['scope']['known_gaps'][0]['description_ja']='第2章の続き（電子翻刻1148行、『命をかけた競走』の宣伝文）から巻末まで未訳。同章原注[1]～[7]は参照番号を保持し、本文とリンクは章末で収録する。完稿後の全文見直しは未実施。'
d['provenance']['chapter_2_progress'].update(first_waiting_id='dt-c02-race-ad-01',next_source_line=1148,coverage_end_source_line=1146,becket_quote_units=len(items),becket_comparison=witness)
class Dumper(yaml.SafeDumper):
 def ignore_aliases(self,d):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
def scalar(dr,s):return dr.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s and not any(l.endswith(' ') for l in s.splitlines()) else '"')
Dumper.add_representer(str,scalar)
rv=yaml.dump(d,Dumper=Dumper,allow_unicode=True,sort_keys=False,width=168).encode('utf-8')
assert yaml.safe_load(rv)==d and len(d['segments'])==125
sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')))
from translation_yaml import validate_document
err=validate_document(d,p.parent)
if err:raise ValueError(err)
assert p.read_bytes()==ob
tmp=p.with_suffix('.yaml.new');assert not tmp.exists();tmp.write_bytes(rv);tmp.replace(p)
print('Baker',len(d['segments']),'PG 1146, next 1148 Advertisement',sha256(rv).hexdigest())
