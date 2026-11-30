from pathlib import Path
from hashlib import sha256
from datetime import date,timedelta
import sys,re,yaml
work=Path(__file__).resolve().parent
p=work.parent/'drafts/baker/dramatic-technique-en-ja.yaml'
fixed=(work/'theater-drama-36580.source').read_bytes()
ls=fixed.decode('latin1').splitlines()
ob=p.read_bytes(); assert sha256(ob).hexdigest()=='bdf0fbd48ccfaeca5e1caebd88882e7e981388859cb80fb4242dd19a78303b15'
d=yaml.safe_load(ob); assert len(d['segments'])==717 and d['segments'][-1]['id']=='dt-c04-note-42-text'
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
compare('meredith-comedy-scribner-1897','An Essay on Comedy, and the Uses of the Comic Spirit','en','https://archive.org/details/essayoncomedyuse00mereuoft','ジョージ・メレディス。Charles Scribner’s Sons、ニューヨーク1897年。第5章原注[1]。','ジョージ・メレディス（1828–1909）、原文と1897年版の保護期間は日米とも満了。')
compare('strindberg-julia-bjorkman-1913','Plays by August Strindberg, Second Series: Miss Julia','en','https://www.gutenberg.org/ebooks/14347','エドウィン・ビョルクマンによる作者序文の英訳。Charles Scribner’s Sons、1913年。ベイカー第5章原注[4]。','スウェーデン語原作者（1849–1912）と英訳者（1866–1951）および1913米国刊から、日米の保護期間は戦時加算を考慮しても満了。','https://ead-pdfs.library.yale.edu/946.pdf')
compare('kennedy-servant-harper-1908','The Servant in the House','en','https://archive.org/details/servanthousechar00kennrich','チャールズ・ラン・ケネディ著。Harper & Brothers、ニューヨーク1908年、13頁。第5章原注[6]。','著者（1871–1950）の米国早期刊作品。日米とも保護期間満了。','https://www.si.edu/object/archives/components/sova-aaa-caffchar-ref23')
sec='dt-c05'
def ch(i,a,b,j,em=None,kind='paragraph',form=None,multiline=False):
 return seg('dt-c05-'+i,a,b,j,em,section=sec,kind=kind,form=form,multiline=multiline)
def partial(t,j,maker,latin,evi,start,end=None):
 s=t['source_text']; i=s.index(start); i=i+len(start)
 q=s[i:s.index(end,i) if end else len(s)]
 t.setdefault('attributions',[]).append(dict(voice='quoted_person',name_ja=maker,name_original=latin,source_span=span(s,q,i),translation_span=span(t['translation_ja'],j),evidence_ja=evi))
