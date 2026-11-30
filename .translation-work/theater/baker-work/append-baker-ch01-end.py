from pathlib import Path
from hashlib import sha256
import sys,yaml,re
work=Path(__file__).resolve().parent
p=work.parent/'drafts/baker/dramatic-technique-en-ja.yaml'
fixed=(work/'theater-drama-36580.source').read_bytes()
ob=p.read_bytes(); assert sha256(ob).hexdigest()=='10f04e6446416aaf2b38c6c58f2a8d1adf75dd3f81332dc7d036fbba2286127b'
d=yaml.safe_load(ob); assert len(d['segments'])==36 and d['segments'][-1]['id']=='dt-c01-p16'
sid='pg-36580-2011'
assert next(s for s in d['sources'] if s['id']==sid)['sha256']==sha256(fixed).hexdigest()
lines=fixed.decode('latin1').splitlines()
knob='https://tile.loc.gov/storage-services/service/gdc/gdcfindingaidpdfs/mu017012/mu017012.pdf'
d['provenance']['chapter_1_knoblock']=dict(bibliographic_authority=knob,description_ja='ベイカー本文の Edward Knobloch は、米国議会図書館で Edward Knoblock（1874–1945）として記録される『キスメット』の著者。これと同一人物にあて、本文の底本表記は変えない。書簡を英語本文に含む1919年米国刊を現存する公表根拠とする。')
def span(x,t):
 assert x.count(t)==1,(t,x)
 start=x.index(t)
 return dict(start=start,end=start+len(t),exact=t)
def seg(ident,a,b,ja,paired=(),sec='dt-c01',kind='paragraph'):
 raw=' '.join(t.strip() for t in lines[a-1:b]); source=raw.replace('_','')
 assert source.strip()
 markup=re.findall(r'_([^_]+)_',raw)
 assert [s for s,_ in paired]==markup,(ident,markup)
 t=dict(id=ident,section_id=sec,kind=kind,origin='source',source_text=source,source_languages=['en'],
    source_locations=[dict(source_id=sid,precision='line',line_start=a,line_end=b)],
    translation_ja=ja,translation_status='draft')
 if paired:
  t['annotations']=[dict(kind='emphasis',side=side,span=loc) for e,j in paired for lo in [len(raw.split('_'+e+'_',1)[0].replace('_',''))] for side,loc in [('source',dict(start=lo,end=lo+len(e),exact=e)),('translation',span(ja,j))]]
 d['segments'].append(t)
 return t
def att(t,e,j,n,en,ev,voice='quoted_person'):
 r=dict(voice=voice,name_ja=n,name_original=en,source_span=span(t['source_text'],e),translation_span=span(t['translation_ja'],j),evidence_ja=ev)
 if en is None:r.pop('name_original')
 t.setdefault('attributions',[]).append(r)
