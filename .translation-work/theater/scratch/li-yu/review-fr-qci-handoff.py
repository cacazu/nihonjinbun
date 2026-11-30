from pathlib import Path
import hashlib,json,yaml,re
W=Path('.')
p=W/'review-fr-qci-latest.yaml'
sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha(p.read_bytes())=='84fd0c6aa35e5a37dcd8af2d5fb6ff76f182e6eda97027684539739051502e6f'
d=yaml.safe_load(p.read_bytes())
s={v['id']:v for v in d['segments']}
raw=(W/'25471-0.txt').read_bytes()
assert sha(raw)==d['sources'][0]['sha256']
lines=raw.decode('utf-8-sig').splitlines()
clean=lambda x: re.sub(r'\s+','',x)
for i in range(1,104):
 sid=f's{i:04}'
 if i in (17,18):continue
 u=s[sid]; loc=u['source_locations'][0]
 assert clean(u['source_text'])==clean('\n'.join(lines[loc['line_start']-1:loc['line_end']])),sid
start=s['s0017']['source_locations'][0]['line_start']
end=s['s0018']['source_locations'][0]['line_end']
parts=clean(''.join(s[i]['source_text'] for i in ('s0017','s0017a','s0018'))).split('〔略〕')
span=clean('\n'.join(lines[start-1:end]))
assert len(parts)==2 and span.startswith(parts[0]) and span.endswith(parts[1]) and len(span)>sum(map(len,parts))
v1='https://www.shidianguji.com/zh/book/CADAL02097225/chapter/1laxxdd3b2y3t'
v2='https://www.shidianguji.com/zh/book/CADAL02097225/chapter/1laxxdfg7lanq'
v3='https://www.shidianguji.com/zh/book/CADAL02097225/chapter/1laxxdhw67lt0'
alt3='https://www.shidianguji.com/zh/book/NGJ892411999028376148605/chapter/1lqa2mbaiocom'
menc='https://www.shidianguji.com/zh/book/SBCK012/chapter/SBCK012_7'
q=[]
def replace(id,source,old,new,why,refs=None):
 u=s[id]; assert u['source_text'].count(source)==1,(id,source)
 assert u['translation_ja'].count(old)==1,(id,old)
 x=dict(id=id,kind='replace_translation',source_exact=source,old=old,new=new,reason_ja=why)
 if refs:x['evidence_urls']=refs
 q.append(x)
def note(id,source,content,refs=None,variant=None,ja=None,anchor_id=None):
 u=s[id]; assert u['source_text'].count(source)==1,(id,source)
 x=dict(id=id,kind=('cross_reference' if anchor_id else 'add_comparison_note'),source_exact=source,reason_ja=content)
 if variant:x['comparison_reading']=variant
 if refs:x['evidence_urls']=refs
 if ja:
  assert u['translation_ja'].count(ja)==1,(id,ja)
  x['translation_exact']=ja
 if anchor_id:
  assert anchor_id in s
  x['target_segment_id']=anchor_id
 q.append(x)