d['sections'].append(dict(id=sec,parent_id=None,kind='chapter',origin='source',heading_segment_ids=['dt-c05-number','dt-c05-heading']))
ch('number',4575,4575,'第5章',kind='heading')
ch('heading',4577,4578,'題材から筋立てへ：材料を配分する：幕の数と長さ',kind='heading')
ch('p01',4581,4591,'劇作家は素材のままの物語を、舞台で許される限られた時間内に上演できるよう配分するとき、たちまち「何幕にするか」と問われる。経験の浅い劇作家は、物語に必要らしい舞台装置の変更の数に気づき、板挟みになる。舞台が変わるごとに一幕を与えれば、一幕が数分ずつの、細切れの芝居になる。必要な場を全部五幕に詰め込めば、シェイクスピアの『マクベス』第5幕をなす八場や、『ヘンリー六世・第2部』第4幕の十場のように、場が細切れになる。そしてどちらの場合も、数多くの場の一つひとつを十分に扱おうとすれば、合計の長さは劇場が許す約二時間半の制限を超えそうである。',['マクベス','ヘンリー六世'])
q='五幕なら裾を引く長衣のように威厳がある。一幕、二幕、三幕では短いスカートとなり、品位が落ちる。'
t=ch('p02',4593,4599,'三幕、四幕、五幕のいずれかを、慣習や劇の品位から好むべきだという気持ちは、すぐ捨てよう。英語を話す人々の想像力にエリザベス朝演劇がかけた魔法はあまりに強く、つい近ごろまで、こういう考えが通っていた。「'+q+'」［1］。いまなら劇作家は、自分が一番よいと思うままに、三幕、四幕、五幕の芝居を考えてよい。')
att(t,'accepted: "','"[1]',q,'ジョージ・メレディス','George Meredith','第5章原注[1]。五幕制を皮肉る『喜劇論』の一文。')
cite(t,'meredith-comedy-scribner-1897',8)
q='幕への区分をなくそうとした。それは、幻を信じる力が衰えている私たちにとって、幕間がよくない影響をもたらすと恐れるようになったからだ。観客には考え直す暇ができ、催眠術師である作者の暗示から離れてしまう。私の劇はたぶん一時間半になる。その長さか、それより長くても、講義や説教や討論に耳を傾けられるのだから、同じ時間を劇に当てても疲れはしないと考えた。すでに1872年に、最初の劇の試みの一つであった『追放者』で、同じ凝縮した形式を試したが、ほとんど成功しなかった。作品を五幕に書き上げてから、落ち着きがなく、効果が散ることに気づいた。それで燃やした。灰の中から現れたのは、印刷すれば五十頁、上演には一時間かかる、組み立てのよい一幕だった。だから今回の戯曲の形式は新しくないが、私自身のものらしく、これから美的なきまりが変われば、時宜を得たものになるかもしれない。'
t=ch('p03',4601,4629,'舞台を変える必要がないなら、なぜ一つの長い幕で芝居をするのが望ましくないのか。一見、途切れずに進むのは利点に思える。だが観客が注意を持続させる力には、はっきり限界がある。エウリピデスの『トロイアの女たち』［2］か、フォン・ホーフマンスタールの『エレクトラ』［3］を上演で見た人なら、それぞれ一晩の出し物としては短くても、初めから終わりまで休みなく進むので、見る者は疲れ果てると分かるだろう。まったく肉体的な疲労のため、大半の観客は長い一幕物に反応できなくなる。そこで実際上、一幕物は十五分から一時間で扱える題材に限られ、平均は二十分から四十五分になる。長い一幕物の問題を、ストリンドベリがうまく言い表している。『令嬢ジュリー』の序文には、こうある。「'+q,['トロイアの女たち','エレクトラ','令嬢ジュリー','追放者'])
partial(t,q,'アウグスト・ストリンドベリ','August Strindberg','第5章原注[4]、ビョルクマン英訳。ベイカーが序文を二段落に分けて引用。','the problem which the play in one long act involves: "')
cite(t,'strindberg-julia-bjorkman-1913')
t=ch('strindberg-02',4631,4633,'私の望みは今でも、一幕で一晩を通す上演を、座って最後まで見られるところまで鍛えられた観客である。だがそこまで行くには、たくさんの実験が要るだろう」［4］。')
whole(t,'アウグスト・ストリンドベリ','August Strindberg','『令嬢ジュリー』作者序文、ビョルクマン英訳。ベイカー第5章原注[4]。','[4]','［4］')
cite(t,'strindberg-julia-bjorkman-1913')
ch('p04',4635,4645,'二幕だけの芝居もむずかしさは同じだ。一晩を満たすには各幕が一時間か、それ以上続かなくてはならない。『冬物語』は実際には二幕物である。第1幕はハーマイオニとレオンティーズの物語、第2幕はフロリゼルとパーディタの物語で、幕のあいだを合唱役の「時」が隔てる。この劇を五幕に分け、近代式の装置を使うと、「時」の語る中ほどですっかりばらばらになる効果を生んだ。グランヴィル・バーカー氏の近ごろの再演のように、二つの部分をそれぞれ中断せず演じると、この効果はなくなり、本来の分け方が芸術的に正しいことがはっきりする。だが二つともあまりに長いので、この形で『冬物語』を見ると、今日の観客の注意力には相当の無理がかかる。',['冬物語','ハーマイオニ','レオンティーズ','フロリゼル','パーディタ','時','冬物語'])
ch('p05',4647,4656,'反対に二時間半のうちで五幕を超えると、エリザベス朝の二部作のように、今日では耐えられないが、上演を翌日にまたがらせることになる。さもなければ、幕を細切れに書いて、舞台装置がひんぱんに替わり、幕がたびたび下りるので、望む幻が壊れてしまう。一幕、二幕、六幕、さらに多い幕であっても、何か根本的に悪いわけではない。好みが変わったり、題材の都合があったりして、ごくまれに、そうした区分が望ましくなることもある。それを承知のうえで、今日の芝居の標準は三幕、四幕、五幕といえる。')
ch('p06',4658,4668,'長い一幕物や二幕物には、もう一つ難点がある。『令嬢ジュリー』のように、一時間半しか続かないと、別の出し物で一晩を満たさねばならない。第一に、どの芝居も十分に持ち味を見せられる組み合わせは、けっして簡単ではない。ふつうの観客も、一晩に二度も三度も新しい人物や新しい筋立てに気持ちを切り替えるのは好きではない。職業劇場では、バリーの短い戯曲のおかげで、一般の観客は一晩のうちに次の題材へ関心を移すことにいくらか慣れたが、いわゆる「実験的」な劇場を除けば、複数の芝居を組んだ番組が好まれることはめったにない。',['令嬢ジュリー'])
ch('p07',4670,4688,'三幕の長所は、四幕や五幕より一幕ずつにゆとりができることだ。そのおかげで、観客の目の前で人物描写を深めることも、幕の中心をなす目的に関係する、事情を示す行動をもっと数多く見せることもできる。その代わり、三幕では時間の経過を暗示できる切れ目が二つしかない。四幕と三幕とのあいだに本質的な優劣はなく、五幕と比べても同じだ。五幕自体が四幕や三幕にまさるわけではないし、韻文劇にはこの区分しかないと考えた人もいるらしいが、そういうこともない。一幕のなかで不器用に舞台を替えるのを避けるには、三幕より、四幕か五幕をどうしても使うことがある。劇にする物語に出来事が多いほど、また行動で示すべき人物の側面が多いほど、劇作家は幕や場を多く使わなくてはならない。物語の一部だから、あるいは人物に著しい変化があるから、長い時間の経過が要るなら、幕間をもっと置き、結果として幕も増やさなければならない。そこで、三、四、五幕のどれを選ぶかを決める主な要素は、必要な場所の変更と時間の経過である。',['幕間'])
ch('p08',4690,4698,'演劇を理論から研究する人たちは、数世紀ものあいだ、場所と時間の二つの統一に頭を悩ませてきた。だが現に劇を書く人には、それについての一般論はほとんど役に立たず、どの戯曲でも場所と時間の問題は自分で解かなければならないのがふつうだった。舞台の転換の実際は、現に、あるいは想像のうちで、たくさん場所を変えることを舞台の物理的な条件が許すかどうかに、何よりもかかってきたし、これからもそうだろう。背景が固定し、合唱隊がほとんど常にいるギリシア劇場では、場所の統一を試みざるをえなかったが、ギリシアの劇作家はしばしばこの制約を破った。')
t=ch('lessing-01',4700,4715,'古代の人々が劇で第一とした法則は行動の統一であった。時間と場所の統一は、その結果にすぎず、合唱隊との結びつきが生まれなければ、必要が求める以上に厳密に守ることはまずなかったろう。というのも、行動には大勢の人の居合わせることが必要であり、この集まりがいつも変わらないからだ。その人々は、ただの好奇心で離れるときの習慣以上に、家から遠くへ出かけることも、長く留守にすることもできない。そこで行動の場をほぼ同じ一点に定め、時間を同じ一日で区切らざるをえなかった。彼らはこの制約をまじめに守ったが、理解にしなやかさがあったので、九つのうち七つは、それで失うより得る方が多かった。この制約を理由に行動を単純にし、余計なものをみな落としたからである。そうして要点だけに絞られた行動は、ほとんど理想といえる姿になった。この形こそ行動をもっともよく展開させ、時間と場所の事情から補うこともほとんどなかった。')
whole(t,'ゴットホルト・エフライム・レッシング','Gotthold Ephraim Lessing','『ハンブルク演劇論』、ヘレン・ツィマーン英訳のボーン叢書版。第5章原注[5]。')
cite(t,'lessing-zimmern-bohn-1890',370)
t=ch('lessing-02',4717,4734,'一方フランス人は、ギリシアの単純さを知る前に、スペイン流の奔放な筋立てに慣らされてしまい、行動を本当に統一する魅力を感じない。時間と場所の統一を、行動の統一の結果とみなさず、行動を舞台に出すため絶対に必要な条件と考えた。そのため、もっと込み入って豊かな行動をこの二つの条件に合わせるのに、合唱隊を使うのに必要だった厳しさをそっくり当てはめた。しかし合唱隊そのものは全廃していた。そしてそれがどれほどむずかしく、ときには不可能でさえあるかと知ると、反抗する勇気もない圧制的な規則と休戦した。一つの場所の代わりに、今はここ、次はそこだと想像できる、どことも定まらぬ場所を入れた。組み合わせる場所があまり離れず、どれにも特別な装置を要せず、同じ装置がどちらにもほぼ合えば十分だった。一日の統一に代えて、持続時間の統一を置いた。日の出や日暮れに誰も触れず、寝床にも行かないか、行くにせよ一度だけという時間を、そのあいだにいくら出来事があっても、一日として通したのである。［5］')
whole(t,'ゴットホルト・エフライム・レッシング','Gotthold Ephraim Lessing','同じボーン叢書英訳の続き、原注[5]。','[5]','［5］')
cite(t,'lessing-zimmern-bohn-1890',370)
ch('p09',4736,4740,'エリザベス朝の書き手は公開上演で、小道具や舞台上の札や、せりふの描写を手がかりに、想像で舞台を組み立てることに慣れた観客を相手に書いていたので、思いのままに場を替えた。『アントニーとクレオパトラ』第3幕の十三回の転換を思い出してほしい。',['アントニーとクレオパトラ'])
ch('p10',4742,4751,'今日の舞台では、これほどひんぱんに替えることは、三つの理由で望ましくない。多数の装置を作り、色を塗る費用。転換に使う時間が、芝居を演じる時間を大きく減らしかねないこと。そして、ひんぱんな転換が観客の興味の持続をさまたげることだ。巡業公演が増えたことも、場を少なくする理由になった。数が多く手の込んだ装置を運ぶのは、あまりに費用がかかる。それに、写実を徹底したいという関心から、私たちはますます質素な、あるいは荒んだ日々の場面へと向かうようになった。そのような芝居には一つから三つの装置しかいらない。')
ch('p11',4753,4756,'芝居の長さがどうであれ、舞台の装置は一つで足りることもある。たやすいこともあり、少なくとも工夫でできることもある。フォン・ホーフマンスタールの『エレクトラ』がその例だ。ラン・ケネディの五幕物『家の召使い』もそうである。',['エレクトラ','家の召使い'])
t=ch('kennedy-stage',4758,4762,'芝居を通して場は変わらず、教区牧師館の一室である。様式はジェームズ一世時代。オーク材の板張り、梁のあらわな天井、立派な古家具の幾つかが、歴史を感じさせる。それ以外のところには、確かな居心地のよさと洗練、それに飾り気のない優雅さがある。［6］',form='stage_direction')
whole(t,'チャールズ・ラン・ケネディ','Charles Rann Kennedy','『家の召使い』の舞台説明、Harper & Brothers、1908年、13頁。第5章原注[6]。','[6]','［6］')
cite(t,'kennedy-servant-harper-1908',13)
ch('p12',4764,4765,'エルヴューの三幕物『おのれを知れ』も、全編を通して装置が一つの例である［7］。',['おのれを知れ'])
ch('p13',4767,4779,'幕ごとに一組ずつ、あるいはそれ以下の数に舞台装置を抑えるのは、さほどむずかしくない場合も珍しくない。ウィリアム・ヴォーン・ムーディの『大分水界』と、ハウプトマンの『織工』は、各幕で新しい装置を見せる。クライド・フィッチの『真実』では、第1幕と第2幕の装置が同じである。「ウォーダー夫人宅。たいへん魅力的で、申し分なく趣味のよい部屋」。第3幕と第4幕は「ボルティモアのクレスピニー夫人の住居の中にある、ローランド氏の部屋」である。オーガスタス・トマスの『魔の時刻』は、四幕のうち第2幕だけ装置を替える［8］。四幕物や五幕物で、使いうる装置を二つか三つに減らすには、練習が要り、場合によってはなみなみならぬ工夫が要る。現在の実際でもっとも間違いのない原則は、ほんとうに必要なら一幕に一組をあてるが、やむをえない理由がないかぎり、その幕の途中では替えないことである。',['大分水界','織工','真実','ウォーダー夫人宅','クレスピニー夫人','ローランド氏','魔の時刻'])
d['scope']['included'][0]['description_ja']='標題・献辞・著者序文、第1～4章本文と原注全92件、第5章冒頭（幕の分け方・装置転換の原則、電子翻刻4779行）まで初稿収録。'
d['scope']['known_gaps'][0]['description_ja']='第5章の続き（電子翻刻4781行、ドライデン『スペインの修道士』の場面）以降と索引まで未収録。第5章原注[1]～[8]は呼出しを保持し、定義とリンクは章末収録予定。『ジョルジュ公妃』『オベルレ家』『雷雨』のベイカー所収英訳者・利用根拠は調査中。完稿後の全文対照、標題紙の意匠・反復区切り飾り・図案・索引の照合は未実施。'

ranges={}
for s in d['segments']:
 if s['section_id'] =='dt-c05':
  a=s['source_locations'][0]['line_start']; b=s['source_locations'][0]['line_end']
  for i in range(a,b+1):assert i not in ranges; ranges[i]=s['id']
assert not [(i,ls[i-1]) for i in range(4575,4780) if ls[i-1].strip() and i not in ranges]
class Dumper(yaml.SafeDumper):
 def ignore_aliases(self,data):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
def scalar(dr,s):return dr.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s and not any(l.endswith(' ') for l in s.splitlines()) else '"')
Dumper.add_representer(str,scalar)
rv=yaml.dump(d,Dumper=Dumper,allow_unicode=True,sort_keys=False,width=168).encode('utf-8')
assert yaml.safe_load(rv)==d and len(d['segments'])==736
sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')))
from translation_yaml import validate_document
err=validate_document(d,p.parent)
if err:raise ValueError(err)
assert p.read_bytes()==ob
tmp=p.with_suffix('.yaml.new');assert not tmp.exists();tmp.write_bytes(rv);tmp.replace(p)
print('Baker',len(d['segments']),'through line 4779; next 4781',sha256(rv).hexdigest())









