from pathlib import Path
from hashlib import sha256
import sys,yaml,re
work=Path(__file__).resolve().parent
p=work.parent/'drafts/baker/dramatic-technique-en-ja.yaml'
fixed=(work/'theater-drama-36580.source').read_bytes()
ob=p.read_bytes(); assert sha256(ob).hexdigest()=='b4ff0481b75e19afa61a74ba7a4e51e18a404387741a816246c71bc7c620ad58'
d=yaml.safe_load(ob); assert len(d['segments'])==26 and d['segments'][-1]['id']=='dt-c01-p06'
sid='pg-36580-2011'
assert next(s for s in d['sources'] if s['id']==sid)['sha256']==sha256(fixed).hexdigest()
lines=fixed.decode('latin1').splitlines()
pinero='https://archive.org/details/robertlouissteve00pine_0'
d['sources'].append(dict(id='pinero-chiswick-1903',role='comparison',title='Robert Louis Stevenson: The Dramatist',languages=['en'],url=pinero,edition='Arthur Wing Pinero。1903年、ロンドン、Chiswick Press。第1章原注[1]が原刊7頁を典拠として示す。',
 work_rights=dict(status='public_domain',jurisdiction='日本・英国・米国',evidence_url='https://www.loc.gov/pictures/item/2014637207/marc/',note_ja='1903年刊。米国の刊行後期間は経過し、1934年没の著者につき英国70年と日本の保護期間・戦時加算を考慮しても満了。'),
 transcription_rights=dict(status='unknown'),description_ja='ベイカーによる引用の照合用。引用の底本は1919年版ベイカー本文。'))
def span(x,t):
 assert x.count(t)==1,(t,x)
 start=x.index(t)
 return dict(start=start,end=start+len(t),exact=t)
def seg(n,a,b,ja):
 assert lines[a-2].strip()==lines[b].strip()==''
 source=' '.join(t.strip() for t in lines[a-1:b])
 assert source.strip()
 assert not re.search(r'_[^_]+_',source),(n,'Handle emphasis')
 t=dict(id=f'dt-c01-p{n:02d}',section_id='dt-c01',kind='paragraph',origin='source',source_text=source,source_languages=['en'],
    source_locations=[dict(source_id=sid,precision='line',line_start=a,line_end=b)],
    translation_ja=ja,translation_status='draft')
 d['segments'].append(t)
 return t
q='舞台で成功を収めるには、たゆまぬ勉強と、たいていは長い実践とによって、その感覚を上演に通じる才能に育てなくてはならない。上演に通じる才能とは、せりふを通じて登場人物にただ物語を語らせるだけでなく、ふつうの舞台上演の制約のなかで、劇場の大きな役割であるあの独特の感動をできるかぎり引き出すよう、語りの形と順序を巧みに組み立てる力である。'
t=seg(7,384,397,'小説家と劇作家が、物語、登場人物、せりふという共通の要素から出発することは否めない。自分の物語や登場人物に、ほかの人の心を動かしうるところを見つける力も、どちらにも共通する。いわゆる「劇的感覚」である。「'+q+'」［1］。小説家と読者の関係と、劇作家と観客の関係には根本的な違いがあり、なぜ二つの芸術が別のものでなければならないかは、その違いを見れば分かる。')
qt=t['source_text'].split(' is "',1)[1].split('"[1]',1)[0]
assert qt.startswith('to achieve success on the stage') and qt.endswith('great function of the theatre.')
t['attributions']=[dict(voice='quoted_person',name_ja='アーサー・ウィング・ピネロ',name_original='Arthur Wing Pinero',
 source_span=span(t['source_text'],qt),translation_span=span(t['translation_ja'],q),evidence_ja='原注[1]（電子翻刻696～697行）。アーサー・ウィング・ピネロ『劇作家ロバート・ルイス・スティーヴンソン』、Chiswick Press、1903年、原刊7頁。')]
