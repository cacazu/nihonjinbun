from pathlib import Path
from hashlib import sha256
from datetime import date,timedelta
import sys,re,yaml
work=Path(__file__).resolve().parent
p=work.parent/'drafts/baker/dramatic-technique-en-ja.yaml'
fixed=(work/'theater-drama-36580.source').read_bytes()
ls=fixed.decode('latin1').splitlines()
ob=p.read_bytes(); assert sha256(ob).hexdigest()=='2ec9d51efd4acbaf3ba2943e685905e23bd609a4c63bed89f7a40d3807c2aa2b'
d=yaml.safe_load(ob); assert len(d['segments'])==466 and d['segments'][-1]['id']=='dt-c04-p11'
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


compare('selwyn-my-best-play-1911','My Best Play','en','https://archive.org/details/sim_green-book-magazine_1911-03_5_3','Edgar Selwyn, The Green Book Album（ベイカー注は The Green Book Magazine）第5巻第3号、1911年3月、536–537頁。','米国公刊1911年。著者エドガー・セルウィン（1875–1944、ニューヨーク公共図書館資料）に係る日米の保護期間は戦時加算を考慮しても満了。','https://digitalcollections.nypl.org/items/510d47df-3df4-a3d9-e040-e00a18064a99')
compare('haraucourt-oberle-1905','Les Oberlé','fr','https://catalogue.bnf.fr/ark:/12148/cb30575544w','エドモン・アロクールによるルネ・バザンの小説の5幕舞台化。L’Illustration théâtrale 第21号、1905年12月9日。','フランスで1905年公刊、アロクール（1856–1941）・バザン（1853–1932）の仏語原作保護期間は日米とも満了。ベイカー所収の英訳は英訳者の原注明示がなく、仏語原作と区別して訳出出所を調査中。','https://ccfr.bnf.fr/portailccfr/ark:/16871/004BHPCT015998')
def whole(t,ja,en,why,se=None,je=None):
 s=t['source_text']; j=t['translation_ja']
 x=span(s,s if se is None else s[:s.index(se)].rstrip())
 y=span(j,j if je is None else j[:j.index(je)].rstrip())
 t.setdefault('attributions',[]).append(dict(voice='quoted_person',name_ja=ja,name_original=en,source_span=x,translation_span=y,evidence_ja=why))
def se(n,a,b,j,em=None):
 t=seg('dt-c04-'+n,a,b,j,em)
 whole(t,'エドガー・セルウィン','Edgar Selwyn','作者の創作談「My Best Play」。第4章原注[15]–[16]。角括弧で入る説明はベイカー。','[','［')
 cite(t,'selwyn-my-best-play-1911',536,537)
 return t
