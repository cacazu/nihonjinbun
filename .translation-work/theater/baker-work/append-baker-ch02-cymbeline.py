from pathlib import Path
from hashlib import sha256
import sys,re,yaml
work=Path(__file__).resolve().parent
p=work.parent/'drafts/baker/dramatic-technique-en-ja.yaml'
fixed=(work/'theater-drama-36580.source').read_bytes(); ls=fixed.decode('latin1').splitlines()
ob=p.read_bytes(); assert sha256(ob).hexdigest()=='ae8b2229e0487c49d672cd5a2ea4df4d120f2c8a322a42cac011c1e954cb31fa'
d=yaml.safe_load(ob); assert len(d['segments'])==72 and d['segments'][-1]['id']=='dt-c02-p08'
sid='pg-36580-2011'; sc='dt-c02'
assert next(s for s in d['sources'] if s['id']==sid)['sha256']==sha256(fixed).hexdigest()
raw=(work/'secondshepherdsp00chil.txt').read_text(encoding='utf8',errors='replace')
assert re.search(r'While\s+the\s+third\s+lesson\s+is\s+being\s+chanted,\s+let\s+four',raw)
co='https://archive.org/details/secondshepherdsp00chil/page/5/mode/1up'
one=next(x for x in d['sources'] if x['id']=='child-riverside-1910')
one['url']=co
one['description_ja']='米国初版の扉、米国登録資料と原刊5～6頁の本文を確認。ベイカーの引用どおり、舞台指示と唱詞を区別し、原冊注にしかない語句は加えない。'
for x in d['segments']:
 for loc in x['source_locations']:
  if loc['source_id']==one['id']:loc['url']=co
def seg(i,a,b,k,j,subkind=None,j_em=None):
 raw='\n'.join(x.strip() for x in ls[a-1:b]); lines=raw.replace('_','')
 assert lines.strip() and all(l.strip() for l in lines.splitlines())
 if k=='paragraph' or k=='heading':lines=lines.replace('\n',' ')
 t=dict(id=i,section_id=sc,kind=k,origin='source',source_text=lines,source_languages=['en'],
 source_locations=[dict(source_id=sid,precision='line',line_start=a,line_end=b)],translation_ja=j,translation_status='draft')
 if subkind:t['source_kind']=subkind
 for m in re.finditer(r'_([^_]+)_',raw):
  lo=len(raw[:m.start()].replace('_','')); e=m[1]
  t.setdefault('annotations',[]).append(dict(side='source',kind='emphasis',span=dict(start=lo,end=lo+len(e),exact=e)))
 if j_em:
  assert j.count(j_em)==1
  k0=j.index(j_em);t.setdefault('annotations',[]).append(dict(side='translation',kind='emphasis',span=dict(start=k0,end=k0+len(j_em),exact=j_em)))
 d['segments'].append(t);return i
items=[]
def add(a,b,j,kind='verse',sub='dialogue',em=None):
 items.append(seg(f'dt-c02-cymbeline-{len(items)+1:02d}',a,b,kind,j,sub,em))