q='小説を脚色してほしいと頼まれたときは、自分では読まず、人に読んでもらって、どんな話か聞くのがとても役に立つと分かりました。すると詰め物がたちまち落ちて、小説の生きて動く部分、いわば動詞が前に出てきます。小説の話を誰かが百語ほどで語れないなら、そこに芝居になるものはないことが多いのです。私がハミルトンの芝居を書くなら、百科事典の記事を調べ、次に場面の筋立てを作り、それから詳しい伝記を読みます。知りすぎると邪魔になります。短編のほうが長編小説より芝居にしやすいのは、まさにそのためです。シェイクスピアが芝居に選んだ物語など、事実上あらすじです。自分の想像力を刺激してくれさえすれば、それ以上のものは望みませんでした。そこに彼自身の魔法が加わったのです。小説の話を人から聞いたら、場面の筋立てを作り、それから小説を読んでください。直すところはごくわずかで、多少筆を足すだけです。'
t=seg('dt-c01-p17',614,642,'このように、どの角度から見ても、小説家の偉大な芸術と劇作家の同じく偉大な芸術は、別のものである。そうと認めない軽率さが、成功した小説家を劇作で何度も大失敗に導いた。評判の小説のとりわけ人気のあるところを舞台にそのまま載せようとしたため、原作者も脚色家も驚くような失敗になった例は多い。この事情を見事に言い表したのが、『キスメット』の作者エドワード・ノブロックの手紙である。「'+q+'」この提案に従い、脚色家がまず小説の物語だけを場面の筋立てにし、その中に舞台の必要にぴたりとはまるところだけを小説から移し、最後に一部分しか使えないところは原作者の助けを借りて書き直し、まったく新しいところも原作者とともに書けば、長く上演される脚色の割合はずいぶん増えるだろう。',[('Kismet','キスメット')])
eq=t['source_text'].split(' "I have found ',1)[1].split('" If,',1)[0]
att(t,'I have found '+eq,q,'エドワード・ノブロック','Edward Knoblock', 'ベイカーが引用する書簡。底本の著者名は Edward Knobloch。米国議会図書館の人名典拠では Edward Knoblock（1874–1945）。')
seg('dt-c01-p18',644,654,'こうして、小説家と劇作家が物語、人物描写、せりふという共通の要素を扱うのは確かだが、仕事をする条件が違うので、物語の語り方も、人物の描き方も、せりふも違ってくる。芝居がより速く、凝縮され、生々しいこと、作者個人の色を前面に出さないこと、共同作業であること、個人よりも集団に訴えること。こうした違いから、戯曲と小説を分ける根本の技法が生まれる。その技法はどの時代の劇作家にも共通する。劇作家の芸術は、だから小説家の芸術ではない。何世紀にもわたり、二つを区別してきたのは、まったく違った技法である。')
q1='小説を長年書いて、評判ならいくらか得ましたが、お金にはほとんどなりませんでした。ところが今、若い俳優の手を借りて小説の一つを舞台向けに直すと、このいかがわしい芸術のおかげで、たちまち自動車が買えるほどになりました。'
q2='いいえ、アーヴィングのためにも、悪魔のためにも、芝居など書きません。芝居が要求する、現実を偽る仕事ほど報われないものはないと、お分かりになりませんか。私は長年それをやってきましたが、何一つ得るところはありませんでした。'
q3='現代の劇作家の芸術は、偉大で魅力的で、しかもきわめて難しい。その芸術とは、舞台が間違いなく求めている人生の凝縮を、現実を偽らずに成し遂げることにほかならない。'
t=seg('dt-c01-p19',656,691,'とはいえ、こう反論する人もいるだろう。「ここまでに述べた芝居と小説の違いを見れば、芝居には人生をありのままに描く余地がないと分かる。劇作とは、真実を伝える芸術ではなく、偽る芸術ではないか」。あるフランスの現役の小説家はかつてこう言った。「'+q1+'」ロバート・ルイス・スティーヴンソンは晩年、シドニー・コルヴィン氏にこう書いた。「'+q2+'」［3］。二人の演劇批判に難があるのは、舞台で人生を描くなら、人生を都合よく形づくり、ねじ曲げ、こじつけなければならないと考えていた点だ。あらゆる造形芸術と同様、演劇も取捨選択と凝縮を基にすることは事実だ。しかし十九世紀半ばの劇作家のように、舞台の窮屈な条件を変えられないものとして受け入れ、そこに人生を合わせなければならないとは、もはや考えない。今日の私たちは、当然ながら、舞台は形を変えられるものと見る。現にある舞台が、人生を正しく描く妨げになるなら、困るのは舞台のほうである。舞台を譲らせなくてはならない。作者、演出家、舞台美術家、舞台機構の技術者が知恵を絞り、作者の見た人生を描けるように舞台を整えるのである。劇作家の合言葉は、もう長いあいだ、「人生を舞台に合わせよう」ではない。「舞台の側にどれだけ代償がかかろうと、想像力や機械の工夫がどれだけ求められようと、人生を十分に、ありのままに描けるよう舞台のほうを合わせよう」である。劇作家の芸術は幻想の芸術にも写実の芸術にもなれる。だが、それをほかの芸術と取り違えず、正しく理解し、一見不可解な仕組みを苦労して飲み込んだ人には、とうてい偽りの芸術にはなりえない。それどころか、姉妹であるあらゆる芸術の力を借り、見事に協力させて、人の集まりをほかのどんな芸術よりも動かす芸術である。アーサー・ピネロ卿の言葉を借りれば、「'+q3+'」［4］。',[('falsification','偽る仕事')])
att(t,'I have written'+t['source_text'].split('"I have written',1)[1].split('." Robert',1)[0]+'.',q1,'フランスの小説家（ベイカーは名を挙げない）',None,'ベイカー本文で「あるフランスの現役の小説家」。')
att(t,'No, I will not'+t['source_text'].split('"No, I will not',1)[1].split('"[3]',1)[0],q2,'ロバート・ルイス・スティーヴンソン','Robert Louis Stevenson','シドニー・コルヴィン宛書簡。原注[3]によればピネロの講演小冊子30頁経由。')
att(t,'The art--the'+t['source_text'].split('"The art--the',1)[1].split('"[4]',1)[0],q3,'アーサー・ウィング・ピネロ','Arthur Wing Pinero','原注[4]は原注[3]と同じ典拠を示す。両引用とも1903年ロンドン刊ピネロの講演小冊子30頁。')
sec='dt-c01-notes'
d['sections'].append(dict(id=sec,parent_id='dt-c01',kind='section',origin='source',heading_segment_ids=['dt-c01-notes-heading']))
seg('dt-c01-notes-heading',694,694,'原注',sec=sec,kind='heading')
d['notes']=[];d['references']=[]
smap={s['id']:s for s in d['segments']}
for n,a,b,j,author,sc in [
 (1,696,697,'アーサー・ピネロ卿『劇作家ロバート・ルイス・スティーヴンソン』7頁。チズウィック・プレス、ロンドン。','dt-c01-p07','pinero-chiswick-1903'),
 (2,699,699,'レッシング『ハンブルク演劇論』329～330頁。ボーン版。','dt-c01-p12','lessing-zimmern-bohn-1890'),
 (3,701,702,'アーサー・ピネロ卿『劇作家ロバート・ルイス・スティーヴンソン』30頁。チズウィック・プレス、ロンドン。','dt-c01-p19','pinero-chiswick-1903'),
 (4,704,704,'同書。','dt-c01-p19','pinero-chiswick-1903'),
 ]:
 if n in (1,3): em=[("Robert Louis Stevenson: The Dramatist" if n==1 else "Robert Louis Stevenson: the Dramatist","劇作家ロバート・ルイス・スティーヴンソン")]
 elif n==2: em=[("Hamburg Dramaturgy","ハンブルク演劇論")]
 else:em=[("Idem.","同書。")]
 body=seg(f'dt-c01-note-{n}-text',a,b,j,em,sec=sec,kind='note_body')
 bn=f'dt-c01-note-{n}'
 reference_source=next(s for s in d['sources'] if s['id']==sc)
 loc={'source_id':sc,'precision':'page','printed_page':('7' if n==1 else '329' if n==2 else '30'),'url':reference_source['url']}
 if n==2:loc['printed_page_end']='330'
 d['notes'].append(dict(id=bn,origin='author',form='footnote',label=str(n),body=[dict(segment_id=body['id'])],source_locations=body['source_locations']+[loc]))
 target=smap[author]
 fr=dict(segment_id=author,source_span=span(target['source_text'],f'[{n}]'),translation_span=span(target['translation_ja'],f'［{n}］'))
 d['references'].append({'id':f'dt-c01-ref-{n}','kind':'note','origin':'source','from':fr,'to':dict(type='note',id=bn),'status':'verified'})
