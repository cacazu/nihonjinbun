from pathlib import Path
from hashlib import sha256
import sys,re,yaml
work=Path(__file__).resolve().parent
p=work.parent/'drafts/baker/dramatic-technique-en-ja.yaml'
fixed=(work/'theater-drama-36580.source').read_bytes(); ls=fixed.decode('latin1').splitlines()
ob=p.read_bytes(); assert sha256(ob).hexdigest()=='e07e7b401abd75d6c29fb3ccb90d726b2bcc50eb6e26dfb382f43fcc9812d758'
d=yaml.safe_load(ob); assert len(d['segments'])==44
sid='pg-36580-2011'; sc='dt-c02'
assert next(s for s in d['sources'] if s['id']==sid)['sha256']==sha256(fixed).hexdigest()
d['sections'].append(dict(id=sc,parent_id=None,kind='chapter',origin='source',heading_segment_ids=['dt-c02-number','dt-c02-heading']))
child='https://cdigital.cabu.uanl.mx/fl/32/1020124296/1020124296_001.pdf'
cce='https://upload.wikimedia.org/wikipedia/commons/6/6e/CatalogueofCopyrightsLibraryofCongress1910.pdf'
d['sources'].append(dict(id='child-riverside-1910',role='comparison',title="The Second Shepherds’ Play, Everyman, and Other Early Plays",languages=['en'],url=child,edition='Clarence Griffin Child編・英訳、The Riverside Literature Series、Houghton Mifflin、ボストンほか、1910年。ベイカー第2章原注[1]が原刊5～6頁を明記。',
 work_rights=dict(status='public_domain',jurisdiction='日本・米国',evidence_url=cce,note_ja='米国著作権登録台帳1910年項目4094・登録A265868。米国初刊から95年と日本の戦時加算を最大側で考慮しても満了。'),
 transcription_rights=dict(status='unknown'),description_ja='米国原冊の刊記と登録資料を確認。舞台指示と唱詞の訳出はベイカー本文が引く英訳を底本とする。'))
def span(t,s):
 assert t.count(s)==1
 a=t.index(s);return dict(start=a,end=a+len(s),exact=s)
def seg(i,a,b,k,j, quote_form=None, marks=()):
 lines=[x.strip() for x in ls[a-1:b]]
 raw=('\n' if k=='verse' else ' ').join(lines)
 src=raw.replace('_','')
 assert src.strip()
 t=dict(id=i,section_id=sc,kind=k,origin='source',source_text=src,source_languages=['en'],
 source_locations=[dict(source_id=sid,precision='line',line_start=a,line_end=b)],translation_ja=j,translation_status='draft')
 if quote_form:
  t.update(source_kind=quote_form)
  t['source_locations'].append(dict(source_id='child-riverside-1910',precision='page',printed_page='5',printed_page_end='6',url=child))
 if quote_form=='stage_direction':
  assert raw.startswith('_') and '_' in raw[1:]
  part=raw.split('_',2)[1]
  t['annotations']=[dict(side='source',kind='emphasis',span=span(src,part)),dict(side='translation',kind='emphasis',span=span(j,j))]
 else:
  for e,v in marks:
   t.setdefault('annotations',[]).extend([dict(side='source',kind='emphasis',span=span(src,e)),dict(side='translation',kind='emphasis',span=span(j,v))])
 d['segments'].append(t);return i
seg('dt-c02-number',709,709,'heading','第2章')
seg('dt-c02-heading',711,711,'heading','劇の必須要素：行動と感情')
seg('dt-c02-p01',714,729,'paragraph','すべての劇作家に共通する目標は何か。二つある。第一に、できるだけ早く観客の注意を引きつけること。第二に、最後の幕が下りるまで関心を保ち、できれば高めていくことだ。どの劇作家にも時間の制約があるからこそ、すぐに注意を引きつける必要がある。劇作家には、無駄にできる時間はない。では、どうやって注意を引くのか。芝居の中で行われることによってか。人物の描き方によってか。登場人物が語る言葉によってか。それとも、そのうち二つ以上を組み合わせるのか。近ごろは、行われること、つまり行動と、人物描写と、せりふのうち、どれが観客をもっとも引きつけるかがよく議論される。優れた芝居にもっとも欠かせないのは、どれだろうか。どこを見ても、演劇が始まりの時期にもっとも頼りにしたのは行動だと、歴史が疑いなく示している。現存するイングランド最古の演劇の例は、967年ごろのものだ。演劇の始まりには、行動、人物描写、せりふがどのような関係にあったかが、よく分かる。以下では斜体が行動を立体がせりふを示す。')
quote=[]
def add(a,b,act,ja):
 ident=f'dt-c02-child-{len(quote)+1:02d}'
 quote.append(seg(ident,a,b,'paragraph' if act else 'verse',ja,'stage_direction' if act else 'dialogue'))
