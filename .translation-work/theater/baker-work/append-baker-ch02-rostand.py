from pathlib import Path
from hashlib import sha256
import sys,re,yaml
work=Path(__file__).resolve().parent
p=work.parent/'drafts/baker/dramatic-technique-en-ja.yaml'
fixed=(work/'theater-drama-36580.source').read_bytes(); ls=fixed.decode('latin1').splitlines()
ob=p.read_bytes(); assert sha256(ob).hexdigest()=='fc1925f69bb8b3b9b7d204c23e8b5889aa706559fc7b4f0999a0696538e37dc4'
d=yaml.safe_load(ob); assert len(d['segments'])==257 and d['segments'][-1]['id']=='dt-c02-p20'
sid='pg-36580-2011'; sc='dt-c02'
assert next(s for s in d['sources'] if s['id']==sid)['sha256']==sha256(fixed).hexdigest()
rost='https://archive.org/details/romancerscomedyi00rost'
d['sources'].append(dict(id='rostand-hendee-romancers-1898',role='comparison',title='The Romancers: A Comedy in Three Acts',languages=['en'],url=rost,
 edition='Edmond Rostand、Mary Hendee英訳。Doubleday & McClure Co.、ニューヨーク、1898年。原注[12]の版元・英訳者と同じ。',
 work_rights=dict(status='public_domain',jurisdiction='日本・米国',evidence_url='https://upload.wikimedia.org/wikipedia/commons/8/87/The_romancers%3B_a_comedy_in_three_acts_%28IA_romancerscomedyi00rost%29.pdf',note_ja='ニューヨーク1898年刊の米国英訳。米国刊行後95年と日本の短期保護・戦時加算を最大側で考慮しても満了。原作者は1918年没。'),
 transcription_rights=dict(status='unknown'),description_ja='原注[12]の典拠。引用のテキストはベイカー本文。戯曲内にさらにシェイクスピアを読む箇所がある。'))
def sp(t,s):
 a=t.index(s); return dict(start=a,end=a+len(s),exact=s)
def seg(i,a,b,k,j,form=None,marks=()):
 raw=('\n' if k=='verse' else ' ').join(x.strip() for x in ls[a-1:b]); src=raw.replace('_','')
 assert src.strip()
 t=dict(id=i,section_id=sc,kind=k,origin='source',source_text=src,source_languages=['en'],
 source_locations=[dict(source_id=sid,precision='line',line_start=a,line_end=b)],translation_ja=j,translation_status='draft')
 if form:t['source_kind']=form
 if i.startswith('dt-c02-rostand-'):t['source_locations'].append(dict(source_id='rostand-hendee-romancers-1898',precision='work',url=rost))
 for m in re.finditer(r'_([^_]+)_',raw):
  start=len(raw[:m.start()].replace('_','')); end=start+len(m[1])
  t.setdefault('annotations',[]).append(dict(side='source',kind='emphasis',span=dict(start=start,end=end,exact=m[1])))
 for e in marks:t.setdefault('annotations',[]).append(dict(side='translation',kind='emphasis',span=sp(j,e)))
 d['segments'].append(t);return i
seg('dt-c02-p21',1593,1602,'paragraph','実際、いつの時代にも偉大な演劇は、またここ二十年ほどの演劇の大半も、行動それ自体を見せるためというより、観客に同情や反感を起こさせるような心のありさまを表すために、行動を使う。ひと言でいえば、はっきりした心の動きは、身体の行動と同じくらい劇的になりうる。ハムレットは暖炉のそばに静かに座ったまま「生きるべきか、死ぬべきか」の独白を語ってもよい。私たちはすでに彼について知っていることと、せりふが新たに明かすこととから、その苦しみに深く同情する。ロスタンの『ロマネスク』の最初の数頁で、ペルシネがシルヴェットに『ロミオとジュリエット』を読み聞かせるときも、身体はほとんど動かない。それでも二人が夢中になって喜ぶさまは、私たちにも面白く、楽しい。',marks=('ロミオとジュリエット','ロマネスク'))
xs=[]
def add(a,b,k,j,form,marks=()):
 xs.append(seg(f'dt-c02-rostand-{len(xs)+1:02d}',a,b,k,j,form,marks))