d['scope']['included'][0]['description_ja']=d['scope']['included'][0]['description_ja'].replace('第1章冒頭16段落まで','第1章本文19段落・原注4件の全体まで')
d['scope']['known_gaps'][0]['description_ja']='第2章「劇の必須要素：行動と感情」（電子翻刻709行）から巻末まで未訳。第1章原注4件は定義と呼出しを接続済み。完稿後の全文見直しは未実施。'
d['provenance']['chapter_1_progress']=dict(first_waiting_id='dt-c02-number',next_source_line=709,chapter_note_lines_resolved=[696,697,699,701,702,704],coverage_end_source_line=704,chapter1_notes_complete=True)
class Dumper(yaml.SafeDumper):
 def ignore_aliases(self,d):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
def scalar(dr,s):return dr.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s and not any(l.endswith(' ') for l in s.splitlines()) else '"')
Dumper.add_representer(str,scalar)
rv=yaml.dump(d,Dumper=Dumper,allow_unicode=True,sort_keys=False,width=168).encode('utf-8')
assert yaml.safe_load(rv)==d and len(d['segments'])==44
sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')))
from translation_yaml import validate_document
err=validate_document(d,p.parent)
if err:raise ValueError(err)
assert p.read_bytes()==ob
tmp=p.with_suffix('.yaml.new');assert not tmp.exists();tmp.write_bytes(rv);tmp.replace(p)
print('Baker',len(d['segments']),'chapter 1 with notes complete to line 704; next 709',sha256(rv).hexdigest())
