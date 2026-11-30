from pathlib import Path
from hashlib import sha256
import sys,re,yaml
work=Path(__file__).resolve().parent
p=work.parent/'drafts/baker/dramatic-technique-en-ja.yaml'
fixed=(work/'theater-drama-36580.source').read_bytes(); ls=fixed.decode('latin1').splitlines()
ob=p.read_bytes(); assert sha256(ob).hexdigest()=='03879f6cef64ffb8016ba5eae70b5c8790452b06dd60492b04b061fcf7f29d83'
d=yaml.safe_load(ob); assert len(d['segments'])==125 and d['segments'][-1]['id']=='dt-c02-p11'
sid='pg-36580-2011'; sc='dt-c02'
assert next(s for s in d['sources'] if s['id']==sid)['sha256']==sha256(fixed).hexdigest()
witness='https://archive.org/details/macaireamelodram00steviala'
d['sources'].append(dict(id='stevenson-henley-macaire-1895',role='comparison',title='Macaire: A Melodramatic Farce',languages=['en'],url=witness,edition='Robert Louis Stevenson／William Ernest Henley共作。Stone and Kimball、シカゴ刊、1895年。',
 work_rights=dict(status='public_domain',jurisdiction='日本・英国・米国',evidence_url=witness,note_ja='1895年米国刊。共作者のスティーヴンソンは1894年没、ヘンリーは1903年没。刊行後期間・死後保護期間とも経過。'),
 transcription_rights=dict(status='unknown'),description_ja='第2章原注[8]の著作権表示・共作者・刊年と一致する原冊。ベイカーが引く脚本本文を訳す。'))
def sp(t,s):
 a=t.index(s); return dict(start=a,end=a+len(s),exact=s)
def seg(i,a,b,k,j,form=None,marked=()):
 raw=('\n' if k=='verse' else ' ').join(x.strip() for x in ls[a-1:b])
 src=raw.replace('_',''); assert src.strip()
 t=dict(id=i,section_id=sc,kind=k,origin='source',source_text=src,source_languages=['en'],
 source_locations=[dict(source_id=sid,precision='line',line_start=a,line_end=b)],translation_ja=j,translation_status='draft')
 if form:
  t['source_kind']=form
  if i.startswith('dt-c02-macaire-'):
   t['source_locations'].append(dict(source_id='stevenson-henley-macaire-1895',precision='work',url=witness))
 for m in re.finditer(r'_([^_]+)_',raw):
  start=len(raw[:m.start()].replace('_','')); end=start+len(m[1])
  t.setdefault('annotations',[]).append(dict(side='source',kind='emphasis',span=dict(start=start,end=end,exact=m[1])))
 for e in marked:
  t.setdefault('annotations',[]).append(dict(side='translation',kind='emphasis',span=sp(j,e)))
 d['segments'].append(t)
 return i
ad=[
 '名高いフィル・シェリダンの騎行に劣らず、',
 '芝居がかって手際よく、胸躍り、目を奪い、衝撃的。',
]
seg('dt-c02-race-ad-01',1148,1149,'verse','\n'.join(ad),'advertisement')
ad2=['夕映えの地に広がる、壮麗で、壮大な景色。','野ばらが咲く荒野での恋の語らい。','荒々しい辺境の暮らし、その光と影。','孔子もくすりと笑う中国喜劇。','牧場と競馬場をありありと再現。','人命を救う、馬の英雄。','美しい馬が、凶悪な獣のたくらみをくじく。','歓喜と悲嘆と罪が織りなす光景。','麻薬もダイナマイトも悪魔じみた裏切りも、みな振り切る。','にわか豪雨さながら、山場が次々に襲ってくる。']
seg('dt-c02-race-ad-02',1151,1160,'verse','\n'.join(ad2),'advertisement')
d['groups'].append(dict(id='dt-c02-race-advertisement',kind='quotation',members=[dict(segment_id=f'dt-c02-race-ad-{i:02d}') for i in [1,2]],separator='\n'))
seg('dt-c02-p12',1162,1166,'paragraph','芝居によっては、せわしなさと目まぐるしい動きだけにほとんどすべてを頼り、その動きの大半は筋にまったく必要ない。近年のミュージカル喜劇の多くに、たっぷりとその実例が見られる。こんなふうに、なくてもよいが手っ取り早く効く動きを、スティーヴンソンは『マケール』のト書きで繰り返し茶化した。',marked=('マケール',))
ix=[]
def add(a,b,j,k='paragraph',form='dialogue',e=()):
 ix.append(seg(f'dt-c02-macaire-{len(ix)+1:02d}',a,b,k,j,form,e))