add(1604,1604,'paragraph','第1幕','stage_heading')
s='苔が生え、豊かなつる草の垂れる古い塀が舞台を二つに分けている。右はベルガマンの庭園の一隅、左はパスキノの庭園の一隅。塀を挟み、両側に一つずつ腰掛けがある。'
add(1606,1609,'paragraph',s,'stage_direction',(s,))
s='シルヴェット、ペルシネ。幕が上がると、ペルシネは塀の上に腰かけ、膝の本をシルヴェットに読んで聞かせている。シルヴェットは父の庭園の腰掛けに立ち、塀にひじをつき、両手であごを支え、聞き入っている。'
add(1611,1614,'paragraph','第1場　'+s,'stage_heading',(s,))
add(1616,1616,'paragraph','シルヴェット　まあ、ペルシネさん、なんて美しいの！','dialogue',('シルヴェット',))
add(1618,1624,'verse','ペルシネ　でしょう。ロミオの返事を聞いてごらん！（読む。）\n「あれは朝の使いのひばりだ。\n夜鳴きうぐいすではない。いとしい人よ、あの東を見て。\n群雲のほころびを、嫉妬深い光の筋が縫っている。\n夜のろうそくは燃え尽き、陽気な昼が\n霧のかかる山々の頂で爪先立ちをしている。\nもう行かなければ……」','dialogue',('ペルシネ','（読む。）'))
add(1626,1626,'paragraph','シルヴェット　（はっとして、そわそわと。）しっ！','dialogue',('シルヴェット','（はっとして、そわそわと。）'))
add(1628,1630,'paragraph','ペルシネ　（しばらく聞き耳を立ててから。）誰もいないよ。だからお嬢さん、枝の上のおびえた小鳥みたいな顔をしないで。かすかな物音にも、すぐに羽を広げて逃げそうだ。あの永遠の恋人たちの話を聞いてごらん。','dialogue',('ペルシネ','（しばらく聞き耳を立ててから。）'))
add(1632,1634,'verse','彼女　「あの光は朝の光じゃない。私には分かります。\nお日さまが吐き出した流れ星か何かです。\n今夜、あなたの道を照らす松明になってくれるように。」','nested_quote',('彼女',))
add(1636,1643,'verse','彼　「捕まってもいい、殺されてもいい。\nきみがそう望むなら、それでいい。\nあそこが白いのも朝の目ではないと言おう。\n月の女神シンシアの額が淡く映っただけだ。\n頭上はるかな空の丸天井を打つあの声も、\nいや、あれはひばりではない。\n僕は出ていくよりとどまっていたい。\n死よ、さあ来い。歓迎する。ジュリエットの望みだから。」','nested_quote',('彼',))
add(1645,1646,'paragraph','シルヴェット　ああ、いや！　そんなことを言わせないで。言ったら、泣いちゃう。','dialogue',('シルヴェット',))
add(1648,1649,'paragraph','ペルシネ　じゃあ、明日まで本を閉じておこう。きみの望みどおり、かわいいロミオを生かしておこう。','dialogue',('ペルシネ',))
s='（本を閉じ、あたりを見回す。）'
add(1651,1651,'paragraph',s,'stage_direction',(s,))
add(1653,1654,'paragraph','なんてすてきなところだろう！　偉大なウィリアムの詩に聞きほれて、うっとりするために作られたようなところじゃないか。［12］','dialogue')
d['groups'].append(dict(id='dt-c02-rostand-excerpt',kind='quotation',members=[dict(segment_id=x) for x in xs],separator='\n'))
seg('dt-c02-p22',1656,1658,'paragraph','ここにはたいへんな動きがある。ただし身体の行動ではなく、心の行動だ。望みどおりに私たちの感情を動かすには、人物がうまく描けていることと、ふさわしい言葉が選ばれていることが欠かせない。')
seg('dt-c02-p23',1660,1666,'paragraph','メーテルリンクの『盲人たち』の最初の場面も見てみよう。案内役に森の中で置き去りにされた目の見えない人々は、戸惑い、おびえ、動く勇気さえほとんど出ない。それでも、身ぶりはごくわずかなのに、うまく描かれた人々の姿と、私たちの感情を起こし、高めるように選び配された言葉によって、彼らのうろたえ、疑い、恐れが残らず明瞭に伝わる。',marks=('盲人たち',))
d['scope']['included'][0]['description_ja']=d['scope']['included'][0]['description_ja'].replace('デュマ／マーロウの二抜粋と解説まで','デュマ／マーロウ／ロスタンの抜粋と解説、『盲人たち』の導入まで')
d['scope']['known_gaps'][0]['description_ja']='第2章の続き（電子翻刻1668行、メーテルリンク『盲人たち』の抜粋）から巻末まで未訳。同章原注[1]～[12]は参照番号を保持、定義とリンクは章末で収録する。完稿後の全文見直しは未実施。'
d['provenance']['chapter_2_progress'].update(first_waiting_id='dt-c02-blind-01',next_source_line=1668,coverage_end_source_line=1666,rostand_quote_units=len(xs),rostand_comparison=rost)
class Dumper(yaml.SafeDumper):
 def ignore_aliases(self,d):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
def scalar(dr,s):return dr.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s and not any(l.endswith(' ') for l in s.splitlines()) else '"')
Dumper.add_representer(str,scalar)
rv=yaml.dump(d,Dumper=Dumper,allow_unicode=True,sort_keys=False,width=168).encode('utf-8')
assert yaml.safe_load(rv)==d and len(d['segments'])==260+len(xs)
sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')))
from translation_yaml import validate_document
err=validate_document(d,p.parent)
if err:raise ValueError(err)
assert p.read_bytes()==ob
tmp=p.with_suffix('.yaml.new');assert not tmp.exists();tmp.write_bytes(rv);tmp.replace(p)
print('Baker',len(d['segments']),'PG1666 next 1668 The Blind',len(xs),sha256(rv).hexdigest())
