from pathlib import Path
from hashlib import sha256
import sys,re,yaml
work=Path(__file__).resolve().parent
p=work.parent/'drafts/baker/dramatic-technique-en-ja.yaml'
fixed=(work/'theater-drama-36580.source').read_bytes(); ls=fixed.decode('latin1').splitlines()
ob=p.read_bytes(); assert sha256(ob).hexdigest()=='eb970874bce059495b53712affdfd97dde6c6a0aae32fe407c446924fd1427d1'
d=yaml.safe_load(ob); assert len(d['segments'])==220 and d['segments'][-1]['id']=='dt-c02-p16'
sid='pg-36580-2011'; sc='dt-c02'
assert next(s for s in d['sources'] if s['id']==sid)['sha256']==sha256(fixed).hexdigest()
drama='https://comedie-francaise.bibli.fr/index.php?id=2603&lvl=notice_display'
d['sources'].append(dict(id='dumas-princesse-georges-authority',role='comparison',title='La Princesse Georges',languages=['fr'],url=drama,
 edition='Alexandre Dumas fils。原注[10]：パリ、Calmann Lévy、『Théâtre complet』第5巻（ベイカー注に刷年なし）。原劇の著者・人物をコメディー・フランセーズとフランス国立図書館で確認。',
 work_rights=dict(status='public_domain',jurisdiction='日本・フランス・米国（フランス語原劇）',evidence_url='https://catalogue.bnf.fr/ark%3A/12148/cb395005910',note_ja='作者アレクサンドル・デュマ・フィスは1895年没。1919年版に載る英訳の既訳者・別刊は未確認で、フランス語原劇の保護期間判断と区別する。'),
 transcription_rights=dict(status='unknown'),description_ja='本文に引かれた英訳の訳者はベイカーの原注にはない。底本英語の日本語訳は草稿に保持し、公刊前に英訳の出所・利用根拠を再確認する。'))
def sp(t,s):
 a=t.index(s);return dict(start=a,end=a+len(s),exact=s)
def seg(i,a,b,k,j,form=None,marked=(),languages=('en',)):
 raw=('\n' if k=='verse' else ' ').join(x.strip() for x in ls[a-1:b]); src=raw.replace('_','')
 assert src.strip()
 t=dict(id=i,section_id=sc,kind=k,origin='source',source_text=src,source_languages=list(languages),
 source_locations=[dict(source_id=sid,precision='line',line_start=a,line_end=b)],translation_ja=j,translation_status='draft')
 if form:t['source_kind']=form
 for m in re.finditer(r'_([^_]+)_',raw):
  start=len(raw[:m.start()].replace('_','')); end=start+len(m[1])
  t.setdefault('annotations',[]).append(dict(side='source',kind='emphasis',span=dict(start=start,end=end,exact=m[1])))
 for e in marked:t.setdefault('annotations',[]).append(dict(side='translation',kind='emphasis',span=sp(j,e)))
 d['segments'].append(t);return i
seg('dt-c02-p17',1466,1471,'paragraph','だが、有名な芝居からほかの抜粋も調べると、演劇の行動とは、ただ身体が動く以上のことを指すのではないかと思えてくる。デュマ・フィスの『ジョルジュ公妃』の最初の場面では、身体の動きは多くも多彩でもない。それでもこの場面が劇的であることは疑えない。描かれた感情が、私たちの感情をすぐさま動かすからだ。',marked=('ジョルジュ公妃',))
du=[]
def add(a,b,j,n=None,form='dialogue',extras=()):
 marks=tuple(([n] if n else [])+list(extras))
 du.append(seg(f'dt-c02-dumas-{len(du)+1:02d}',a,b,'paragraph',j,form,marks))
