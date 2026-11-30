from pathlib import Path
from hashlib import sha256
import sys,re,yaml
work=Path(__file__).resolve().parent
p=work.parent/'drafts/baker/dramatic-technique-en-ja.yaml'
fixed=(work/'theater-drama-36580.source').read_bytes(); ls=fixed.decode('latin1').splitlines()
ob=p.read_bytes(); assert sha256(ob).hexdigest()=='6a7dc508df49c45d2c07c67cdac740887196200548bbf507ce2d51096fe3cb07'
d=yaml.safe_load(ob); assert len(d['segments'])==167 and d['segments'][-1]['id']=='dt-c02-p15'
sid='pg-36580-2011'; sc='dt-c02'
assert next(s for s in d['sources'] if s['id']==sid)['sha256']==sha256(fixed).hexdigest()
def sp(t,s):
 a=t.index(s);return dict(start=a,end=a+len(s),exact=s)
def seg(i,a,b,k,j,form=None,marked=()):
 raw=('\n' if k=='verse' else ' ').join(x.strip() for x in ls[a-1:b]); src=raw.replace('_','')
 assert src.strip() and all(x.strip() for x in src.splitlines())
 t=dict(id=i,section_id=sc,kind=k,origin='source',source_text=src,source_languages=['en'],
 source_locations=[dict(source_id=sid,precision='line',line_start=a,line_end=b)],translation_ja=j,translation_status='draft')
 if form:t['source_kind']=form
 for m in re.finditer(r'_([^_]+)_',raw):
  start=len(raw[:m.start()].replace('_','')); end=start+len(m[1])
  t.setdefault('annotations',[]).append(dict(side='source',kind='emphasis',span=dict(start=start,end=end,exact=m[1])))
 for e in marked:t.setdefault('annotations',[]).append(dict(side='translation',kind='emphasis',span=sp(j,e)))
 d['segments'].append(t);return i
items=[]
def add(a,b,j,name=None,k='paragraph',typ='dialogue', extra=()):
 items.append(seg(f'dt-c02-romeo-{len(items)+1:02d}',a,b,k,j,typ,tuple(([name] if name else [])+list(extra))))
