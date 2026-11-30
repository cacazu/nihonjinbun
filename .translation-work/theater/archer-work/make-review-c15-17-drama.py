from pathlib import Path
import re,json,hashlib,yaml
base=Path(__file__).resolve().parent
p=base.parent/'drafts/archer/play-making-en-ja.yaml'
by=p.read_bytes(); sha=lambda x:hashlib.sha256(x).hexdigest()
d=yaml.safe_load(by);pg=(base/'theater-drama-10865.source').read_bytes()
pgsha=sha(pg);assert pgsha=='8885b04b447710403dc53e4b6c7accce05b8270e485e14ddab6b1b420e2f66f8'
frozen='14a3163c1323a0744dc95eff1eae4fceefd1013ddcf7e7770858f5c63fbc9e9a'
ids={s['id']:s for s in d['segments']}; caps={15:[6508,6991],16:[6996,7203],17:[7208,7506]}
ss=[s for s in ids.values() if s['section_id'] in {f'pm-c{x}' for x in caps}]
ls=pg.decode('utf-8-sig').splitlines()
norm=lambda s:' '.join(s.replace('_','').split())
rawprobs=[]
checked=[]
for c,(a,b) in caps.items():
 z=[s for s in ss if s['section_id']==f'pm-c{c}']; coverage=set()
 if sha(by)!=frozen:
  check=(base/f'drama-review-c{c}-pairs.txt').read_text(encoding='utf-8')
  for s in z:
   assert f"{s['source_text']}\n{s['translation_ja']}\n\n" in check, s['id']
 for s in z:
  x=s['source_locations'][0]; a1=x['line_start'];b1=x.get('line_end',a1)
  assert a<=a1<=b1<=b
  assert not set(range(a1,b1+1)) & coverage
  coverage.update(range(a1,b1+1))
  e=norm(' '.join(ls[a1-1:b1])); j=norm(s['source_text'])
  if s['kind']=='note_body':
   e=re.sub(r'^\[Footnote (\d+): ',r'[\1] ',e)
   assert e.endswith(']');e=e[:-1]
  if e!=j:rawprobs.append((s['id'],e,j))
 unused=[i for i in range(a,b+1) if ls[i-1].strip() and i not in coverage]
 assert not unused,unused
 checked.append(dict(chapter=c,units=len(z),source_line_start=a,source_line_end=b))
assert not rawprobs,rawprobs
notes={n['id']:n for n in d['notes']}
refs=[r for r in d['references'] if r['from'].get('segment_id') in {s['id'] for s in ss} and r['kind']=='note']
assert len(refs)==7
for r in refs:
 x=r['from'];s=ids[x['segment_id']];n=notes[r['to']['id']];assert n['origin']=='author'
 assert s['source_text'][x['source_span']['start']:x['source_span']['end']]==s['translation_ja'][x['translation_span']['start']:x['translation_span']['end']]==f"[{n['label']}]"
 assert ids[n['body'][0]['segment_id']]['source_text'].startswith(f"[{n['label']}]")
ed=[]
def suggest(id_, before,after,en,reason,priority='recommended',occurrence=None):
 s=ids[id_]; assert before in s['translation_ja'] and en in s['source_text'],(id_,before,en)
 if occurrence is None:assert s['translation_ja'].count(before)==1,(id_,before)
 row=dict(id=id_,priority=priority,before=before,after=after,source_exact=en,reason_ja=reason)
 if occurrence is not None:row['occurrences']=occurrence
 ed.append(row)