def say(a,b,n,j,extras=()):add(a,b,n+'　'+j,n,extras=extras)
add(1473,1473,'第1幕第1場',form='stage_heading')
add(1475,1475,'客間。','客間。',form='stage_direction')
s='セヴリーヌが窓の近くで、カーテンを少し開け、外の様子をうかがっている。やがてロザリーが入る。'
add(1477,1478,s,s,form='stage_direction')
say(1480,1481,'セヴリーヌ','ロザリー！　やっとね！　なんという夜だったかしら！　十六時間も待ったのよ！（入ってきたロザリーに。）それで？',('（入ってきたロザリーに。）',))
say(1483,1483,'ロザリー','奥さま、公妃さまは取り乱してはなりません。')
say(1485,1485,'セヴリーヌ','公妃なんて呼ばないで。時間の無駄よ。')
say(1487,1487,'ロザリー','奥さまはお休みにもならず？')
say(1489,1489,'セヴリーヌ','ええ。')
say(1491,1491,'ロザリー','そうではないかと思いました。')
say(1493,1493,'セヴリーヌ','教えて。本当なの？')
say(1495,1495,'ロザリー','はい。')
say(1497,1497,'セヴリーヌ','それなら詳しく。')
say(1499,1502,'ロザリー','昨夜、公爵さまの後をつけました。奥さまにおっしゃったとおり、西部鉄道の駅へ行って九時半の汽車に乗ろうとなさいました。ただ、ヴェルサイユ行きではなく、ルーアン行きの切符をお買いになりました。')
say(1504,1504,'セヴリーヌ','でも一人だったのね？')
say(1506,1506,'ロザリー','はい。でも、公爵さまが着いて五分後に、女が来ました。')
say(1508,1508,'セヴリーヌ','誰だったの？')
say(1510,1510,'ロザリー','ああ、私より奥さまのほうがよくご存じの方です。')
say(1512,1512,'セヴリーヌ','私の知っている人なの？')
say(1514,1514,'ロザリー','はい。')
say(1516,1516,'セヴリーヌ','まさかああいう女たちじゃ……。')
say(1518,1519,'ロザリー','奥さまと親しいご友人のお一人です。申し分のないご身分の方です。')
say(1521,1521,'セヴリーヌ','ヴァランティーヌ？　ベルト？　違う……男爵夫人かしら？')
say(1523,1523,'ロザリー','シルヴァニー伯爵夫人です。')
say(1525,1526,'セヴリーヌ','あの人が？　そんなはずはないわ！　少なくとも九時まではここに、私と一緒にいたのよ。二人きりで夕食をとったの。')
say(1528,1528,'ロザリー','奥さまが何も疑っていないことを確かめていたのでしょう。')
say(1530,1530,'セヴリーヌ','ええ、何も。それで何時に汽車のところに来たの？')
say(1532,1532,'ロザリー','九時二十五分です。')
say(1534,1534,'セヴリーヌ','じゃあ、二十五分の間に……。')
say(1536,1540,'ロザリー','ご自宅にお戻りになり、服を着替え（いらしたときは全身黒ずくめでした）、サン＝ラザール駅へ行かれました。もっとも、奥さまのお屋敷との間には双方のお庭があるだけですし、あちらにはパリで一番の馬がいます。それに、私が聞いた話を信じるなら、こういうことには慣れていらっしゃるのです。')
say(1542,1543,'セヴリーヌ','こんなことになろうとは！　いちばん親しい友人なのに！　二人は言葉を交わしたの？［10］')
d['groups'].append(dict(id='dt-c02-dumas-excerpt',kind='quotation',members=[dict(segment_id=x) for x in du],separator='\n'))
seg('dt-c02-p18',1545,1547,'paragraph','この場面が注意を引くのは、セヴリーヌの心のありさまが明らかになるからだ。それだけで、単なる身体の動きよりはるかに興味を引き、私たちを動かす。')
seg('dt-c02-p19',1549,1550,'paragraph','『ジョルジュ公妃』について述べたことは、マーロウの『フォースタス博士』の結末になおよく当てはまる。',marked=('ジョルジュ公妃','フォースタス博士'))
fs=[]
def fr(a,b,j,form='dialogue',marks=(),languages=('en',),k='verse'):
 fs.append(seg(f'dt-c02-faustus-{len(fs)+1:02d}',a,b,k,j,form,marks,languages))