se('selwyn-01',3166,3178,'ちょうど去年のクリスマスのすぐ前でした。その時季がどういうわけか心に残り、小さな町からこちらに来て、置いてきた故郷の家を思い出し、クリスマスには帰りたいと切望している大勢の男たちには、ニューヨークはどれほど寂しいところだろうと考え始めました。きっと何百人もいるでしょう。何年も前に、「成功するまでは決して帰らない」と誓ってこちらに来て、その結果、一度も故郷の家でクリスマスを迎えていない人たちです。［最初の着想。］私たちをいつも成功者と見てくれる人がいる一方、決してそう見てくれない人もいます。この男たちが本当に自分を大事に思ってくれる人たちのいる故郷に帰れば、大都会で落伍者扱いされていても、成功した人と見てもらえることがよくあるでしょう。［人物の類型。］',['最初の着想。','人物の類型。'])
t=d['segments'][-1]; s=t['source_text']; j=t['translation_ja']
x=s.index('There is always'); y=j.index('私たちをいつも')
t['attributions'].append(dict(voice='quoted_person',name_ja='エドガー・セルウィン',name_original='Edgar Selwyn',source_span=span(s,s[x:s.index('[Type character.',x)].rstrip(),x),translation_span=span(j,j[y:j.index('［人物の類型。',y)].rstrip(),y),evidence_ja='途中にベイカーの角括弧を挟んだ後のセルウィンの声。'))
se('selwyn-02',3180,3197,'こういう人物なら芝居のよい題材になると思い、具体的なモデルになる人を探し始めました。ふと思い出したのは、ここニューヨークの51丁目の下宿にいたころに知り合った新聞記者です。独立で仕事をし、不機嫌でリウマチ持ちで、ねたみっぽく苦々しげな男でした。世の中の「裏事情」はすっかり分かっていた。哲学者めいていて、ほかの人には誰にでも生き方を説けるのに、そういう知恵を自分に生かすことはできないらしかった。下宿で口をきくのは私だけで、なぜそんな栄誉に私を選んだのか分かりません。とにかく選んでくれたので、悩みごとを洗いざらい聞かせてくれました。大きな野心を抱いて小さな町から出てきて、自分が志したことをすべてやり遂げるまでは絶対に帰らないと誓った。それなのに、一度も帰らなかったのです。成功できず、みすぼらしい服を着て、自分にはもう望みがないと思っていた。それでも先ほど言ったとおり、誰にでも、成功するには何をすればよいか教えられたのです。その下宿で彼に会っていたころは、こんな人は街に一人きりだと思っていましたが、その後、彼そっくりな人がほかにも大勢いると分かりました。［個々の人物。］',['個々の人物。'])
se('selwyn-03',3199,3208,'それで彼は『田舎から来た青年』のよい題材になると思い、ここニューヨークで現に送った暮らしをまとめました。人物は申し分なかったのですが、長くこちらに居すぎたため、中心人物には向かないと、ほどなく分かりました。世間の荒波にもまれ、何もかも知っていたのです。私に本当に必要だったのは、田舎から出てくるところを描け、そういう青年なら味わわずにはすまない誘惑と落胆を、順に舞台で見せられる青年でした。それで、この若い人物はまったく想像で描きました。［特定の人物の選定。］',['田舎から来た青年','特定の人物の選定。'])
se('selwyn-04',3210,3215,'この男は生意気でうぬぼれの強い若者でなくてはなりませんでした。街で厳しい目に遭ったとき、いっそう強い対照が出るようにするためです。小さな町には、こんな若者が大勢います。身近な機会を見ず、大都会ほどの場所でなければ、自分が伸びてゆく余地はないと思い込むのです。［目的が人物造形を決める。］［15］。',['目的が人物造形を決める。'])
q='年配の新聞記者の人物像に、実にうまくかみ合った。新聞記者が自分の経験を若い男の役に立てることができ、若い方がそれを生かして、最後には成功するからだ。そうして二人とも幸せに終わることになった。'
t=seg('dt-c04-p12',3217,3224,'セルウィン氏は、着想から人物の類型を経て個々の人物へと進み、年配の男のニューヨークでの暮らしと、青年の誘惑と落胆の物語を作った。そこまで来ると、自分の目的に一番合う物語はこの二つを合わせたものだと分かった。青年は「'+q+'」［16］。')
att(t,'boy "','"[16]',q,'エドガー・セルウィン','Edgar Selwyn','前に引いた「My Best Play」の続き。第4章原注[16]。')
cite(t,'selwyn-my-best-play-1911',536,537)
t=seg('dt-c04-p13',3226,3242,'セルウィン氏が筋立てに変える前、頭の中にあった二つの話は、どちらも出来事の連なりだった。その行動から一人、または二人の人物が分かり、二人を通して最初の着想が浮かぶ。こんなふうによく言う「事情を示す行動」とは、いったい何か。ルネ・バザンの『オベルレ家』には、アルザスの葡萄の収穫祭を描いた魅力的な章がある。女たちは仕事をしながら、アルザスの黒い蝶飾りの歌をうたう。小説では、興味深い描写のうちの一つの細部にすぎない。そのくだりは本のおよそ中ほどに来る。この小説を戯曲にするときは、第1幕で主人公ジャンが登場する前に、ドイツで勉学に打ち込むジャンが、故郷を支配するドイツ人とアルザス人の絶えない摩擦に気づかずにきた、と観客に分かってもらう必要があった。劇作家は小説の描写に感情を通わせ、ジャンがこの地のありさまを知らなかったことを、次のように劇の行動で示した。日暮れ、叔父ウルリヒと、近所のバスチアンとその娘オディールが、森の道でジャンを待っている。ドイツから着いたばかりのジャンは、駅から歩いて家へ向かっている。',['オベルレ家'])
cite(t,'haraucourt-oberle-1905',5)
ob1=[
(3244,3244,'（外。遠くから歌声が近づいてくる。）',None),
(3246,3247,'アルザスの娘たちの黒い蝶飾りは\n翼を広げた鳥のよう。','verse'),
(3249,3250,'ウルリヒ　あれ、聞け！　あんなアルザスの節をうたうとは、どこの向こう見ずだ？',None),
(3252,3253,'声\n山を越えてゆける。',None),
(3255,3255,'バスチアン　もし、あの子だったら！',None),
(3257,3258,'声\n向こうの様子を見ていられる。',None),
(3260,3260,'オディール　ジャンの声に間違いないわ。',None),
(3262,3262,'ウルリヒ　無茶な！　聞きつけられるぞ！',None),
(3264,3265,'声（近くなって）\nアルザスの娘たちの黒い蝶飾りは……',None),
(3267,3267,'ウルリヒ　まただ、さっきより大きな声で！',None),
(3269,3272,'声\n私たちが携える十字架のよう\n私たちと同じ心を持っていた\n男たち、女たちを忘れぬために。',None),
(3274,3275,'ウルリヒ　ジャン！　まったく、あの若い弁護士は法律を知らないらしい。ジャン！［17］',None)]
def obz(group,data,pp):
 for i,(a,b,j,form) in enumerate(data,1):
  t=seg(f'dt-c04-oberle-{group}-{i:02}',a,b,j,form=form,multiline=('\n' in j))
  whole(t,'エドモン・アロクール','Edmond Haraucourt','ルネ・バザン『オベルレ家』のアロクールによる舞台化。ベイカー所収英訳。第4章原注[17]–[18]。')
  cite(t,'haraucourt-oberle-1905',pp)