replace('s0007','徉狂自肆','正気を装わぬまま筆墨の林で好き放題に振る舞わせておくだろうか','狂気を装って筆墨の林で好き放題に振る舞わせておくだろうか','徉狂は狂気を装うこと。')
note('s0007','造物且诛子夺之不暇','PGの「诛子」はCADAL巻一の検索可能な翻刻「誅之」と異なる。後者は現行訳（話者を罰する）を支持。PG原文まで無注で揃えず異同を記録。',[v1],'造物且誅之奪之不暇','造物は私を罰し、恵みを取り上げるのに忙しかったはずだ')
note('s0009','夫子之许婚','PGは夫子。CADAL卷一は夫人で、結婚を許す崔鶯鶯の母を指す現行訳「奥方」の根拠。',[v1],'夫人之許婚','奥方が娘との結婚を許すこと')
replace('s0009','拐儿之骗财匿书','かたりが金を詐取し手紙を隠すこと','かたり役の拐児が金をだまし取り、手紙を隠すこと','拐児は戯曲中の役名（詐欺を働く人物）。他の役名と同様に本文で判別できるように。',[v1])
replace('s0017a','坐视其死而莫之救者','目の前で人が死んでも救えなかった例まである。','その人が死ぬのをただ見ていて、誰も助けようとしなかった例まである。','原文は救助不能を断定せず、死を座視して誰も救わなかった。既存の限定省略箇所とは別箇所であり、省略の内容・範囲は維持。')
replace('s0024','明放着白日青天，猛教人抓不到梦魂前','青空にお日さまがこんなにはっきり見えているのに、夢のあの人は急につかまえられない','青空にお日さまがこんなにはっきり見えているのに、夢でたどったところにはどうしても手が届かない','夢魂前の「前」は夢のさなか・場所の表現。捕まえる対象を固有の「あの人」に限定しない。')
note('s0024','《珍崇》','作中の場題は『診祟』。PGでは珍崇だが、現行訳が正規の場題を採る理由を記載。',['https://www.shidianguji.com/zh/book/CADAL02111050/chapter/1lctga4gkeadc'],'診祟','『診祟』の歌には')
replace('s0033','先破后承','まず題を見開き、次に受け','まず破題で題意を示し、次の承題でそれを受け','破は科挙文（八股文）の破題、承は承題。s0090に明記される訳語と整合。',[v2])
for a,b,c in [
 ('此宫调之不能尽合也','これでは宮調がまるごと合わない。','これでは宮調をすべて合わせられない。'),
 ('此字格之不能尽符也','これでは字と句の型がまるごと合わない。','これでは字と句の型をすべて合わせられない。'),
 ('此声音之不能尽叶也','これでは音声もとうてい合わないのだ。','これでは音声もすべてを調和させることはできない。'),
]:replace('s0034',a,b,c,'不能尽は完全に適合させられない、という部分不一致。全面不一致としない。')
replace('s0035','辟异端者，非分异端','異端を退けるのは異端を争いの種にするためではない。','異端を退けるのは異端そのものが憎いからではない。','CADAL巻二「非讎異端」。直前の鄭声・直後の南西廂の架橋となる三重の並行。PG「非分」を底本欄に保持するなら比較を添える。',[v2])
replace('s0035','非分《南西厢》','それと争うためではない。','『南西廂記』そのものが憎いからではない。','CADAL巻二「非讎南西廂」。',[v2])
note('s0035','欲睹崔引旧事','PGの引はCADAL巻二で張。現行訳「崔鶯鶯たち」は成立するが、崔鶯鶯・張君瑞を併記すると役が明確。',[v2],'欲睹崔、張舊事','崔鶯鶯たちの昔の物語')
note('s0036','兹已附入四卷之末','本の内部参照。李漁の補作が実際に収録される「『琵琶記』「夫を捜す」改作台本」の見出しに結ぶ。訳文に訳者追加の説明を混入しない。',None,None,'それを第四巻の末尾に入れた','s0118')
note('s0038','支思、刘微、鱼模','PGはどういうわけか「刘微」だが『中原音韻』の韻目は齊微。現訳「斉微」は変えず出典・異同を付す。',['https://ctext.org/wiki.pl?chapter=863527&if=gb'],'支思、齊微、魚模','支思、斉微、魚模')
replace('s0045','“扌昝”字、“搀”字、“覃”字、《赞”字、“馅”字、“蘸”字、“风彡”字','「扌昝」「搀」、火偏や肉月を含む二つの難字、「馅」「蘸」「风彡」のような字','「扌昝」「攙」「燂」「臢」「餡」「蘸」「颩」のような字','韻脚の具体例を本来の字で読めるようにする。CADAL巻二電子翻刻に残り6字がこの形。第1字のみCADALオンライン翻刻は揟、PGの偏旁指定と一致しないため原稿側は保留。紙面で第1字を再確認できるまで推定を書かない。',[v2])
replace('s0047','露春纤','春のような細い指がのぞく','ほっそりした指がのぞく','春纖は婦人のほっそりした指をいう慣用語。春のような、を補わない。',['https://pedia.cloud.edu.tw/Entry/Detail?title=%E6%98%A5%E7%BA%96'])
replace('s0049','效纪纲奔走之力','決まりごとを整え、走り回る力を捧げた','下働きの者として奔走した','紀綱はここでは僕役。「詞奴」という自称と「奔走」が手がかり。')
replace('s0055','“葫芦提”三字','「ひょうたんのように中が分からぬこと」の三字','「葫蘆提（うやむや）」の三字','元の劇でも使う慣用語。三字と言うので表記を示し、瓢箪の意味から創作しない。',['https://dict.revised.moe.edu.tw/dictView.jsp?ID=82853&la=0&powerMode=0'])
note('s0073','自反而缩，虽褐宽博，吾不惴焉','PGとCADAL卷三、別木版本の李漁の引文はすべて「自反而縮」とするが、『孟子』公孫丑上の原典は「自反而不縮」。日本語は『孟子』に従って不を補読している。無注で意味を逆転させず、読者向けに原典と引用の違いを明記。',[v3,alt3,menc],'自反而不縮，雖褐寬博，吾不惴焉','わが身を省みて筋が通っていないなら')
note('s0081','惟《远魂》一种','CADAL巻三は還魂。PGの远魂は同段落中2度の还魂と異なるが、『四夢』の一作をいう同じ題名なので現訳は適切。',[v3],'惟還魂一種','『還魂記』の一作だけ')
note('s0085','必亲听人口一寸寿当百岁之说','CADAL巻三は人中（鼻と上唇の間）。現訳は正しく前後とも人中の意味。PGの「人口」に底本異同を付す。',[v3],'必親聽人中一寸壽當百歲之説','鼻の下が一寸なら百歳とその耳で聞いた')
replace('s0090','始为必售之技','初めて必ず売れるわざになる。','それでこそ、まず採ってもらえる腕と言える。','試官による答案の採否の場面。售は答案が認められるたとえで、実際の売買ではない。')
replace('s0093','此折之一折一词','この場の一曲と詞は','この場の引子と詞は','CADAL巻三「此折之一引一詞」。直前で引子を定義済みであり、技法上の区別を保つ。PG原文と比較異同を付す。',[v3])
replace('s0093','不知不作之为愈也','作らない方がまだよいとは分かっていないのだ。','それなら、書かない方がまだましだ。','CADAL巻三「不如不作之爲愈也」。次の反論につながる作者の断定として訳し、誰が「分かっていない」のかという余計な主体を作らない。',[v3])
note('s0097','宜热忌热','PGは熱が重複。CADAL巻三「宜熱忌冷」。現訳の根拠として併記。',[v3],'宜熱忌冷','人の関心が熱くなるのがよく、冷えるのを嫌う')
out=W/'review-fr-qci-corrections-s0001-s0103.json'
old_d=yaml.safe_load((W/'../../drafts/li-yu/xianqing-ouji-zh-ja.yaml').read_bytes())
old_s={r['id']:r for r in old_d['segments']}
for i in range(1,104):
 sid=f's{i:04}'
 assert all(old_s[sid][f]==s[sid][f] for f in ('translation_ja','source_text'))
assert all(old_s['s0017a'][f]==s['s0017a'][f] for f in ('translation_ja','source_text'))
with out.open('x',encoding='utf-8', newline='\n') as f:
 json.dump(dict(reviewed_ids='s0001–s0103 plus s0017a',n_reviewed=104,review_copy_sha256=sha(p.read_bytes()),pg_sha256=sha(raw),changes=q),f,ensure_ascii=False,indent=2)
 f.write('\n')
print(len(q),len({x['id'] for x in q}),sha(out.read_bytes()),len(out.read_bytes()))