def act(a,b,j):add(a,b,j,j,typ='stage_direction')
def say(a,b,n,j,k='paragraph'):add(a,b,n+'　'+j,n,k)
add(1324,1324,'第1場　ヴェローナ、広場。',typ='stage_heading',extra=('ヴェローナ、広場。',))
act(1326,1327,'（キャピュレット家のサムソンとグレゴリーが、剣と小盾を持って入る。）')
say(1329,1329,'サムソン','グレゴリー、断じて俺たちは炭なんか運ばねえぞ。')
say(1331,1331,'グレゴリー','ああ、運びゃ炭担ぎだ。')
say(1333,1333,'サムソン','腹に火がついたら、剣を引き抜くってことよ。')
say(1335,1335,'グレゴリー','そうとも、生きてるうちに首を輪っかから引き抜くんだな。')
say(1337,1337,'サムソン','カッとなったら俺は手が早いぜ。')
say(1339,1339,'グレゴリー','だが手を出すまでには、なかなかカッとならねえ。')
say(1341,1341,'サムソン','モンタギュー家の犬なら、俺をカッとさせるさ。')
add(1343,1343,'＊　＊　＊　＊　＊',typ='ellipsis')
add(1345,1345,'得物を抜け。モンタギュー家の奴らが二人来る。')
act(1347,1347,'（別の召使い二人、エイブラハムとバルサザーが入る。）')
say(1349,1349,'サムソン','こっちはもう剣をむき出しにした。喧嘩しろ。後ろは守るぜ。')
say(1351,1351,'グレゴリー','何だって？　俺に背を向けて逃げるってか。')
say(1353,1353,'サムソン','俺のことは心配するな。')
say(1355,1355,'グレゴリー','いやまったく、お前こそが心配だ！')
say(1357,1357,'サムソン','こっちが法に触れぬよう、向こうから仕掛けさせよう。')
say(1359,1359,'グレゴリー','すれ違いざまににらんでやる。どう受け取ろうと勝手だ。')
say(1361,1362,'サムソン','いや、度胸があれば何か言ってみろだ。奴らに親指を噛んでみせよう。黙っていれば面目を失う。')
say(1364,1364,'エイブラハム','おい、俺たちに親指を噛んでみせたのか。')
say(1366,1366,'サムソン','親指を噛んだのは確かだ、旦那。')
say(1368,1368,'エイブラハム','俺たちに噛んでみせたのかと聞いている、旦那。')
add(1370,1370,'サムソン　（グレゴリーに、傍白。）そうだと言っても、法はこちらの味方か。','サムソン',extra=('（グレゴリーに、傍白。）',))
say(1372,1372,'グレゴリー','いいや。')
say(1374,1375,'サムソン','いいや、旦那。あなたに親指を噛んでみせたんじゃない。だが、親指は噛んだよ、旦那。')
say(1377,1377,'グレゴリー','喧嘩を売る気か、旦那。')
say(1379,1379,'エイブラハム','喧嘩だと、旦那？　いや、ないね。')
say(1381,1381,'サムソン','その気なら相手をするぜ、旦那。俺の主人もお前の主人に劣っちゃいない。')
say(1383,1383,'エイブラハム','勝っちゃいない。')
say(1385,1385,'サムソン','まあな、旦那。')
act(1387,1387,'（ベンヴォーリオが入る。）')
say(1389,1389,'グレゴリー','「勝っている」と言え。俺たちの主人の親戚が来る。')
say(1391,1391,'サムソン','そう、勝っているよ、旦那。')
say(1393,1393,'エイブラハム','嘘をつけ。')
add(1395,1396,'サムソン　男なら抜け。グレゴリー、自慢の一太刀を忘れるな。\n（争いになる。）','サムソン','verse',extra=('（争いになる。）',))
add(1398,1400,'ベンヴォーリオ　離れろ、馬鹿者ども！\n剣を納めろ。自分が何をしているか分かっていない。\n（彼らの剣を払いのける。）','ベンヴォーリオ','verse',extra=('（彼らの剣を払いのける。）',))
act(1402,1402,'（ティボルトが入る。）')
say(1404,1405,'ティボルト','何だ、こんな腰抜けども相手に剣を抜いたのか。\nこっちを向け、ベンヴォーリオ。お前の死を見ろ。','verse')
say(1407,1408,'ベンヴォーリオ','私は争いを止めようとしているだけだ。剣を納めろ。\nそれとも剣を使うなら、一緒にこの者たちを引き離してくれ。','verse')
add(1410,1412,'ティボルト　剣を抜いて、平和を語るとはな！　その言葉は大嫌いだ。\n地獄もモンタギューの連中も、お前も、大嫌いだ。\n行くぞ、臆病者！（二人が争う。）','ティボルト','verse',extra=('（二人が争う。）',))
act(1414,1414,'（市民が三、四人と、棒や槍を持った役人たちが入る。）')
say(1416,1417,'役人','棒を、鉤槍を、槍を！　打て！　打ち倒せ！\nキャピュレットを倒せ！　モンタギューを倒せ！','verse')
act(1419,1419,'（上着姿のキャピュレットとキャピュレット夫人が入る。）')
say(1421,1421,'キャピュレット','何の騒ぎだ。おい、わしの長剣を持て！','verse')
say(1423,1423,'キャピュレット夫人','杖を、杖を！　剣を呼んで何になるのです。','verse')
say(1425,1426,'キャピュレット','剣だと言っとる！　モンタギューの老いぼれが来おった。\nわしへの当てつけに剣を振り回しおる。','verse')
act(1428,1428,'（モンタギューとモンタギュー夫人が入る。）')
say(1430,1430,'モンタギュー','悪党め、キャピュレット！　止めるな、放せ！','verse')
say(1432,1432,'モンタギュー夫人','敵を捜しに一歩たりとも行かせません。','verse')
act(1434,1434,'（大公が従者たちを連れて入る。）')
say(1436,1458,'大公','逆らう臣下、平和の敵よ。\n隣人の血でその剣を汚す不届き者ども、\n聞こえぬか。おい、人間面したけだものども。\nお前たちは、害をなす怒りの火を、\n己の血管から噴き出す赤い泉で消すのか。\n責め苦を受けたくなくば、その血まみれの手から\n怒りに染まった武器を地面に捨て、\n怒る大公の裁きを聞け。\nキャピュレット、モンタギュー、そなたらの軽口から生まれた騒ぎは、\n三たび市中の静けさをかき乱した。\nヴェローナの老いた市民は、身分にふさわしい装いを脱ぎ、\n老いた手に古い槍を取るまでになった。\n平和のなかで錆びついたその槍で、そなたらの腐りきった憎しみを引き離すためだ。\nまた市中の静けさを乱すなら、\n平和を破った代償は命で払ってもらう。\n今回はほかの者はすべて下がれ。\nキャピュレット、そなたは私について来い。\nモンタギューは今日の午後、この件について引き続きわれらの沙汰を聞くため、\nわれらがいつも裁きを行う、旧フリータウンへ来るがよい。\nもう一度言う。命が惜しくば皆立ち去れ。','verse')
act(1460,1460,'（モンタギュー、モンタギュー夫人、ベンヴォーリオを除いて全員退場。）')
d['groups'].append(dict(id='dt-c02-romeo-excerpt',kind='quotation',members=[dict(segment_id=x) for x in items],separator='\n'))
seg('dt-c02-p16',1462,1464,'paragraph','こうして、身体の行動でさえ面白さを生む理由がいくつもある。行動それ自体が面白いことも、人柄を示すから面白いことも、物語を前へ進めるから面白いことも、そのうち二つ以上の理由で面白いこともある。')
d['scope']['included'][0]['description_ja']=d['scope']['included'][0]['description_ja'].replace('『ロミオとジュリエット』導入まで','『ロミオとジュリエット』抜粋全体と直後の解説まで')
d['scope']['known_gaps'][0]['description_ja']='第2章の続き（電子翻刻1466行、デュマ・フィス『ジョルジュ公妃』例への導入）から巻末まで未訳。同章原注[1]～[9]は参照番号を保持し、本文とリンクは章末で収録する。完稿後の全文見直しは未実施。'
d['provenance']['chapter_2_progress'].update(first_waiting_id='dt-c02-p17',next_source_line=1466,coverage_end_source_line=1464,romeo_quote_units=len(items))
class Dumper(yaml.SafeDumper):
 def ignore_aliases(self,d):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
def scalar(dr,s):return dr.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s and not any(l.endswith(' ') for l in s.splitlines()) else '"')
Dumper.add_representer(str,scalar)
rv=yaml.dump(d,Dumper=Dumper,allow_unicode=True,sort_keys=False,width=168).encode('utf-8')
assert yaml.safe_load(rv)==d and len(d['segments'])==168+len(items)
sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')))
from translation_yaml import validate_document
err=validate_document(d,p.parent)
if err:raise ValueError(err)
assert p.read_bytes()==ob
tmp=p.with_suffix('.yaml.new');assert not tmp.exists();tmp.write_bytes(rv);tmp.replace(p)
print('Baker',len(d['segments']),'PG1464 next 1466; Romeo excerpt units',len(items),sha256(rv).hexdigest())
