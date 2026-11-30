from pathlib import Path
from hashlib import sha256
from datetime import date,timedelta
import sys,re,yaml
work=Path(__file__).resolve().parent
p=work.parent/'drafts/baker/dramatic-technique-en-ja.yaml'
fixed=(work/'theater-drama-36580.source').read_bytes()
ls=fixed.decode('latin1').splitlines()
ob=p.read_bytes(); assert sha256(ob).hexdigest()=='d4a8d4e2a4b7535d90598b407a215eb244b9f4ae10d68b26c2933e95263b9cec'
d=yaml.safe_load(ob); assert len(d['segments'])==736 and d['segments'][-1]['id']=='dt-c05-p13'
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
compare('dryden-spanish-fryar-strunk-1911','All for Love and The Spanish Fryar','en','https://books.google.com/books?id=ELc6AAAAMAAJ','ウィリアム・ストランク・ジュニア編、Belles-Lettres叢書、D. C. Heath、1911年。原注[9]。','ドライデン（1631–1700）の原劇と1911年の米国校訂版は日米とも保護期間満了。')
compare('flickinger-local-theatres-1911','The Influence of Local Theatrical Conditions upon the Drama of the Greeks','en','https://www.jstor.org/stable/3286804','ロイ・C・フリッキンガー、『The Classical Journal』第7巻第1号、1911年10月、3–20頁。原注[12]。','著者（1876–1942）と1911年の米国公刊。日米の保護期間は戦時加算を考慮しても満了。','https://aspace.lib.uiowa.edu/repositories/3/resources/1232')
ch('p14',4781,4789,'では五幕物に六組以上の装置、あるいは一幕であるべきところに二つや三つの装置が要ると分かったら、劇作家を志す人はどうするか。初めにどうしても要ると見えた一場面も、じつはぎこちない事情説明にすぎず、うまく扱えばすぐ次の場に取り込めることが多い。ドライデンの『スペインの修道士』第3幕第1場は通りである。修道士の服を着たロレンソが本物の修道士ドミニクに会い、金を渡して、自分をエルビラの部屋に通してくれるよう頼む。こういう場面を置くだけなのは、次の場の早いうちに二人が連れ立って現れる理由を、観客に分からせるのに手っ取り早いからである。',['スペインの修道士'])
rows=[[4791,4791,"第3幕第1場　通り","stage_direction"],[4793,4793,"（修道士の身なりをしたロレンソが登場し、ドミニクに会う。）","stage_direction"],[4795,4796,"ここで十五ほどのせりふが続き、手はずが整う。それから、",None],[4798,4798,"第2場","stage_direction"],[4800,4800,"（エルビラ、自室に登場。）","stage_direction"],[4802,4809,"エルビラ　来る、きっと来るわ。若い人は食欲が旺盛、こんなごちそうに二度も招かれる必要なんてめったにないもの。まあ、私がふしだらに走るとしたら、望みを遂げるまではそうならないつもりだけれど、私ほど腹を立てさせる夫を持ち、これほどそそる恋人と、罪を赦してくれるこんな聴罪師を持った女はないわ。では何を恐れる必要があるの？　良心ではないわ、あれは安全よ。霊の父が教会の阿片を一服くれて、眠らせてしまったから。あの人の罪をなだめる腕なら、キリスト教国のどんな宮廷でも宮廷付き聖職者になれる、と私が保証するわ。","dialogue"],[4811,4811,"（ロレンソとドミニク登場。）","stage_direction"],[4813,4814,"まあドミニク神父さま、どうでした？　あら、連れがいる！　二人で狩るとは、どんな獲物を追っていらっしゃるの？","dialogue"],[4816,4816,"ロレンソ（頭巾を持ち上げて）　すぐにお見せしましょう。","dialogue"],[4818,4818,"エルビラ　まあ、愛しい人！","dialogue"],[4820,4820,"ロレンソ　わが命！","dialogue"],[4822,4822,"エルビラ　わが魂！（二人は抱き合う。）","dialogue"],[4824,4826,"ドミニク　急にひどい目まいがして、目の前は霧に包まれたようで、何も聞こえず何も見えませぬ。［9］","dialogue"]]
for k,(a,b,j,form) in enumerate(rows,1):
 s=ch(f'dryden-fryar-{k:02}',a,b,j,form=form)
 if a==4795:continue
 w='ドライデン『スペインの修道士』第3幕第1–2場、ベイカー採録。原注[9]。'
 if a==4824:whole(s,'ジョン・ドライデン','John Dryden',w,'[9]','［9］')
 else:whole(s,'ジョン・ドライデン','John Dryden',w)
 cite(s,'dryden-spanish-fryar-strunk-1911')