t['source_locations'].append(dict(source_id='pinero-chiswick-1903',precision='page',printed_page='7',url=pinero))
seg(8,399,409,'小説家と劇作家では、使える長さがまず違う。これが二つの技法を分ける第一の条件である。三幕の戯曲を、ふつうのタイプ用紙で一幕四十枚とすると、実際に演じるのにおよそ百五十分、つまり二時間半かかる。幕間の時間を見込めば、台本はもう少し短くしたほうがよいだろう。小説は二百五十頁から六百頁にもなる。これほど長さが違えば、材料の扱い方が違うのは当然である。小説家と同じ効果を狙うなら、劇作家はもっと簡潔に書かなくてはならない。そのためには、望む効果をできるだけ早く上げられるよう、材料を巧みに選び取る必要がある。')
seg(9,411,423,'小説なら、一度に読んでも、好きなように六回に分けてもよい。気が向けば立ち止まって読んだばかりのところを考えたり、読み返したりもできる。劇場の芝居は、初めから終わりまで一度に見なくてはならない。聞きながら前に戻ったり、立ち止まって考えたりはできない。芝居は幕の終わりまで着実に進んでいくからだ。戯曲が小説よりもすばやく効果を上げなければならない理由が、ここにもある。その速さが必要なため、小説よりもはっきりと強く働きかける方法をとらねばならない。つまり芝居は小説よりはるかに速く進みながら、どの瞬間をとっても、小説以上に分かりやすくなくてはならない。劇作家が見せるものに選んだ材料は、小説家の場合よりも即座に効くものである必要がある。小説家が何度も打ってもたらす効果を、劇作家は力強い一打で出さなければならないからだ。')
seg(10,425,442,'たいていの小説では、読者は、いわば付き添いを得て進む。作者が案内役である。芝居では、劇作家に案内してもらうことはできず、自分の足で進まなければならない。小説家は描写し、語り、分析し、事情や登場人物について自分の意見を述べる。小説家が作品の中に自分を現すことを、私たちはむしろ当然と思っている。他方、シェイクスピアやモリエールのような大劇作家は、自分を芝居の中でほとんど見せない。その点で及ばないドライデン、ジョンソン、チャップマンなどのほうが、登場人物に代弁させて自分をありありと見せてしまう。独白や傍白がほとんど用いられなくなったいまでは、小説家と比べて劇作家は、表現の自由を大きく制約されるように一見思える。自分の言葉で描写し、語り、分析し、意見を述べることはできない。せいぜい、せりふを言う登場人物にふさわしいという比較的まれな場合に、それができるだけだ。劇作家が頼りとするのは、実在の人物であれ架空の人物であれ、その人物にふさわしく、人物像を浮かび上がらせる行動である。これほど大きな違いが技法を左右しないはずはない。だから小説は作者の個性があからさまに出てもよく、実際によく出るが、最高の戯曲に作者の個性は前面に出ない。')
seg(11,444,460,'上演の場となる劇場も、小説家にはないやり方を劇作家に求める。劇場や舞台がどれほど小さくても、読者と本の間のような親密さは得られない。本はふつう一人で、あるいはわずかな人に読み聞かせる。たいていは、屋内か戸外か、一人か、周りに人がいるかなど、読む条件を選べる。劇場では客席の広さによって百人から二千人が、照明、温度、空気の具合が決まったなかで、同じ芝居を観る。多くの観客は舞台から離れている。しかも公演中、舞台は幕が下りるたびに何度も見えなくなる。小説は目を通じて知性と感情に訴える。舞台は目と耳の両方に訴える。小説なら欠かせない多くの描写も、舞台装置や照明、衣装があれば要らないことがある。人の声には、印刷されたページだけではたいていできないほど、想像力をかき立てる力がある。こうした条件が違えば、同じ材料をどう見せるかもおのずと違ってくる。')
d['scope']['included'][0]['description_ja']=d['scope']['included'][0]['description_ja'].replace('冒頭6段落','冒頭11段落')
d['scope']['known_gaps'][0]['description_ja']='第1章第12段落（電子翻刻462行、演じて見せる芝居の具体性と、レッシング『ハンブルク演劇論』の例）から巻末まで未訳。原注[1]は引用と典拠を記録済みで、章末の注定義との接続は同章完稿時に実施。完稿後の全文見直しは未実施。'
d['provenance']['chapter_1_progress']=dict(first_waiting_id='dt-c01-p12',next_source_line=462,chapter_note_1_lines=[696,697],coverage_end_source_line=460,rights_pending_for_note_2='古いBohn版の英訳者・初出照合を行う。')
class Dumper(yaml.SafeDumper):
 def ignore_aliases(self,d):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
def scalar(dr,s):return dr.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s and not any(l.endswith(' ') for l in s.splitlines()) else '"')
Dumper.add_representer(str,scalar)
rv=yaml.dump(d,Dumper=Dumper,allow_unicode=True,sort_keys=False,width=168).encode('utf-8')
assert yaml.safe_load(rv)==d and len(d['segments'])==31
sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')))
from translation_yaml import validate_document
err=validate_document(d,p.parent)
if err:raise ValueError(err)
assert p.read_bytes()==ob
tmp=p.with_suffix('.yaml.new');assert not tmp.exists();tmp.write_bytes(rv);tmp.replace(p)
print('Baker',len(d['segments']),'dt-c01-p11 ends at 460; next 462',sha256(rv).hexdigest())
