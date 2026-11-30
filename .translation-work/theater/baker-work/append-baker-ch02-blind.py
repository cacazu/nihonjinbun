from pathlib import Path
from hashlib import sha256
import sys,re,yaml
work=Path(__file__).resolve().parent
p=work.parent/'drafts/baker/dramatic-technique-en-ja.yaml'
fixed=(work/'theater-drama-36580.source').read_bytes(); ls=fixed.decode('latin1').splitlines()
ob=p.read_bytes(); assert sha256(ob).hexdigest()=='4ee782fa36e47daf26b38ff66044bea56035c69c5a71524737f29e09e6a50484'
d=yaml.safe_load(ob); assert len(d['segments'])==273 and d['segments'][-1]['id']=='dt-c02-p23'
sid='pg-36580-2011'; sc='dt-c02'
assert next(s for s in d['sources'] if s['id']==sid)['sha256']==sha256(fixed).hexdigest()
ma='https://archive.org/details/playsofmauricema00maet'
d['sources'].append(dict(id='maeterlinck-hovey-blind-us',role='comparison',title='The Plays of Maurice Maeterlinck: The Blind',languages=['en'],url=ma,
 edition='Maurice Maeterlinck、Richard Hovey英訳。シカゴStone & Kimball版。ベイカー原注[13]は1894年・1896年の著作権表示を併記し、比較資料の所蔵書誌は1895年刊本。',
 work_rights=dict(status='public_domain',jurisdiction='日本・米国（採用英訳）',evidence_url='https://openlibrary.org/show-records/ia%3Aplaysofmauricema00maet',note_ja='1890年代の米国刊でホーヴィーの英訳を確認。米国の95年と日本での短期保護・戦時加算を見込んでも満了。'),
 transcription_rights=dict(status='unknown'),description_ja='原注[13]の訳者・版元と一致。引用のテキストはベイカー本文に従う。'))
def sp(t,s):
 a=t.index(s);return dict(start=a,end=a+len(s),exact=s)
def seg(i,a,b,j,form=None,marks=()):
 raw=' '.join(x.strip() for x in ls[a-1:b]); src=raw.replace('_','')
 assert src.strip()
 t=dict(id=i,section_id=sc,kind='paragraph',origin='source',source_text=src,source_languages=['en'],
 source_locations=[dict(source_id=sid,precision='line',line_start=a,line_end=b)],translation_ja=j,translation_status='draft')
 if form:t['source_kind']=form
 if i.startswith('dt-c02-blind-'):t['source_locations'].append(dict(source_id='maeterlinck-hovey-blind-us',precision='work',url=ma))
 for m in re.finditer(r'_([^_]+)_',raw):
  start=len(raw[:m.start()].replace('_','')); end=start+len(m[1])
  t.setdefault('annotations',[]).append(dict(side='source',kind='emphasis',span=dict(start=start,end=end,exact=m[1])))
 for e in marks:t.setdefault('annotations',[]).append(dict(side='translation',kind='emphasis',span=sp(j,e)))
 d['segments'].append(t);return i
qs=[]
def add(a,b,j,form,marks):
 qs.append(seg(f'dt-c02-blind-{len(qs)+1:02d}',a,b,j,form,marks))
def act(a,b,s):add(a,b,s,'stage_direction',(s,))
names=['第一の盲人','第二の盲人','第三の盲人','老いた盲人','ひどく年老いた盲目の女','若い盲目の娘']
def say(a,b,person,s,*em):
 n=names[person-1];add(a,b,n+'　'+s,'dialogue',(n,)+em)