ch('p15',4828,4832,'第1場で示す必要な事情のすべては、いとも簡単に第2場に移せる。男たちがエルビラの前にではなく、二人だけで登場すれば、関係はすぐ明らかにできる。今は二人が入る直前の独白でエルビラが述べることも、彼女の振る舞いとせりふで示せるだろう。')
ch('p16',4834,4838,'リロの『ジョージ・バーンウェル』のもとの最終幕［10］では、装置は「牢獄の一室」と「地下牢」である。この幕は、囚人が知人と面会できるどこかの部屋で、全体が起こるように、たやすく組み直せただろう。今なら、十八世紀の戯曲でいくつも使った装置を一組に替えることは多いだろう。',['ジョージ・バーンウェル'])
ch('p17',4840,4847,'原作の物語では家の上の階や下の階、内や外で起こった場面は、たやすく入れ替えたり、まとめたりできることが多い。ワシントン・スクエア・プレイヤーズで成功したルイス・ビーチの一幕物『田舎者』は、初稿では上の階と下の階の両方を見せた。この見苦しい配置は、すべてが下の階の一室で起きるよう、すぐ改められた。ブルワー＝リットンも『リシュリュー』の現在の第1幕第1場、屋内の場を、屋外に変えることを、一時は真剣に考えた。マクレディにこう書いた。',['田舎者','リシュリュー'])
for k,(a,b,j) in enumerate([
 (4849,4850,'マリオン・ド・ロルムの家の場をすっかり省く、とおっしゃる意味を教えてください。'),
 (4852,4852,'代わりの場は置かないおつもりですか。'),
 (4854,4857,'家の外だけにしたらどうです？　包みを持ったフランソワが出てきて、ユゲとモープラ［屋内の場に出る二人］を手短に使うのです。包みをどうしてもフランソワに渡したい、とおっしゃったのをお忘れなく。［11］')],1):
 t=ch(f'lytton-01-{k}',a,b,j)
 if k==3:whole(t,'エドワード・ブルワー＝リットン','Edward Bulwer-Lytton','マクレディ宛書簡第28信。第5章原注[11]。文中角括弧はベイカー。','[11]','［11］')
 else:whole(t,'エドワード・ブルワー＝リットン','Edward Bulwer-Lytton','マクレディ宛書簡第28信。第5章原注[11]。')
 cite(t,'lytton-macready-letters-1911')
ch('p18',4859,4860,'ギリシア劇では背景が固定していたので、本来なら屋内の場を屋外へ出した例が多い。')
t=ch('flickinger-01',4862,4882,'……劇の行動は必ず屋外で起こり、ふつうは宮殿か神殿の前だった。……おおむね、劇作家はこの点でも驚くばかりの工夫を見せた。例を幾つか挙げれば十分だろう。『アルケスティス』で、アポロンは、死体が屋内の皆を穢すからだと、アドメトスの宮殿を去る理由を説明する（エウリピデス『アルケスティス』22行以下）。アルケスティス自身も死にかけていながら、天の太陽を見納めに外へ出る（同206行）。オイディプスは民の苦しみをあまりに気にかけるので、召使いを介して尋ねさせることに耐えられず、自ら事情を知るため外へ出る（ソポクレス『オイディプス王』6行以下）。カリオンは家の祭壇に捧げ物をする煙で外へ追い出される（アリストパネス『福の神』821行以下）。プラウトゥスの『幽霊屋敷』では、喧嘩のすえ、奴隷の一人がもう一人に外へ追い出される（1行以下）。アガトンは日向で暖まらなければ、冬に歌を作れない（アリストパネス『女だけの祭』67行以下）。恋にやつれたパイドラは、光と風がほしいとせがむ（エウリピデス『ヒッポリュトス』181行）。そしてメデイアの乳母は、家の前でひとり語るのを詫びて、家の中の悲しみで息が詰まり、大地と空に言い広めて気を軽くしたくなったのだ、と口実を述べる（エウリピデス『メデイア』56行以下）。［12］',['アルケスティス','アルケスティス','同','オイディプス王','福の神','幽霊屋敷','女だけの祭','ヒッポリュトス','メデイア'])
whole(t,'ロイ・C・フリッキンガー','Roy C. Flickinger','『古典学誌』1911年10月号の論文。第5章原注[12]。','[12]','［12］')
cite(t,'flickinger-local-theatres-1911')
d['scope']['included'][0]['description_ja']='標題・献辞・著者序文、第1～4章本文・原注全92件、第5章の装置転換の例（ドライデン・ブルワー＝リットン・ギリシア劇、電子翻刻4882行）まで初稿収録。'
d['scope']['known_gaps'][0]['description_ja']='第5章の続き（電子翻刻4884行、異なる時に同じ場所で起こる場面をまとめる）以降と索引まで未収録。第5章原注[1]～[12]は呼出しを保持し、定義とリンクは章末収録予定。『ジョルジュ公妃』『オベルレ家』『雷雨』のベイカー所収英訳者・利用根拠は調査中。完稿後の全文対照、標題紙の意匠・反復区切り飾り・図案・索引の照合は未実施。'

ranges={}
for s in d['segments']:
 if s['section_id'] =='dt-c05':
  a=s['source_locations'][0]['line_start']; b=s['source_locations'][0]['line_end']
  for i in range(a,b+1):assert i not in ranges; ranges[i]=s['id']
assert not [(i,ls[i-1]) for i in range(4575,4883) if ls[i-1].strip() and i not in ranges]
class Dumper(yaml.SafeDumper):
 def ignore_aliases(self,data):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
def scalar(dr,s):return dr.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s and not any(l.endswith(' ') for l in s.splitlines()) else '"')
Dumper.add_representer(str,scalar)
rv=yaml.dump(d,Dumper=Dumper,allow_unicode=True,sort_keys=False,width=168).encode('utf-8')
assert yaml.safe_load(rv)==d and len(d['segments'])==758
sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')))
from translation_yaml import validate_document
err=validate_document(d,p.parent)
if err:raise ValueError(err)
assert p.read_bytes()==ob
tmp=p.with_suffix('.yaml.new');assert not tmp.exists();tmp.write_bytes(rv);tmp.replace(p)
print('Baker',len(d['segments']),'through line 4882; next 4884',sha256(rv).hexdigest())