suggest('pm-c15-p001','証明できる可能性とでも呼べるもの以上に','実証できる蓋然性とでも呼べるもの以上に','demonstrable probability','直前の「可能・不可能」と別で、ここで比較しているのは実証／算定できる発生の蓋然性。','important')
suggest('pm-c15-p003','抽象的、具体的に起こる確率の高さではないし、まして記録に残った事実への逐語的忠実ではない。','抽象的であれ具体的であれ蓋然性そのものではなく、まして記録に残った事実に文字どおり忠実であることではない。','not abstract or concrete probability, and still less literal faithfulness to recorded fact','確率が「高い」とは加えない。記録された事実の再現は、引用文の逐語訳の問題ではない。','important')
suggest('pm-c15-p005','かなり大きなありそうになさになる','かなり露骨にありそうもないことになる','a rather gross improbability','現行「ありそうになさ」は誤記。','important')
suggest('pm-c15-p017','『ディック・ホルウォードの出世』を論じた時に挙げた（第十二章）','『ディック・ハルワードの立身』を論じた時に挙げた（原文では第十二章。実際は第十三章）','The Rise of Dick Halward (Chapter XII)','題を第十三章本文の既訳に統一。刊本220頁（n233）の物理紙面もXIIだが、実際の作品論は第十三章186頁（n199）・pm-c13-p029。原文側を修正しない。','essential')
suggest('pm-c15-p018','行方知れずの弟','行方知れずの兄弟','a long-lost brother','アーチャーの論述・原刊220頁とも兄か弟かは限定しない。','important')
suggest('pm-c15-p018','妻も弟も','妻もその兄弟も','either wife or brother','同一人物の年長・年少いずれかを断定しない。')
suggest('pm-c15-p018','妻と弟の両方','妻とその兄弟の両方','both his wife and his brother','同上。')
suggest('pm-c15-p020','実家がないので婚礼の一行は登記所へ行く前に','自分の家がないので婚礼の一行は婚姻登録所へ行く前に',"as she has no home, the bridal party meets at Mr. Cheal's office before proceeding to the registrar's",'no homeは実家とは限らず、registrarは姻戚関係の話なので土地登記と区別。')
suggest('pm-c15-p022','主人公であるその従弟に','主人公であるそのいとこに','his hero (their cousin)','年齢は書かれていない。')
suggest('pm-c16-p003','口さがないが誠実な幽霊','口が軽くはあっても、正直な幽霊','an honest ghost (though indiscreet)','indiscreet は秘密を口外する軽率さで、悪口を言うことではない。')
suggest('pm-c16-p005','いかなる場合なら正当化されるのか','そもそも正当化される場合があるのか','whether a man is ever justified','英文はその可能性自体を問う。現行はあることを前提として場合分けを尋ねる。','important')
suggest('pm-c16-p006','物事を捉える知力や性格を描き出す力では、二人の作家は比較にならない。','物事を捉える知力や人物を描き出す力では、フェイガン氏はベネット氏の比ではない。','there could be no comparison between the two writers','直後に「それでも」構成上フェイガン作が上と対比し、さらに粗い色彩と言うので、比較の方向を示す。')
suggest('pm-c17-p002','できるだけ長く観客につかませないよう組んだ','できるだけ長く観客に真相を知らせないよう組み立てた','with a view to keeping the audience in the dark as long as possible','「つかませない」の対象を明示。')
suggest('pm-c17-p009','幕が下りるまで秘密を守って','芝居全体を通して秘密を伏せ','to keep a secret throughout a play','throughoutは幕の区切りではなく全編。')
suggest('pm-c17-p011','沈んだ厳しさでその愛嬌をはねつける','沈んだ厳しい態度で彼女の誘惑をはねつける','resists her blandishments with melancholy austerity','blandishmentsは意図的な誘惑／口説き。明くる場面では同じ勧誘に抗しきれなかったと反転する。','important')
suggest('pm-c17-p013','長さも注意も十分にとっておく','いつまで伏せるかを慎重に計っている','long enough and carefully enough','「秘密を伏せる」の掛かり先を読みやすくする。')
suggest('pm-c17-p019','それを裏切るのは作者自身の危険を冒してでしかできない。','裏切れば作者自身がそのつけを払うことになる。','only at the author\'s peril','危険自体を冒すという重複を解き、帰結を明示。')
urls={220:'https://archive.org/details/cu31924026078448/page/n233/mode/1up',186:'https://archive.org/details/cu31924026078448/page/n199/mode/1up'}
links=[]
def link(id_,src,ja,goal,why,paper=None,status='recommended'):
 assert src in ids[id_]['source_text'] and goal in ids,(id_,src,goal)
 links.append(dict(from_segment_id=id_,source_exact=src,translation_exact=ja,to_segment_id=goal,reason_ja=why,status=status,**({'evidence_urls':paper} if paper else {})))
link('pm-c15-p011','In a previous chapter I have sketched','先の章で','pm-c10-p007','同作の第一幕を実際に紹介した段落。')
link('pm-c15-p017','Chapter XII','第十三章','pm-c13-p029','原文はXII、リンクは実際に記述のあるXIIIへ。',list(urls.values()),'important')
link('pm-c17-p002','Chapter IX','第九章','pm-c09-p006','観客の一回性と内容の事前知識についての該当議論。')
link('pm-c17-p012','Chapter XIV','第十四章','pm-c14-heading','「急転」を論じる章。')
link('pm-c17-n02-body','Chapter X','第十章','pm-c10-p008','エッゲ『牧歌』の該当議論。')
report=dict(draft_sha256_reviewed=frozen,current_draft_sha256_at_report=sha(by),pg_sha256=pgsha,number_reviewed=len(ss),chapters=checked,pg_coverage='68単位相当非空全行、一致。7脚注ラッパーをPG表記 [Footnote N: …] -> [N] … に規格化。',verified_author_note_ids=[r['to']['id'] for r in refs],source_witnesses=dict(dick_halward_as_printed=urls[220],dick_halward_actual_mention=urls[186]),edits=ed,cross_reference_recommendations=links,canonical_draft_edited=False)
out=base/'review-c15-17.json'
out.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
assert json.loads(out.read_text(encoding='utf8'))==report
print(len(ss),len(refs),len(ed),len(links),sha(out.read_bytes()))
