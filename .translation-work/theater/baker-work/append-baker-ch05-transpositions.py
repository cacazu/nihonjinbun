from pathlib import Path
from hashlib import sha256
from datetime import date,timedelta
import sys,re,yaml
work=Path(__file__).resolve().parent
p=work.parent/'drafts/baker/dramatic-technique-en-ja.yaml'
fixed=(work/'theater-drama-36580.source').read_bytes()
ls=fixed.decode('latin1').splitlines()
ob=p.read_bytes(); assert sha256(ob).hexdigest()=='6f3520bd6a24879adba6c5fef25a171fe4cb50e40bfbaddc61555b74a9e31928'
d=yaml.safe_load(ob); assert len(d['segments'])==758 and d['segments'][-1]['id']=='dt-c05-flickinger-01'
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
compare('tatlock-martin-english-plays-1916','Representative English Plays from the Middle Ages to the End of the Nineteenth Century','en','https://archive.org/details/cu31924074477104','J・S・P・タトロック、R・G・マーティン編、Century、1916年。マーロウ『エドワード二世』への序、第5章原注[15]。','米国の1916年刊本。近世劇とは別に、引用された校訂者序の寄稿者と日本での利用根拠を精査中。',None,'unknown','日本・米国')
compare('neilson-cambridge-shakespeare-1906','The Complete Dramatic and Poetical Works of William Shakespeare, Cambridge Edition','en','https://openlibrary.org/books/OL16472718M/The_Complete_Dramatic_and_Poetical_Works_of_William_Shakespeare','1906年、Houghton, Mifflin、ケンブリッジ版。第5章原注[14]の版に合致する比較候補。','シェイクスピア原劇は日米とも保護期間満了。注が指す1906年ケンブリッジ版の序について現物の同文を再確認予定。',None,'unknown','日本・米国')
ch('p19',4884,4893,'装置の数を減らすすべがすぐには分からないとき、劇作家は、次のことをよく考えるべきである。同じ人、あるいは同じ人々に同じ場所で起こるのに、時が大きく離れるため別々に扱うのが必要に思える出来事は、一緒にできないだろうか。小説を劇にするときには、場面をこう縮める機会がたくさんある。『二都物語』を翻案してジェリー・クランチャーを出す人なら、たぶん彼の家の二場面を一つにするだろう。同じ人々が同じ場所で、別の時に経験する出来事を寄せ合わせるのが、使う場面を減らす一番やさしいやり方である。',['二都物語'])
ch('p20',4895,4908,'もちろん、異なる場所、異なる時に、同じ人々に起きたことも一緒にできる。名高い例は、アーヴィングがテニスンの『ベケット』の二場を詰めたことである。第2幕第2場「両王の会見」のモンミライユと、第3幕第3場「フレトヴァル、裏切者の野」の双方の要点を、モンミライユに置いた。じつに、何かが実際に起こった場所から別の場所へ、人物の一団を移し、ほかの大事な行動もできるようにすることが、しばしば必要になる。アロクールの『オベルレ家』の翻案では、ブラウジヒ家の晩餐会をジャン・オベルレの家に移し、その父母が客をもてなすことにした。そう変えることで、翻案者は晩餐会の直後に、ジャンの家で起きなくてはならない出来事を続けられる。この種の変更は、別の場所、ことによっては別の時に同じ人々に起こったことを、一つの場所に集めるのにかかわる。',['ベケット','オベルレ家'])
ch('p21',4910,4925,'ときには、必要な切り詰めのために、実際には同じ時刻に、別の場所で別の人物に起こったことを、同じ場所に集めなくてはならない。たとえば、芝居の主人公の娘が、ジャコバイト派の兄弟を家にかくまっている。その男を見た人は、王位請求者の当人と思い込んでいる。ホイッグ派の兵が家を捜しにくる。娘はスピネットの前に座り、自分と壁のあいだに兄弟をかがませ、たっぷりした服の裾で取り巻いて覆う。それから将校と兵が部屋を隅々まで捜しているあいだ、のんきそうに、はやりの曲を次々と弾く。ちょうどこのとき、離れたところでは、娘の恋人である若いホイッグ派の将校が、娘が王位請求者に惚れてかくまっているのではと恐れ、嫉妬に苦しんでいる。この恋人の場を別に作って、どうして時間を費やすのか。捜索隊を率いる将校を、この恋人にすればよい。そうすれば、同じ人々に同じ時、異なる場所で起きたことを、同じ場所で起こるようにして、もとの恋人の場で肝心だったことをすべて出せる。')
ch('p22',4927,4929,'同じように、同じ場所だが異なる時に二人に起きたことも、工夫しだいで、一人に起こることにして時間を節約できる場合がある。')
ch('p23',4931,4939,'最後に、別の人に異なる時、異なる場所で起きたことでも、都合のよい人物に起きるように組める場合がある。小説『オベルレ家』では、ほぼ中ほどで、ジャンと叔父のウルリヒが、秋のぶどうを摘む女たちのアルザスの歌を聞く。芝居では最初の場で、ジャンが駅から家へ歩く途中、自分でその歌をうたう［13］。シェイクスピアが『マクベス』の種本を扱った仕方も、歴史のうえで別の人物、時、場合によっては場所に結びついた出来事や細部を、一人のまわりにうまくまとめた例である。',['オベルレ家','マクベス'])
t=ch('macbeth-intro',4941,4949,'物語の大部分は、ホリンシェッドが［『スコットランド史』に］記したダンカンとマクベスの治世（西暦1034–1057年）の記述から取られているが、一部の細部は年代記の別の箇所から引く。たとえばマクベス夫人が従者たちを薬で眠らせることや第2幕第4場で語られる前兆など、ダンカン暗殺をめぐる幾つかの点は、ダンカンの先祖ダフ（西暦972年）の殺害から来る。そして「もう眠るな」と叫んだ声には、ダフの兄弟で、自分の甥を毒殺したケネスの良心の痛みが示唆を与えたらしい。［14］',['スコットランド史'])
whole(t,'ケンブリッジ版『マクベス』序の執筆者','Editor of the Cambridge edition, introduction to Macbeth','ベイカーの第5章原注[14]。Houghton Mifflin刊、同文校合と序の個別署名調査中。','[14]','［14］')
cite(t,'neilson-cambridge-shakespeare-1906')
ch('p24',4951,4953,'マーロウの『エドワード二世』は、ホリンシェッドの『年代記』の一部を劇にしたものだ。材料を詰めるための今述べた手立てを、すべてよく心得ていたことが、この劇で分かる。',['エドワード二世','年代記'])
t=ch('marlowe-intro',4955,4975,'行動は、ギャヴィストンが呼び戻された1307年から、エドワードの死ぬ1327年までの二十年にわたる。マーロウが物語を扱うときには、王が全く無能で、ろくでもない寵臣たちのいいなりだったという、一つの肝心な事実を際立たせるため、出来事を選び、配置を変えている。ギャヴィストンは1312年に処刑され、アイルランド（第2幕第2場）とスコットランド（同）の騒乱は、その死後に起きた。だがマーロウは両方とも時を早めて、ギャヴィストンの有害な影響に結びつけた。ウォリックはバラブリッジの戦いの七年前、1315年に病床で死んだ。ところがギャヴィストンを殺した報復に捕らえられ、処刑を命じられるよう、マーロウは生かしておく。幕が開く時点ではケント伯は六歳だったが、王の相談役と支持者が要るので、マーロウはケントをそれに使った。劇では、若いスペンサーがじきにギャヴィストンに代わって王の寵臣になる。実際は、この若いヒュー・ル・ディスペンサーはギャヴィストンの敵であり、その死から六年ほどはなおエドワードの敵だった。史実ではモーティマー一族はスペンサー一族と同じく、治世の後半に属する。しかし、王妃と若いモーティマーの関係にわけをつけるため、マーロウは冒頭に移し、諸侯の評議を率いる役にした。［15］')
whole(t,'J・S・P・タトロック／R・G・マーティン編の戯曲選集','J. S. P. Tatlock and R. G. Martin, eds.','『エドワード二世』序。編者名を示すベイカー第5章原注[15]。','[15]','［15］')
cite(t,'tatlock-martin-english-plays-1916')
ch('p25',4977,4980,'このような切り詰めで肝心なのは、使いたいより多くの場面に悩まされたら、まず、どの場面に欠かせない行動があり、その場所を残さなくてはならないかを決めることだ。次に、残りの場面のどれが工夫しだいでそこへ組み込めるかを考える。')
ch('p26',4982,5011,'たしかに劇作家は、もともとは大きく離れた場所や時に起こるつもりで考えた場面を一組の舞台装置で演じられるよう作り直すのに、たいへんな工夫と腕を養わなくてはならない。すでに述べたように、シェイクスピアのころの公開劇場では、せりふ、小道具、札からちょっと手がかりを得るだけで、観客が想像の中で場を替えた。王政復古になると大がかりな装置が現れた。それ以前のイングランド宮廷の上演と、貴族が亡命中に通った大陸の劇場の贈り物である。劇作家は今度は「引いて開く舞台装置」で、次々と場所を替えた。『スペインの修道士』第2幕第1場は「王妃の控えの間」。第2場では「装置が左右に引かれ、正装で座る王妃が見える。隣にバートラムが立ち、それからテレサ、その他」。ごく近ごろまで、この引く装置が使われた。板に描いた装置は舞台の左右へ引き出せたが、芝居が現実に見える効果を壊さずには引けなかった。どんな明かりでも、照らされたまま動かせば幻は消え、暗くして替えても一瞬でなければ幻をさまたげた。この難点を克服しようと、近年、数々の装置が発明された。回り舞台、台車式の舞台、沈む舞台である［16］。これで幕の途中で場所を替えても、まず難がなくなったのは疑いない。困るのは、大半が大がかりで高価であり、ごく少数の劇場にしかないことだ。だからこれを当てにして上演してもむだである。巡業に出ると、成功に要る上演条件が手に入らないからだ。ときには『裁判中』のように、単純でたやすく運べる装置で、巡業でもこうした素早い変更ができる。今は、場所の変更をなんとか気にならないほど早くしようと、発明の努力が続いている。それでも、そうすると芝居が大いに損をするのでなければ、また明かりを落とすか幕を下ろしたとき、ほぼ一瞬で替えられるのでなければ、一幕に一組の装置を守るほうが賢い。',['スペインの修道士','裁判中'])
d['scope']['included'][0]['description_ja']='標題・献辞・著者序文、第1～4章本文・原注全92件、第5章の場面のまとめ方から装置の変更をめぐる歴史（電子翻刻5011行）まで初稿収録。'
d['scope']['known_gaps'][0]['description_ja']='第5章の続き（電子翻刻5013行、場面転換をいちがいに減らすことへの反論）以降と索引は未収録。第5章原注[1]～[16]は呼出しを保持し、定義とリンクは章末収録予定。『ジョルジュ公妃』『オベルレ家』『雷雨』の所収英訳者と、複数の編集者が関わる所収引用の利用根拠は調査中。完稿後の全文対照、扉・反復飾り・図案・索引の照合は未実施。'

ranges={}
for s in d['segments']:
 if s['section_id'] =='dt-c05':
  a=s['source_locations'][0]['line_start']; b=s['source_locations'][0]['line_end']
  for i in range(a,b+1):assert i not in ranges; ranges[i]=s['id']
assert not [(i,ls[i-1]) for i in range(4575,5012) if ls[i-1].strip() and i not in ranges]
class Dumper(yaml.SafeDumper):
 def ignore_aliases(self,data):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
def scalar(dr,s):return dr.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s and not any(l.endswith(' ') for l in s.splitlines()) else '"')
Dumper.add_representer(str,scalar)
rv=yaml.dump(d,Dumper=Dumper,allow_unicode=True,sort_keys=False,width=168).encode('utf-8')
assert yaml.safe_load(rv)==d and len(d['segments'])==768
sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')))
from translation_yaml import validate_document
err=validate_document(d,p.parent)
if err:raise ValueError(err)
assert p.read_bytes()==ob
tmp=p.with_suffix('.yaml.new');assert not tmp.exists();tmp.write_bytes(rv);tmp.replace(p)
print('Baker',len(d['segments']),'through line 5011; next 5013',sha256(rv).hexdigest())