obz('1',ob1,5)
seg('dt-c04-p14',3277,3282,'同じ幕の終わりには、ドイツ軍がいつもいて、絶えず動き、油断なく見張っていることと、それがアルザス人の神経にどれほど障るかを示さなければならない。小説ならその多くは作者が描写してくれるだろう。戯曲では、せりふを言う一人ひとりと共に、兵隊がいるいら立たしさを感じる。劇が行動で事情を示す、申し分ない例である。')
ja2=['（一行が出かけようとしたところを、バスチアンが止める。）','バスチアン　しっ！','ジャン　何？','バスチアン（小声で）　聞け！','ジャン（小声で）　谷底で石が転がった。','ウルリヒ　まただ！','ジャン　足音だ！','ウルリヒ　馬のだ。','ジャン　それで？','ウルリヒ　巡回兵だ！','ジャン（心を動かされて）　あっ！','バスチアン　軽騎兵だ！','ジャン　何をしているんです？','ウルリヒ　見張っている。','バスチアン　訓練だ。','ウルリヒ　いつもだ！','ジャン　そうか！','バスチアン　昼も夜もだ。','ウルリヒ　休みなしだ。','バスチアン　脱走兵でも追っているのかもしれん。','ジャン　へえ！　脱走兵がいるんですか？','バスチアン　町では誰も言うまい。','オディール　でも、国境に住む私たちには分かるの。','ジャン　そうか！','バスチアン　グラン・フォンテーヌから出ていく奴は、ここを通る。','オディール（小声で）　うちの農場の近くよ。家から通るのが見えるの。','ジャン　そうか！','ウルリヒ　しっ！','ジャン　馬の息づかいが聞こえる。','ウルリヒ　静かに。','ジャン　悪いことをしているわけじゃない。','バスチアン　待て。','ウルリヒ　あそこだ……待て……のぞいてみろ。','ジャン　見えた……','ウルリヒ　上ってくる。','バスチアン　通り過ぎる。','ジャン　道を渡った。','ウルリヒ　今なら下りられる。','バスチアン　やれやれ！','ジャン　不思議です。ドイツでは二十回も、いや百回も、竜騎兵や軽騎兵の巡回に出会って、立派な姿に見とれました。ここでは……','ウルリヒ　ここでは？','ジャン　見るだけで胸が妙な気持ちになります。','ウルリヒ　まだ分からないかい、ジャン。あちらではあいつらの国だ。ここはおれたちの国なんだ。［18］']
pairs=[]; st=None
for i in range(3284,3374):
 if ls[i-1].strip():
  if st is None:st=i
 elif st is not None: pairs.append((st,i-1));st=None
if st is not None:pairs.append((st,3372))
assert len(pairs)==len(ja2)
obz('2',[(a,b,j,None) for (a,b),j in zip(pairs,ja2)],7)
scope=d['scope']; print('section4_batch',len(d['segments']),pairs[0],pairs[-1])

ranges={}
for s in d['segments']:
 if s['section_id']=='dt-c04':
  a=s['source_locations'][0]['line_start']; b=s['source_locations'][0]['line_end']
  for i in range(a,b+1):assert i not in ranges; ranges[i]=s['id']
assert not [(i,ls[i-1]) for i in range(2933,3373) if ls[i-1].strip() and i not in ranges]
class Dumper(yaml.SafeDumper):
 def ignore_aliases(self,data):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
def scalar(dr,s):return dr.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s and not any(l.endswith(' ') for l in s.splitlines()) else '"')
Dumper.add_representer(str,scalar)
rv=yaml.dump(d,Dumper=Dumper,allow_unicode=True,sort_keys=False,width=168).encode('utf-8')
assert yaml.safe_load(rv)==d and len(d['segments'])>466
sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')))
from translation_yaml import validate_document
err=validate_document(d,p.parent)
if err:raise ValueError(err)
assert p.read_bytes()==ob
tmp=p.with_suffix('.yaml.new');assert not tmp.exists();tmp.write_bytes(rv);tmp.replace(p)
print('Baker',len(d['segments']),'through line 3372; next 3374',sha256(rv).hexdigest())