add(1168,1168,'第1幕第1場',form='stage_heading')
s='アリーヌと女中たち。そこへヴァイオリン弾きたちが来る。そのあとデュモンとシャルルが来る。幕が上がると、ヴァイオリンの音が近づいてくる。アリーヌと宿屋の女中たちは食卓の支度をしているが、舞台中央左の戸口まで踊って、ヴァイオリン弾きたちを出迎える。弾き手たちも自分たちの曲に合わせて踊りながら入ってくる。曲は「婚礼に急げ」。ヴァイオリン弾きたちは弾きながら、舞台右奥の出入口を通って家の中へ退場する。アリーヌと女中たちは踊って食卓へ戻り、支度を続ける。'
add(1170,1176,s,form='stage_direction',e=(s,))
add(1178,1182,'アリーヌ　まあ、あたしならヴァイオリンがいいわ。ヴァイオリンに婚礼のごちそう。心がくすぐったくなって、足が勝手に駆け落ちするくらいだもの。仕事が増えたって平気よ。そこに楽しみさえあればね。そこのお皿、重ねたまま取ってちょうだい。マルメロは花嫁さんの前。公証人さんのグラスにはナデシコを一本挿して。あの人が口説いている娘はこの花なんだから。',e=('アリーヌ',))
add(1184,1185,'デュモン　（シャルルと入る。）よくやった、みんな、よくやった。シャルル、あと十分もすれば、この食卓を囲むみんなが幸せそうに笑うぞ！',e=('デュモン','（シャルルと入る。）'))
add(1187,1187,'第2幕第2場',form='stage_heading')
s='そこへ、公証人を除くさきほどの一同が来る。外ではヴァイオリン弾きたちが物悲しい曲を弾いている。曲は「ああ、いったいどうしたの」。一行は曲の拍子に合わせて入る。'
add(1189,1191,s,form='stage_direction',e=(s,))
add(1193,1197,'（同時に）\nマケール　やあ、皆さん、どうしました。\nアリーヌ　結婚式はお流れよ、お流れ！\nゴリオ　できんと言っただろう。やっぱりできん！','verse','simultaneous_dialogue',('（同時に）','マケール','アリーヌ','ゴリオ'))
add(1199,1203,'（同時に）\nデュモン　おやおや、なんてことだ。\nエルネスティーヌ　結婚させてくれないの。\nシャルル　妻もなし、父もなし、何もかもなしだ。','verse','simultaneous_dialogue',('（同時に）','デュモン','エルネスティーヌ','シャルル'))
add(1205,1206,'助任司祭　結局、ここにいない友人の公証人が、最悪の場合と見込んだとおりになりましたな。',e=('助任司祭',))
add(1208,1208,'マケール　どうやら、この身分を明かすしかないようですな。［8］',e=('マケール',))
d['groups'].append(dict(id='dt-c02-macaire-excerpt',kind='quotation',members=[dict(segment_id=x) for x in ix],separator='\n'))
seg('dt-c02-p13',1210,1228,'paragraph','身体の動きそれ自体がこれほどよく劇的になるのなら、身体の動きはすべて劇的なのだろうか。つまり、見ている人にいつも感情を起こさせるのか。そうではない。興味を引き起こせなければ、何の役にも立たない。動きそれ自体によって、あるいは劇作家の見せ方によって、見ている人の感情を動かす必要がある。けばけばしく着飾り、左右にお辞儀しながら通りを歩く「気のふれたメアリ」を見た少年は、どこが面白いのか分からないかもしれない。それより、その様子を見てからかい、あざけるほうがありそうだ。だが、居合わせた人が、メアリが若いころに遭い、心の均衡を失うことになった悲劇を少年に話すと、まっとうな感情のある子なら、態度が変わり始める。口にしかけた悪口を引っ込めるかもしれない。その女の乱れた心のうちに何が起きているかを余さず知らせると、ただの興味は、おそらく同情に変わる。行動の前にも行動とともにも示される人物描写が、そこに関わる人物への同情や反感を生む。その同情や反感が、今度はただの興味を、もっとも切実な感情の反応に変える。身体の行動は間違いなく演劇の土台である。だが行動を説明し、その意味を示す人物描写が現れるまでは、粗っぽいメロドラマや粗っぽい茶番劇より高い形は生まれようがない。')
d['scope']['included'][0]['description_ja']=d['scope']['included'][0]['description_ja'].replace('メロドラマの導入まで','メロドラマ宣伝と『マケール』の抜粋、人物描写への接続まで')
d['scope']['known_gaps'][0]['description_ja']='第2章の続き（電子翻刻1230行、T・W・ロバートソン『家庭』二つの抜粋の導入）から巻末まで未訳。同章原注[1]～[8]は参照番号を保持し、本文とリンクは章末で収録する。完稿後の全文見直しは未実施。'
d['provenance']['chapter_2_progress'].update(first_waiting_id='dt-c02-p14',next_source_line=1230,coverage_end_source_line=1228,macaire_quote_units=len(ix),macaire_comparison=witness)
class Dumper(yaml.SafeDumper):
 def ignore_aliases(self,d):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
def scalar(dr,s):return dr.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s and not any(l.endswith(' ') for l in s.splitlines()) else '"')
Dumper.add_representer(str,scalar)
rv=yaml.dump(d,Dumper=Dumper,allow_unicode=True,sort_keys=False,width=168).encode('utf-8')
assert yaml.safe_load(rv)==d and len(d['segments'])==139
sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')))
from translation_yaml import validate_document
err=validate_document(d,p.parent)
if err:raise ValueError(err)
assert p.read_bytes()==ob
tmp=p.with_suffix('.yaml.new');assert not tmp.exists();tmp.write_bytes(rv);tmp.replace(p)
print('Baker',len(d['segments']),'PG 1228 next 1230 Home',sha256(rv).hexdigest())