act(1668,1669,'遥か北の古い森。濃い星空の下、永遠を思わせるたたずまいがある。')
act(1671,1681,'夜の深みに、舞台中央に、ひどく年老いた司祭が、大きな黒いマントに包まって座っている。胸と頭は少し上を向き、死んだように動かず、中が空洞の巨大な樫の幹にもたれている。顔は恐ろしく青白く、蝋のような鉛色に固まり、紫の唇がわずかに開いている。言葉を失って見開いた目は、もう永遠のこちらに見えるものを見ていない。はるかな昔からの悲しみと涙で血を流しているかのようだ。おごそかな白髪は、こわばった糸のようなわずかな房となり、うなだれたその顔に垂れかかる。沈んだ森が息をひそめるなか、周りの何よりも明るく、何よりも疲れた顔である。痛々しく痩せた手は、腿の上でこわばったまま組まれている。')
act(1683,1684,'右手には老いた男たちが六人、みな目が見えず、石や切り株や枯れ葉の上に座っている。')
act(1686,1701,'左手では、根こそぎ倒れた木と岩のかけらに隔てられて、やはり目の見えない六人の女が、老いた男たちと向き合って座っている。うち三人は口ごもる声で絶えず祈り、嘆いている。一人はひどく年老いている。五人目は言葉もなく正気を失った様子で、膝に幼い子を抱く。子は眠っている。六人目は不思議なほど若く、見事な髪が全身に降りかかっている。女たちも老いた男たちと同じ、ゆったりした陰気な衣を着ている。たいていはひじを膝につき、両手で顔を覆って待っている。誰も、何の役にも立たない身ぶりはもう忘れたようで、島にくぐもった不安な物音がしても、もはや頭を向けない。墓地を思わせる背の高い木々、イチイ、しだれ柳、イトスギが、彼らにぴたりと影を落とす。夜の闇に、司祭から遠くないところで、丈の高い病的なアスフォデルの花が群れて咲く。葉の闇をあちこちで月の光がひととき破ろうとしているにもかかわらず、あたりには異様な重苦しさがある。')
s='（生まれつき目が見えない。）'; say(1703,1703,1,s+'まだ戻らないのか。',s)
s='（この人も生まれつき目が見えない。）';say(1705,1705,2,s+'起こしたじゃないか。',s)
say(1707,1707,1,'私も眠っていたんだ。')
s='（この人も生まれつき目が見えない。）';say(1709,1709,3,s+'私も眠っていた。',s)
say(1711,1711,1,'まだ来ないのか。')
say(1713,1713,2,'何か近づく音が聞こえる。')
say(1715,1715,3,'養護院に帰る時間だ。')
say(1717,1717,1,'私たちがどこにいるか確かめなくちゃ。')
say(1719,1719,2,'あの人が行ってから寒くなった。')
say(1721,1721,1,'自分たちがどこにいるか確かめなくちゃ！')
say(1723,1723,4,'ここがどこか知っている人はいるか。')
say(1725,1726,5,'ずいぶん長いこと歩きました。養護院からだいぶ遠いはずです。')
say(1728,1728,1,'おや、女たちは向かい側にいるのか。')
say(1730,1730,5,'向かい側に座っています。')
s='（立ち上がり、暗がりを手探りする。）';say(1732,1734,1,'待って、そっちに行く。'+s+'どこだい。何か言ってくれ。どこにいるか聞かせてくれ！',s)
say(1736,1736,5,'ここです。石の上に座っています。')
s='（進み出て、倒れた木と岩につまずく。）';say(1738,1739,1,s+'間に何かある。',s)
say(1741,1741,2,'座ったところから動かないほうがいい。')
say(1743,1743,3,'どこに座っているのか。こっちへ来てくれるか。')
say(1745,1745,5,'怖くて立てません！')
say(1747,1747,3,'あの人はなぜ私たちを引き離したのだろう。')
say(1749,1749,1,'女たちのほうで祈っている声が聞こえる。')
say(1751,1751,2,'そうだ。年寄りの女が三人祈っている。')
say(1753,1753,1,'今は祈るときじゃない！')
say(1755,1755,2,'寝室に戻ったら、いくらでも祈れ！')
act(1757,1757,'（三人の老女は祈り続ける。）')
say(1759,1759,3,'私は誰のそばに座っているか知りたい。')
say(1761,1761,2,'私が隣にいると思う。')
act(1763,1763,'（辺りを手探りする。）')
say(1765,1765,3,'お互いに手が届かないぞ。')
s='（あたりを探る杖が五人目の男に当たり、その男がくぐもったうめき声を上げる。）'
say(1767,1769,1,'それでもそう離れてはいない。'+s+'耳の聞こえない人がそばにいる。',s)
say(1771,1771,2,'誰の声も聞こえない。さっきは六人いた。')
say(1773,1775,1,'数えてみる。女たちにも聞こう。何を頼りにできるか知らなくちゃ。年寄りの女三人がさっきから祈っているが、一緒にいるのか。')
say(1777,1777,5,'私の隣で、岩の上に座っています。')
say(1779,1779,1,'私は枯れ葉の上に座っている。')
say(1781,1781,3,'きれいな盲目の娘はどこにいるのか。')
say(1783,1783,5,'祈っている三人のそばにいます。')
say(1785,1785,2,'正気を失った女と子どもはどこにいるのか。')
say(1787,1787,6,'眠っているわ。起こさないで！')
say(1789,1790,1,'おや！　ずいぶん遠いところにいるんだな。私の正面だと思っていた。')
say(1792,1793,3,'必要なことは、ほとんど分かった。司祭さまが戻るまで、少し話でもしよう。［13］')
d['groups'].append(dict(id='dt-c02-blind-excerpt',kind='quotation',members=[dict(segment_id=x) for x in qs],separator='\n'))
d['scope']['included'][0]['description_ja']=d['scope']['included'][0]['description_ja'].replace('『盲人たち』の導入まで','『盲人たち』の抜粋全体まで')
d['scope']['known_gaps'][0]['description_ja']='第2章の続き（電子翻刻1795行、メーテルリンクの「動かぬ老人」の例と章の結論）から巻末まで未訳。同章原注[1]～[13]は参照番号を保持、定義とリンクは章末で収録する。完稿後の全文見直しは未実施。'
d['provenance']['chapter_2_progress'].update(first_waiting_id='dt-c02-p24',next_source_line=1795,coverage_end_source_line=1793,blind_quote_units=len(qs),blind_comparison=ma)
class Dumper(yaml.SafeDumper):
 def ignore_aliases(self,d):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
def scalar(dr,s):return dr.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s and not any(l.endswith(' ') for l in s.splitlines()) else '"')
Dumper.add_representer(str,scalar)
rv=yaml.dump(d,Dumper=Dumper,allow_unicode=True,sort_keys=False,width=168).encode('utf-8')
assert yaml.safe_load(rv)==d and len(d['segments'])==273+len(qs)
sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')))
from translation_yaml import validate_document
err=validate_document(d,p.parent)
if err:raise ValueError(err)
assert p.read_bytes()==ob
tmp=p.with_suffix('.yaml.new');assert not tmp.exists();tmp.write_bytes(rv);tmp.replace(p)
print('Baker',len(d['segments']),'PG1793 next 1795 end essays',len(qs),sha256(rv).hexdigest())