add(731,743,True,'第三の朗読が歌われるあいだ、四人の修道士に祭服を着けさせる。そのうち一人は白衣を着て、何かしようとするかのように入り、目立たぬよう墓のある場所へ近づき、棕櫚の枝を手に持って静かに座る。第三の応唱が歌われるあいだに、ほかの三人を近づかせる。三人とも同じように祭礼用のマントを着て、香を入れた香炉を手に持つ。何かを探す人のようにためらいがちな足取りで、墓のある場所の前まで来る。こうするのは、墓に座っている天使と、香料を持ってイエスの遺体に塗りに来た女たちを表すためである。座っている者は、三人が探し物をするようにそぞろ歩きながら近づくのを見たら、ほどよく声を張り、節をつけて歌い始める。')
add(745,745,False,'キリストの民よ、墓に誰を探しているのか。')
add(747,747,True,'この歌の終わりを待ち、三人は声をそろえて答える。')
add(749,749,False,'天にある方よ、磔にされたナザレのイエスを。')
add(751,751,True,'すると座っている者は、こう歌う。')
add(753,754,False,'その方はここにはいない。予告されたとおり、よみがえられた。\n行って、死者の中からよみがえられたと告げなさい。')
add(756,757,True,'この命が告げられたら、三人は聖歌隊のほうを向き、こう歌う。')
add(759,759,False,'ハレルヤ、主はよみがえられた。')
add(761,762,True,'これを歌い終えたら、座っている者はそのまま、三人を呼び戻すように交唱を歌う。')
add(764,765,False,'来て、主が横たわった場所を見よ。\nハレルヤ、ハレルヤ。')
add(767,773,True,'そう言ってから、座っていた者は立ち上がって覆いを持ち上げる。十字架はなく、それを包んでいた布だけが置かれた場所を三人に見せる。三人はこれを見たら、その墓の中に持ってきた香炉を置き、布を取り上げて聖職者の前に掲げる。主はよみがえり、もうこの布に包まれていないことを証しするように、次の交唱を歌う。')
add(775,776,False,'主は墓からよみがえられた。\nわたしたちのために磔にされた方が。')
add(778,780,True,'そして三人は布を祭壇に置く。交唱が終わると、修道院長は、われらの王が死に打ち勝ってよみがえられた勝利を三人とともに喜び、賛歌を歌い始める。')
add(782,782,False,'主よ、わたしたちはあなたをたたえます。')
add(784,785,True,'この歌が始まると、すべての鐘が一斉に鳴らされる。それがやんだら、司祭は次の句を唱える。')
add(787,787,False,'キリストよ、あなたの復活において。')
add(789,789,True,'ここで止め、司祭はこう唱えて朝課を始める。')
add(791,791,False,'主よ、急いでお助けください。［1］')
d['groups']=[dict(id='dt-c02-child-quem-quaeritis',kind='quotation',members=[dict(segment_id=x) for x in quote],separator='\n')]
seg('dt-c02-p02',793,799,'paragraph','見てのとおり、この小さな芝居では、何かをまねて動くための指示が全体の四分の三を占め、せりふは四分の一である。伴う音楽にかすかな示唆がありえたことを除けば、人物描写はまったくない。イングランドの演劇の歴史を見ると、行動で生まれる面白さがすでにしっかりと根づいたあと、もう一つの面白さとして人物描写が姿を現した。せりふそれ自体の価値が認められたのは、さらにあとである。')
d['scope']['included'][0]['description_ja']=d['scope']['included'][0]['description_ja'].replace('第1章本文19段落・原注4件の全体まで','第2章冒頭と聖墓の礼拝劇の例、直後の解説まで（第1章本文19段落・原注4件は全体）')
d['scope']['known_gaps'][0]['description_ja']='第2章の続き（電子翻刻801行、欧州大陸とギリシャ劇の比較）から巻末まで未訳。同章の原注[1]の番号・典拠は保持し、正式なリンクは章末の原注収録時に追加する。完稿後の全文見直しは未実施。'
d['provenance']['chapter_2_progress']=dict(first_waiting_id='dt-c02-p03',next_source_line=801,coverage_end_source_line=799,inserted_early_play_units=len(quote),chapter_note_1_source_lines=[1991,1992])
class Dumper(yaml.SafeDumper):
 def ignore_aliases(self,d):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
def scalar(dr,s):return dr.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s and not any(l.endswith(' ') for l in s.splitlines()) else '"')
Dumper.add_representer(str,scalar)
rv=yaml.dump(d,Dumper=Dumper,allow_unicode=True,sort_keys=False,width=168).encode('utf-8')
assert yaml.safe_load(rv)==d and len(d['segments'])==66
sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')))
from translation_yaml import validate_document
err=validate_document(d,p.parent)
if err:raise ValueError(err)
assert p.read_bytes()==ob
tmp=p.with_suffix('.yaml.new');assert not tmp.exists();tmp.write_bytes(rv);tmp.replace(p)
print('Baker',len(d['segments']),'chapter 2 opener + complete example: line 799; next 801',sha256(rv).hexdigest())
