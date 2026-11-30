from pathlib import Path
from hashlib import sha256
from datetime import date,timedelta
import sys,re,yaml
work=Path(__file__).resolve().parent
p=work.parent/'drafts/baker/dramatic-technique-en-ja.yaml'
fixed=(work/'theater-drama-36580.source').read_bytes()
ls=fixed.decode('latin1').splitlines()
ob=p.read_bytes(); assert sha256(ob).hexdigest()=='1e41f16072eae23823743007adc683f49af47f8a8ef9164328df542b61003f56'
d=yaml.safe_load(ob); assert len(d['segments'])==556 and d['segments'][-1]['id']=='dt-c04-p33'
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
h=[[3760,3760,"タルボット　ここにいるのがタルボットだ。どなたが用かな？","verse"],[3762,3767,"使者　徳の高いオーヴェルニュ伯爵夫人が、\n殿の名声をつつましくお慕いし、\n私を通じて伏してお願いいたします。どうか\nお住まいの粗末な城まで、お越し願えませんか。\n誉れが大きな噂となり世界を満たすお方を\nこの目で見たと、誇ることができますように。","verse"],[3769,3772,"ブルゴーニュ公　そうなのか。ならば我らの戦は、\n穏やかな喜劇の余興に変わると見える。\nご婦人方が手合わせを願うようではな。\n閣下、しかるべきお方のお頼み、無下にはできませぬ。","verse"],[3774,3779,"タルボット　断るようなら、私を信じないでよい。\n男たちがいくら寄ってたかって弁舌を振るっても\n動かせなかった心を、女の親切が動かしたのだ。\nどうか、心からのお礼を申し上げ、\n仰せに従い、お伺いするとお伝え願いたい。\nご両所もどうかご一緒くださいませんか。","verse"],[3781,3783,"ベッドフォード公　いや、礼儀がそれを許しませぬ。\n呼ばれもしない客がいちばん喜ばれるのは\n帰ったときだと聞いたことがあります。","verse"],[3785,3787,"タルボット　仕方ない、では一人で、\nご婦人がどう迎えてくださるか試そう。\n隊長、これへ。（耳打ちする。）分かったか？","verse"],[3789,3789,"隊長　はい、閣下。そのとおりにいたします。（一同退場。）","dialogue"],[3791,3791,"第3場　伯爵夫人の城","stage_direction"],[3793,3793,"（伯爵夫人と門番登場。）","stage_direction"],[3795,3796,"伯爵夫人　門番、頼んだことを覚えておくのだ。\n用が済んだら、鍵を私のところに持っておいで。","verse"],[3798,3798,"門番　かしこまりました、奥方さま。（退場。）","dialogue"],[3800,3806,"伯爵夫人　手はずは整った。万事うまく運べば、\nこのたびの手柄で名高くなるだろう。\nキュロスの死で知られるスキタイのトミュリスのように。\nこの恐ろしい騎士の噂は大きく、\n成し遂げたことも負けず劣らずそうそうたるもの。\n耳で聞いたことを目でも確かめ、\nこの珍しい評判が本当か見定めたい。","verse"],[3808,3808,"（使者とタルボット登場。）","stage_direction"],[3810,3812,"使者　奥方さま、あなたのお望みどおり、\nお使いを立ててお招きした\nタルボット卿がおいでになりました。","verse"],[3814,3814,"伯爵夫人　ようこそ。何ですって、この人が？","dialogue"],[3816,3816,"使者　はい、奥方さま。","dialogue"],[3818,3827,"伯爵夫人　この人がフランスの災い？\nこの人が、諸国で恐れられ、\nその名で母親たちが赤ん坊を泣きやませるタルボット？\n噂は作り話、でたらめだったのね。\n見られるのはヘラクレスのような人かと、\nいかめしい顔で、固く引き締まった手足がたくましい、\n第二のヘクトルのような人かと思っていた。\nまあ、これは子ども、ちっぽけな小人ではないか！\nこんなに弱々しくしなびた小エビが、\n敵をそんなに恐れさせるはずがない。","verse"],[3829,3831,"タルボット　奥方さま、お騒がせしました。\nお手が離せないようですから、\nお訪ねするのは別の折にいたします。（行きかける。）","verse"],[3833,3833,"伯爵夫人　どういうつもり？　どこへ行くのか尋ねてきなさい。","dialogue"],[3835,3836,"使者　お待ちください、タルボット卿。奥方さまが\n急にお帰りになる理由を知りたいと仰せです。","verse"],[3838,3839,"タルボット　さて、思い違いをなさっているので、\nタルボットがここにいると証明しに行くのだ。","verse"],[3841,3841,"（門番が鍵を持って再登場。）","stage_direction"],[3843,3843,"伯爵夫人　おまえがその人なら、いまから捕虜だ。","dialogue"],[3845,3845,"タルボット　捕虜だと！　誰の！","dialogue"],[3847,3855,"伯爵夫人　私のだ、この血に飢えた卿よ。\nそのためにわが家へ誘い寄せたのだ。\nおまえの影は長年、私のとりこであった。\n画廊におまえの肖像を掛けてあるからだ。\nこれからは実体も同じ目に遭う。\nその脚と腕を鎖でつなごう。\n長年にわたり暴虐をふるい、\nわが国を荒らし、民を殺し、\nわが子ら、夫たちを捕虜にして送り去ったおまえの手足を。","verse"],[3857,3857,"タルボット　は、は、は！","dialogue"],[3859,3859,"伯爵夫人　笑うのか、ならず者め。その笑いが嘆きに変わるぞ。","dialogue"],[3861,3863,"タルボット　奥方さまがあまりに思い違いをなさるので笑うのだ。\nその厳しさをふるう相手が、\nタルボットの影のほかにもいると思うとは。","verse"],[3865,3865,"伯爵夫人　だって、おまえがその人だろう？","dialogue"],[3867,3867,"タルボット　いかにもそうだ。","dialogue"],[3869,3869,"伯爵夫人　ならば実体も捕らえたわけだ。","dialogue"],[3871,3877,"タルボット　いやいや、私は自分の影にすぎない。\n思い違いだ。私の実体はここにない。\nお見えになっているのは、人の形の\nほんの小さな、取るに足らぬ一部だからだ。\n奥方さま、もし全体がここにあったなら、\nあまりに大きくそびえて、\nとうていこの屋根の下には収まらないでしょう。","verse"],[3879,3881,"伯爵夫人　いまのところ、謎かけを売る男だな。\nここにいると言いながら、ここにいないと言う。\nそんなあべこべのことがどうして両立するのだ？","verse"],[3883,3883,"タルボット　それをいまお見せしましょう。","dialogue"],[3885,3886,"（角笛を吹く。太鼓が鳴り始め、砲の音が響く。門が破られる。）","stage_direction"],[3888,3888,"（兵士たち登場。）","stage_direction"],[3890,3895,"いかがです、奥方さま。お分かりになりましたか。\nタルボットは自分の影にすぎないと。\nこれこそ彼の実体、筋、腕、力です。\nこの力で、反抗するそなたらの首にくびきを掛け、\n都市を壊し、町々をくつがえし、\nたちまちすべてを荒れ果てさせるのです。","verse"],[3897,3902,"伯爵夫人　勝利のタルボット、辱めをお許しください。\nあなたは評判にたがわず、\n外見からうかがえる以上のお方でした。\n私の思い上がりでご立腹なさいませんように。\nまことのお姿にふさわしく、敬意をもって\nお迎えしなかったことを悔やんでおります。","verse"],[3904,3911,"タルボット　ご心配なく、美しいご婦人。私の体の\n外側のつくりを見誤ったように、\nタルボットの心までお見誤りなく。\nなさったことを私は恨んでおりませぬ。\n何か償っていただきたいことといえば、\nご寛容に甘え、こちらの葡萄酒を味わい、\nどんなごちそうがあるか拝見したいだけです。\n兵士たちは、いつでも腹をすかせておりますので。","verse"],[3913,3914,"伯爵夫人　心からおもてなしいたします。これほどの\n武人を家にお迎えできるとは光栄です。（一同退場。）","verse"]]
for k,(a,b,j,form) in enumerate(h,1):
 s=seg(f'dt-c04-henry-vi-{k:02}',a,b,j,form=form,multiline=('\n' in j))
 whole(s,'ウィリアム・シェイクスピア','William Shakespeare','ベイカーが帰属する『ヘンリー六世・第1部』第2幕第2–3場。')
 cite(s,'shakespeare-first-folio-1623')