add(950,950,'第1幕第1場　ブリテン。シンベリン王の宮殿の庭。','paragraph','stage_direction','ブリテン。シンベリン王の宮殿の庭。')
add(952,952,'紳士二人が入る。','paragraph','stage_direction','紳士二人が入る。')
add(954,956,'第一の紳士　会う人会う人、顔をしかめている。\n血の巡りが天の運行に従うように、\n廷臣の顔はいつも王の顔に従う。',em='第一の紳士')
add(958,958,'第二の紳士　だが、何が起きたのだ。',em='第二の紳士')
add(960,966,'第一の紳士　王の娘で国を継ぐ方は、\n王が先ごろめとった寡婦の一人息子にと決められていた。\nところが、身分は低いが立派な紳士に心を決め、\n結婚したのだ。その夫は追放され、姫は閉じ込められた。\n誰も彼も悲しげに見える。もっとも王ご自身は、\n心の底から傷ついておいでだと思う。',em='第一の紳士')
add(968,968,'第二の紳士　本当に悲しんでいるのは、王お一人か。',em='第二の紳士')
add(970,974,'第一の紳士　姫を取り逃がした男もだ。誰よりもその縁組を願った王妃も悲しんでいる。\nだが廷臣は皆、王の顔色に合わせて顔をしかめても、\nしかめずにはいられないその出来事を、心の底では喜んでいる。',em='第一の紳士')
add(976,976,'第二の紳士　それはまた、なぜだ。',em='第二の紳士')
add(978,986,'第一の紳士　姫を取り逃がした男は、悪く言う値打ちもないほどひどい。\n姫を得たほう、つまり姫と結婚し、そのために、\nああ、気の毒に、追放されたあの立派な男のほうは、\n地の果てまで同じような人を捜したところで、\n並べてみればどこかが足りないだろう。\nあれほど美しい外見と、それに見合う中身を\n一緒に授かった男など、ほかにはいまい。',em='第一の紳士')
add(988,988,'第二の紳士　ずいぶん高く買ったものだな。',em='第二の紳士')
add(990,992,'第一の紳士　いや、実際の人柄を越えては申しません。\nその大きさをとても言い尽くせず、むしろ小さく縮めております。',em='第一の紳士')
add(994,994,'第二の紳士　名前と生まれは。',em='第二の紳士')
add(996,1022,'第一の紳士　家の根までたどることはできない。父はシシリアスといった。\nカッシベランとローマ勢を相手に戦い、名を上げた。\n称号を授けたのはテナンティアスだった。立派に仕え、\n誰もが称える手柄を立て、レオナータスの添え名を得た。\nいま話している紳士のほかに二人の息子がいたが、\n当時の戦で二人とも剣を手に死んだ。父はすでに年老い、\n子どもを深く愛していたので、悲しみのあまり世を去った。\n気立てのよい奥方は、その身にこの紳士を宿し、産み落とすと同時に亡くなった。\n王は赤子を引き取り、ポステュマス・レオナータスと名づけ、育て、近侍となさった。\nその時代に学べる学問はみな教えた。与えられるそばから、\n彼は息をするように吸収し、青春のうちに実りを結んだ。\n宮廷では、めったにないことに、誰からもほめられ、誰からも愛された。\n年少者の手本、中年の者には自分を磨くための鏡、\nいかめしい年寄りには、老いぼれを導く子ども。\nいま彼が追放されたもとになった、愛する姫君にとって、\n彼と彼の美徳がどれほど尊かったかは、姫君自身の値打ちが物語る。\n彼女が彼を選んだ事実から、どんな男なのか、本当のところが分かるのだ。',em='第一の紳士')
add(1024,1026,'第二の紳士　あなたの話を聞いただけで、敬意を抱く。\nところで、姫は王のただ一人のお子なのか。',em='第二の紳士')
add(1028,1033,'第一の紳士　ただ一人のお子だ。王には二人の息子がいた。\n聞く値打ちがあるなら耳に留めておいてくれ。\n兄が三つ、弟はまだおくるみに包まれていたころ、子ども部屋からさらわれた。\nいまに至るまで、どこへ行ったか誰にも見当がつかない。',em='第一の紳士')
add(1035,1035,'第二の紳士　どれほど前の話だ。',em='第二の紳士')
add(1037,1037,'第一の紳士　二十年ほど前だ。',em='第一の紳士')
add(1039,1041,'第二の紳士　王の子がそんなふうに連れ去られるとは。\n見張りが手ぬるく、捜すのも遅くて、足取りすらつかめなかったとはな。',em='第二の紳士')
add(1043,1045,'第一の紳士　どんなに奇妙でも、その油断は笑いものになっても仕方がなくても、\n本当のことですよ。',em='第一の紳士')
add(1047,1047,'第二の紳士　あなたのいうことはよく分かりました。',em='第二の紳士')
add(1049,1050,'第一の紳士　話はこれまで。あの紳士と、王妃と姫が来る。\n（二人、退場。）［6］',em='第一の紳士')
d['groups'].append(dict(id='dt-c02-cymbeline-excerpt',kind='quotation',members=[dict(segment_id=x) for x in items],separator='\n'))
seg('dt-c02-p09',1052,1054,'paragraph','ここでシェイクスピアは、事情を説明するだけで興味を引こうとしている。話し手がするのは質問し、答えることだけ。人物の性格はほとんど表れず、感情は事実上ない。この抜粋は、次の抜粋と同じくらい面白いだろうか。')
d['scope']['included'][0]['description_ja']=d['scope']['included'][0]['description_ja'].replace('二つの抜粋の導入まで','『シンベリン』の抜粋全体と第二の抜粋の導入まで')
d['scope']['known_gaps'][0]['description_ja']='第2章の続き（電子翻刻1056行、テニスン『ベケット』の抜粋）から巻末まで未訳。同章原注[1]～[6]は参照番号を保持し、本文とリンクは章末で収録する。完稿後の全文見直しは未実施。'
d['provenance']['chapter_2_progress'].update(first_waiting_id='dt-c02-becket-01',next_source_line=1056,coverage_end_source_line=1054,cymbeline_quote_units=len(items),child_witness=co)
class Dumper(yaml.SafeDumper):
 def ignore_aliases(self,d):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
def scalar(dr,s):return dr.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s and not any(l.endswith(' ') for l in s.splitlines()) else '"')
Dumper.add_representer(str,scalar)
rv=yaml.dump(d,Dumper=Dumper,allow_unicode=True,sort_keys=False,width=168).encode('utf-8')
assert yaml.safe_load(rv)==d and len(d['segments'])==94
sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')))
from translation_yaml import validate_document
err=validate_document(d,p.parent)
if err:raise ValueError(err)
assert p.read_bytes()==ob
tmp=p.with_suffix('.yaml.new');assert not tmp.exists();tmp.write_bytes(rv);tmp.replace(p)
print('Baker',len(d['segments']),'PG 1054, next 1056 Becket',sha256(rv).hexdigest())