fr(1552,1576,'フォースタス　ああ、フォースタスよ。\n残された命は、ほんの一時間。\nそれが過ぎれば永劫の責め苦が待っている！\n絶えずめぐる天の諸天球よ、止まれ。\n時が止まり、真夜中が決して来ないように。\n麗しい自然の眼よ、昇れ、もう一度昇り、\n昼を永遠にしてくれ。この一時間をせめて、\n一年に、ひと月に、一週間に、まる一日に延ばしてくれ。\nフォースタスが悔い改め、魂を救えるように！\nおお、ゆっくり、ゆっくり駆けてくれ、夜の馬たちよ！\n星はまだ動いている。時は流れ、時計は鳴る。\n悪魔が来て、フォースタスは地獄に落とされる。\n……獣はみな幸いだ。\n死ねば、\n魂はたちまち自然の元素に溶けていく。\nだが私の魂は生き続け、地獄で苦しめられる。\n私を生んだ親に呪いあれ！\n違う、フォースタスよ、おのれを呪え。天国の喜びを\nお前から奪ったルシファーを呪え。\n（時計が十二時を打つ。）\nああ、鳴った、鳴った！　この身よ、空気に変われ。\nさもなくばルシファーが、生きたまま地獄へ連れていく！\n（雷鳴と稲妻。）\nああ、魂よ、細かな水滴に変わり、\n海に落ち、誰にも見つからずにいよ！',marks=('フォースタス','おお、ゆっくり、ゆっくり駆けてくれ、夜の馬たちよ！','（時計が十二時を打つ。）','（雷鳴と稲妻。）'),languages=('en','la'))
fr(1578,1578,'（悪魔たちが入る。）','stage_direction',('（悪魔たちが入る。）',),k='paragraph')
fr(1580,1584,'わが神よ、わが神よ、そう恐ろしい顔で私を見ないでください！\n毒蛇たちよ、今しばらく息をさせてくれ！\n醜い地獄よ、口を開けるな！　ルシファー、来ないでくれ！\n本は焼く。ああ、メフィストフィリス！\n（悪魔たち、フォースタスを連れて退場。）［11］',marks=('（悪魔たち、フォースタスを連れて退場。）',))
d['groups'].append(dict(id='dt-c02-faustus-excerpt',kind='quotation',members=[dict(segment_id=x) for x in fs],separator='\n'))
seg('dt-c02-p20',1586,1591,'paragraph','苦しめられるフォースタスが舞台の上を身もだえして動き回る以上、この場面にも身体の行動はもちろん必要である。しかし、それまでの場面で人柄が描かれ、苦しむ魂を的確に浮かび上がらせる見事な言葉がなかったら、行動の意味が私たちを深く動かせるほどはっきりするだろうか。ここで私たちを動かすのは、身体の行動よりも心のありさまではないか。確かにそうだ。')
d['scope']['included'][0]['description_ja']=d['scope']['included'][0]['description_ja'].replace('抜粋全体と直後の解説まで','抜粋全体と心の行動を示すデュマ／マーロウの二抜粋と解説まで')
d['scope']['known_gaps'][0]['description_ja']='第2章の続き（電子翻刻1593行、心の行動とロスタン『ロマネスク』）から巻末まで未訳。同章原注[1]～[11]は参照番号を保持し、本文とリンクは章末で収録する。完稿後の全文見直しは未実施。'
d['scope']['known_gaps'].append(dict(source_id=sid,segment_ids=du,description_ja='デュマ・フィスのフランス語原作とは別に、ベイカー1919年版がここで引く無署名英訳の出所・公刊時の権利根拠を確認する。現地対訳草稿であり、未確認の英訳をパブリックドメインとせず、公開前に確認。'))
d['provenance']['chapter_2_progress'].update(first_waiting_id='dt-c02-p21',next_source_line=1593,coverage_end_source_line=1591,dumas_quote_units=len(du),faustus_quote_units=len(fs))
class Dumper(yaml.SafeDumper):
 def ignore_aliases(self,d):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
def scalar(dr,s):return dr.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s and not any(l.endswith(' ') for l in s.splitlines()) else '"')
Dumper.add_representer(str,scalar)
rv=yaml.dump(d,Dumper=Dumper,allow_unicode=True,sort_keys=False,width=168).encode('utf-8')
assert yaml.safe_load(rv)==d and len(d['segments'])==224+len(du)+len(fs)
sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')))
from translation_yaml import validate_document
err=validate_document(d,p.parent)
if err:raise ValueError(err)
assert p.read_bytes()==ob
tmp=p.with_suffix('.yaml.new');assert not tmp.exists();tmp.write_bytes(rv);tmp.replace(p)
print('Baker',len(d['segments']),'PG1591 next 1593 Rostand',len(du),len(fs),sha256(rv).hexdigest())