q='劇的な状況を話して聞かせるだけなら、誰にでもできる。前もって準備し、受け入れさせ、もっともらしくし、何よりも結び目をほどくところに、技量がある。'
t=seg('dt-c04-p34',3916,3934,'雄弁を披露する数行もあるが、それは別として、第3場の出来事は、これ以上短くできるだろうか。伯爵夫人がタルボットを待つ。彼が来る。伯爵夫人は数行で彼の悪口を言う。彼は行こうとする。伯爵夫人が捕虜だと告げる。彼は笑い、夫人があっけにとられるあいだに、城までひそかに連れてきた軍勢を呼び入れる。タルボットが夫人の費用で自分と部下をもてなすよう求めると、夫人はすぐ承知する。この場面を読むと、デュマ・フィスの言葉を思い出す。「'+q+'」［27］。ここでシェイクスピアは結び目をほどかない。伯爵夫人はただ降参するだけだ。夫人がどう感じ、その後どうなったかは、すべて省かれる。この場では状況だけがものをいう。タルボットが入ってくる前に、伯爵夫人の人柄を、たやすくずっと多く見せられたはずだ。入ってきたら、二人の知恵の張り合いが、人柄を明かすと同時に、興味深い劇的対立を生んだかもしれない。たしかに伯爵夫人がタルボットを罠にかけたと思い、彼が平然と彼女をあざける瞬間には、もっと展開するだけの値打ちがある。ここではあまりに早く扱うので、兵士たちが登場する驚きも十分な効果を上げてはいない。これをやったのがシェイクスピアであっても、仕事は初心者のものである。')
att(t,'fils: "','\"[27]',q,'アレクサンドル・デュマ・フィス','Alexandre Dumas fils','『ある女の責め苦』序。第4章原注[27]。')
d['scope']['included'][0]['description_ja']='原書の標題・献辞・著者序文、第1～3章全文（原注50件）、第4章途中『ヘンリー六世・第1部』のタルボットと伯爵夫人の二場および解説（電子翻刻3934行）まで初稿収録。'
d['scope']['known_gaps'][0]['description_ja']='第4章の続き（電子翻刻3936行、『リチャード二世』の比較例）から巻末まで未訳。第4章原注[1]～[27]は参照番号を保持、注定義とリンクは章末で収録する。『ジョルジュ公妃』『オベルレ家』『雷雨』のベイカー所収英訳の訳者・利用根拠は別途調査中。完稿後の全文対照、標題紙の意匠・反復区切り飾り・図案・巻末索引の照合は未実施。'

ranges={}
for s in d['segments']:
 if s['section_id']=='dt-c04':
  a=s['source_locations'][0]['line_start']; b=s['source_locations'][0]['line_end']
  for i in range(a,b+1):assert i not in ranges; ranges[i]=s['id']
assert not [(i,ls[i-1]) for i in range(2933,3935) if ls[i-1].strip() and i not in ranges]
class Dumper(yaml.SafeDumper):
 def ignore_aliases(self,data):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
def scalar(dr,s):return dr.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s and not any(l.endswith(' ') for l in s.splitlines()) else '"')
Dumper.add_representer(str,scalar)
rv=yaml.dump(d,Dumper=Dumper,allow_unicode=True,sort_keys=False,width=168).encode('utf-8')
assert yaml.safe_load(rv)==d and len(d['segments'])==597
sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')))
from translation_yaml import validate_document
err=validate_document(d,p.parent)
if err:raise ValueError(err)
assert p.read_bytes()==ob
tmp=p.with_suffix('.yaml.new');assert not tmp.exists();tmp.write_bytes(rv);tmp.replace(p)
print('Baker',len(d['segments']),'through line 3934; next 3936',sha256(rv).hexdigest())




