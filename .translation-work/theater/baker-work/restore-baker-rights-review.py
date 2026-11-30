
from pathlib import Path
from hashlib import sha256
from collections import defaultdict, Counter
from itertools import groupby
import re,sys,json,yaml
w=Path(__file__).resolve().parent
q=lambda n:json.loads((w/n).read_text(encoding='utf8'))
p=w.parent/'drafts/baker/dramatic-technique-en-ja.yaml'
ob=p.read_bytes();old=sha256(ob).hexdigest()
assert old=='52ec3bc4b6f11e79480bb738dce48d17ad0c486d50af9d999792d14b26d67a0c'
d=yaml.safe_load(ob); by={s['id']:s for s in d['segments']}
reviews=[];missing=[];changed=[]
sid='pg-36580-2011';bid='houghton-mifflin-1919';hid='pg-36580-html'
fp='https://archive.org/details/dramatictechniqu00bake/page/'
jlaw='https://laws.e-gov.go.jp/law/345AC0000000048'
cright='https://www.bunka.go.jp/seisaku/chosakuken/hokaisei/kantaiheiyo_chosakuken/1411890.html'
uslaw='https://www.copyright.gov/circs/circ15a.pdf'
ref_index=defaultdict(list); group_index=defaultdict(list)
for r in d['references']:ref_index[r['from']['segment_id']].append(r['from'])
for g in d['groups']:
 for m in g['members']:group_index[m['segment_id']].append(m)
def span(t,n,start=0):
 a=t.index(n,start);return dict(start=a,end=a+len(n),exact=n)
def editspan(i,f,x,y,change_n=None):
 z=by.get(i)
 if not z or z[f] is None or x not in z[f]:
  missing.append((i,f,x[:150]));return
 s=z[f];where=[m.start() for m in re.finditer(re.escape(x),s)]
 if change_n is not None: where=where[change_n:change_n+1]
 if len(where)>1 and change_n is None:
  missing.append((i,f,'multi: '+x[:145]));return
 for a in where:
  b=a+len(x);o=s[:a]+y+s[b:];delta=len(y)-len(x)
  side='source' if f=='source_text' else 'translation'; sk=side+'_span'
  def adjust(sp):
   u,v=sp['start'],sp['end'];assert s[u:v]==sp['exact'],(i,sk,u,v)
   ui=u+delta if u>=b else u if u<a else a
   vi=v+delta if v>=b else v if v<=a else a+len(y)
   if ui==vi:return False
   sp.update(start=ui,end=vi,exact=o[ui:vi]);return True
  for k in ('attributions','source_alignment','issues'):
   if k in z:z[k]=[a for a in z[k] if sk not in a or adjust(a[sk])]
  if 'annotations' in z:z['annotations']=[a for a in z['annotations'] if a['side']!=side or adjust(a['span'])]
  for a1 in ref_index[i]+group_index[i]:
   if sk in a1 and not adjust(a1[sk]):a1.pop(sk)
  z[f]=o;changed.append(i)
def booksrc(pg):return dict(source_id=bid,precision='page',printed_page=str(pg),url=fp+str(pg)+'/mode/1up')
def loc(z):
 l=[dict(source_id=sid,precision='line',line_start=z['line_start'],line_end=z['line_end'])]
 if z.get('xpath'): l.append(dict(source_id=hid,precision='block',xpath=z['xpath']))
 if z.get('printed_page'):
  v=booksrc(z['printed_page'])
  if z.get('printed_page_end') and z['printed_page_end']!=z['printed_page']:v['printed_page_end']=str(z['printed_page_end'])
  l.append(v)
 return l
def author_spans(t,author,evidence):
 if t['source_text'] and t['translation_ja'] and t['kind']!='heading':
  s=re.split(r'\[\d+\]',t['source_text'],maxsplit=1)[0].strip()
  j=re.split(r'［\d+］',t['translation_ja'],maxsplit=1)[0].strip()
  if s and j:t['attributions']=[dict(voice='quoted_person',name_ja=author,name_original=author,source_span=span(t['source_text'],s),translation_span=span(t['translation_ja'],j),evidence_ja=evidence)]
def jur(z):return z.get('quote_id')
def getrows(filename):
 return [v for m in sorted(w.glob(filename+'-*.json')) if re.match(filename+r'-\d+\.(json)$',m.name) for v in q(m.name)]
a8=[]
for mode in 'ABCDE': a8+=getrows('ch08-'+mode)
b9=getrows('ch09-B')
private={z['id']:z for z in a8+b9}
assert len(a8)==833 and len(b9)==251
def dec_kind(kind):
 return 'list_item' if kind=='cast_member' else kind if kind in ('heading','verse','table_cell','figure_text','list_item') else 'paragraph'
def recovered(z):
 s=z['source_text'];j=z['ja'];kind=z['kind']
 if z['id']=='dt-c08a-04-069' and s.endswith('9'):s=s[:-1]+'[9]'
 if z['id']=='dt-c08a-01-012':j=j.replace('テディが南アフリカへ行く直前に、おばさまとひどい喧嘩をしたって知ってた？','テディが南アフリカへ行く直前、デボラおばさまがテディとひどい喧嘩をしたって知ってた？')
 if z['id']=='dt-c08a-01-013':j=j.replace('テディが行く直前に、デボラおばさまとひどい喧嘩をしたのよ！','テディが出かける直前、デボラおばさまがテディとひどい喧嘩をしたのよ！')
 if z['id']=='dt-c08a-04-048':j=j.replace('私の墓をすっかり掘り返された','私の墓はすっかり掘り返されてしまった')
 z2=dict(id=z['id'],section_id=z['section_id'],kind=dec_kind(kind),origin='source',source_text=s,source_languages=['en'],source_locations=loc(z),translation_ja=j,translation_status='draft')
 if kind not in (z2['kind'],'prose','paragraph','quotation'):z2['source_kind']=kind
 return z2
def append_quotation(id_,segments,label):
 m=[dict(segment_id=s['id']) for s in segments if s['kind'] not in ('heading','table_cell')]
 if m:
  assert id_ not in {g['id'] for g in d['groups']}
  d['groups'].append(dict(id=id_,kind='quotation',members=m,separator='\n',description_ja=label))
def replace_seq(i,seq,note_no=None):
 idx=next(k for k,x in enumerate(d['segments']) if x['id']==i)
 assert seq[0]['id']==i,(i,seq[0]['id'])
 d['segments'][idx:idx+1]=seq
 by.update({z['id']:z for z in seq})
 if note_no:
  rs=[r for r in d['references'] if r['from']['segment_id']==i and r['kind']=='note' and r['to']['id'].endswith(f'-{note_no}')]
  assert len(rs)==1,(i,note_no)
  last=next(z for z in reversed(seq) if f'［{note_no}］' in z['translation_ja'])
  rr=dict(segment_id=last['id'],translation_span=span(last['translation_ja'],f'［{note_no}］'))
  if last['source_text'] and f'[{note_no}]' in last['source_text']:rr['source_span']=span(last['source_text'],f'[{note_no}]')
  rs[0]['from']=rr
  ref_index[i]=[s for s in ref_index[i] if s is not rs[0]['from']]
  ref_index[last['id']].append(rr)
# Facts and interpretation: an unsigned publication is not a person of unknown
# dates whose named work was already documented. Known derivatives are handled separately.
eligible={
 'john-brown-unidentified','elise-serena-unidentified','b-senator-morse',
 'c9b-the-legacy','c9b-winning-general-jane','c9b-an-encore','c9b-consultation','c9b-the-captain'
}
rights_restored={}
restored=[]
for rg in sorted(eligible|{'pinski-lewisohn-treasure-1915'}):
 rows=[z for z in a8+b9 if jur(z)==rg]
 assert rows,rg
 assert all(z.get('publication_status') for z in rows)
 bygroups=[]
 for z in rows:
  if z['id'] in by:bygroups.append([])
  bygroups[-1].append(z)
 for seq in bygroups:
  outs=[recovered(z) for z in seq]
  for t,z in zip(outs,seq):
   if rg=='pinski-lewisohn-treasure-1915':
    t['source_locations'].append(dict(source_id='pinski-huebsch-1915',precision='work'))
   if rg!='pinski-lewisohn-treasure-1915':
    author_spans(t,'原刊では作者無署名','この稿を公刊した1919年初版の当該頁に、稿の作者名・周知変名・出所表示なし。下の出典欄はベイカーによる採録。')
   else: author_spans(t,'デイヴィッド・ピンスキー（ルートヴィヒ・ルイソーン英訳）','英訳初刊1915年9月、B. W. Huebsch（ニューヨーク）。ベイカーが採録した英訳の範囲。')
  replace_seq(seq[0]['id'],outs,9 if rg=='pinski-lewisohn-treasure-1915' else None)
  restored.extend(x['id'] for x in outs)
  append_quotation(f'{outs[0]["section_id"]}-recovered-{seq[0]["id"]}',outs,'1919年採録の比較例。原典・編集履歴の注記参照。')
 rights_restored[rg]=dict(segment_ids=[z['id'] for z in rows],range=[rows[0]['line_start'],max(r['line_end'] for r in rows)],
   initial_witnesses=sorted({z['primary_authority'] for z in rows}),
   basis_ja='原刊1919米国刊に無署名公表されたこの比較稿の範囲。実名登録、周知の変名または早い実名公表の例外を確認できる資料は見当たらない。日本旧法の発行起算38年（該当する最大の戦時加算を上乗せしても満了）、米国1919刊の保護期間満了。別に判明した既刊の原著や翻案への拡張はしない。' if rg in eligible else '原著デイヴィッド・ピンスキー／英訳ルートヴィヒ・ルイソーン。既知の最初の英訳はニューヨークB. W. Huebschの1915年9月刊。著者・訳者の寄与、初版を区別。米国刊英訳の公表年＋95年（1952年の米国条約に基づく最長戦時加算を仮に見込んでも経過）。')
pinskurl='https://upload.wikimedia.org/wikipedia/commons/8/85/The_treasure%3B_a_drama_in_four_acts_%28IA_cu31924026888705%29.pdf'
def src(i,title,edition,u,lang,status,why,evidence,trans='unknown'):
 assert i not in {z['id'] for z in d['sources']}
 d['sources'].append(dict(id=i,role='comparison',title=title,languages=[lang],url=u,edition=edition,work_rights=dict(status=status,jurisdiction='日本・米国',note_ja=why,evidence_url=evidence),transcription_rights=dict(status=trans)))
src('pinski-huebsch-1915','The Treasure: A Drama in Four Acts','David Pinski, translated by Ludwig Lewisohn; B. W. Huebsch, New York, first printing September 1915',pinskurl,'en','public_domain',rights_restored['pinski-lewisohn-treasure-1915']['basis_ja'],uslaw)
rv=q('baker-andreyev-1907-ru-ja.json'); rr=rv['rows']
assert len(rr)==16
andr='andreyev-1907-russian-print'
src(andr,'Жизнь человека','Леонид Андреев, Берлин: J. Ladyschnikow, 1907, pp.10–12','https://search.rsl.ru/ru/record/01003731768','ru','public_domain','原著者1919年没、原刊1907年。引用元英共訳はこのロシア語寄与と別。',cright)
rt=[]
for z in rr:
 a,b=z['pg_lines']; i=z['id']; pp=str(z['printed_page_ru']); j=z['translation_ja']; s=z['source_ru'] or '[…]'
 if z is rr[-1]:
  assert '［8］' in j
 t=dict(id=i,section_id='dt-c08',kind=dec_kind(z['kind']),origin='source',source_text=s,source_languages=['ru'],
  source_locations=[dict(source_id=andr,precision='page',printed_page=pp,url=z['primary_text_proof'] or 'https://search.rsl.ru/ru/record/01003731768'),booksrc(z['printed_page_baker']),dict(source_id=sid,precision='line',line_start=a,line_end=b)],translation_ja=j,translation_status='draft')
 author_spans(t,'レオニード・アンドレーエフ','独立にロシア語原典を訳した。ベイカーが採録したメダー／スコット英訳の翻訳ではない。')
 rt.append(t)
assert rt[0]['id']=='dt-c08a-04-001'
replace_seq(rt[0]['id'],rt,8)
append_quotation('dt-c08-andreyev-1907-direct',rt,rv['scope'])
nid='dt-c08-andreyev-russian-editorial-note'
ni=next(k for k,x in enumerate(d['segments']) if x['id']==rt[0]['id'])
d['segments'].insert(ni,dict(id=nid,section_id='dt-c08',kind='paragraph',origin='translator',source_text=None,source_languages=[],source_locations=rt[0]['source_locations'],translation_ja='〔編注：ベイカーはメダー、スコットの共訳を引用している。ここでは1907年ロシア語刊本、第1景10～12頁の対応箇所を原文から新たに訳した。英語版全文は転載しない。医師が走る向きなど、一部の読みは英訳と異なる。〕',translation_status='draft'))
# Le Clerc creative text is not the unnamed wording of an editor alone.
# Retain the brief evidence on which Baker's analysis rests, not the novels/scripts in full.
beq=[
 ('dt-c08b-04-022','b-le-clerc-beatrice-novel',[('dt-c08b-04-028','The boy’s breath was short and hurried','少年は短く、せわしない息をしていた。'),('dt-c08b-04-030','I have been beat to-night—but I told ’em nought.','今夜やられました。でも、あいつらには何も話しませんでした。')],352,355,'地の文がビルの息を描き、出来事をどう切り抜けたかはビル自身の報告からわかる。彼が打ちのめされながら伝言を漏らさなかったことが語られる。'),
 ('dt-c08b-04-047','b-beatrice-stage-version',[('dt-c08b-04-052','Patty enters, half supporting Bill.','パティがビルを半ば抱えるようにして入る。'),('dt-c08b-04-053','I’ve had a bit of a scrap.','ちょっともめただけさ。')],356,357,'台本ではビルがパティに支えられて登場する。本人が平気を装う短い一言と、終幕で崩れる身体が、地の文のはたらきを担う。')]
def local_quotation(t,source_snippet,translation_snippet,author,evidence):
 t.setdefault('attributions',[]).append(dict(voice='quoted_person',name_ja=author,name_original=author,
    source_span=span(t['source_text'],source_snippet),translation_span=span(t['translation_ja'],translation_snippet),evidence_ja=evidence))
for i,group,samples,a,b,summ in beq:
 t=by[i]; assert t['source_text'] is None
 s=' / '.join(y for _,y,_ in samples)
 j0=f'〔編注：原刊{a}～{b}頁の{"M・E・ル・クレールの小説『ビアトリス・コープ嬢』" if a==352 else "同作の無署名脚色"}から、ベイカーの比較に必要な箇所だけを示す。{summ} 残る引用はこの版に載せない。〕'
 t['source_text']=s
 t['translation_ja']=j0+'\n'+'\n'.join(f'「{k}」' for _,_,k in samples)
 if a==352:
  t['translation_ja']+='［26］'
 t['issues']=[dict(kind='source_untranscribed',status='resolved',message_ja='著作権法第32条・第47条の6第1項第2号・第48条。ベイカーの比較に必要な最小の抜粋のみ。引用原文、当該訳、編注を区別。他者寄与は訳文ライセンスの対象外。')]
 t['translation_status']='partial'
 for r0,k0,sj in samples:
  # Source limits are the selected words, not the full primary text unit.
  local_quotation(t,k0,sj,'M. E. Le Clerc' if a==352 else '脚色者無署名',f'ベイカー1919年刊、原刊{a}～{b}頁。')
 for rf in ref_index[i]:
  old_ref=rf.get('translation_span')
  if old_ref and old_ref['exact']=='［26］':
   rf['translation_span']=span(t['translation_ja'],'［26］')
 d['scope']['known_gaps'].append(dict(source_id=sid,segment_ids=[i],description_ja=t['issues'][0]['message_ja']))
# Four case-specific Anglin cells per parent paper review, with source and editor roles separate.
de=q('baker-qa-c08de.json')
for z in de['anglin']['cells']:
 i=z['id']; t=by[i]
 t['source_text']=z['orig']; t['translation_ja']=z['ja']
 t['translation_status']='partial'
 t['issues']=[dict(kind='source_untranscribed',status='resolved',message_ja=z['note']+'。現行日本法第32条、第47条の6第1項第2号、第48条に基づく限定引用。日本語訳CC0は第三者著作部分に及ばない。')]
 t['source_locations'].append(dict(source_id='anglin-windermere-acting-1914',precision='work'))
 t.pop('attributions',None)
 for ref in ref_index[i]:
  if a:=ref.get('translation_span'):
   marker=a['exact']
   if marker in t['translation_ja']:ref['translation_span']=span(t['translation_ja'],marker)
   else:ref.pop('translation_span')
   ref.pop('source_span',None)
# C6 rights comparison not leaked from the old right-hand draft.
c6_delta={
 'act2':{
  1:('','〔上演版。ここは左の原作欄と同じ。〕'),
  2:('','〔左の原作欄と同じ。〕'),
  3:('How do you do, Lord Windermere?', 'アーリン夫人「ごきげんよう、ウィンダミア卿。」〔編注：アングリン上演版では、まずこの挨拶が来る。〕'),
  4:('','〔挨拶を受けたあと、ダーリントン卿が扇が落ちたと告げる。〕'),
  5:('','〔扇を拾い、持ち主に返す。〕'),
  6:('','〔ここは左の原作欄を参照。〕'),
  7:('How charming your sweet wife looks! Quite a picture!','アーリン夫人「奥さまはなんてすてきなんでしょう！　絵のようですわ！」〔原作と同じ台詞。ここでは来訪をとがめられたあとの位置に移る。〕')},
 'act4':{
  1:('','〔上演版。挨拶は左の原作欄と同じ。〕'),
  2:('','〔身の上を明かす気はないという旨は左の原作欄を参照。〕'),
  3:('I have lived childless for twenty years. […] It was too painful.', '〔編注：上演版は「二十年、子どもなしで生きてきました」を、回想に入る前へ移す。左欄の、これからも子どものないままでいたいという一句は置かない。結びは「あまりにもつらかったのです」。〕')}}
paperang={'act2':230,'act4':231}
for kind,rr0 in c6_delta.items():
 for n,(s,j) in rr0.items():
  i=f'dt-c06-windermere-table-{kind}-r{n:02}-c2';t=by[i]
  t['source_text']=s or None;t['translation_ja']=j;t['translation_status']='partial'
  t.pop('annotations',None);t.pop('attributions',None)
  t['issues']=[dict(kind='source_untranscribed',status='resolved',message_ja='1919年原刊のアングリン上演版とワイルドの原作の比較のための限定引用・編集注。上演台本全文の再掲ではない。')]
  t['source_locations']=t['source_locations']+[booksrc(paperang[kind])]
  for ref in ref_index[i]:
   for key in ('translation_span','source_span'):
    if a:=ref.get(key):
     if key=='translation_span':
      marker=a['exact'];t['translation_ja']+=marker;ref[key]=span(t['translation_ja'],marker)
     else:ref.pop(key,None)
edA=[
 ('dt-c08a-01-014','エリーズが手紙のことを聞き返す最初の台詞','エリーズが聞き返す最初の台詞'),
 ('dt-c08a-01-014','テディが行く直前に、デボラおばさまとひどい喧嘩をしたのよ！','テディが出かける直前、デボラおばさまはテディとひどい喧嘩をしたのよ！'),
 ('dt-c08a-01-014','エリーズの最後の台詞の一部を削ったので','エリーズの最後の台詞を削ったので'),
 ('dt-c08a-02-002','初版316–317頁の引用台詞・ト書およびその再訳は本版に収録しない。','初版316–317頁の引用台詞・ト書およびその再訳は本版に収録しない。ベイカーは「能」と記すが、武者小路の近代戯曲である。'),
 ('dt-c08a-02-016','胸がむかむかする。','胸も重苦しい。'),
 ('dt-c08a-02-035','第二の場面の言い直し','後者の本文の言い直し'),
 ('dt-c08a-02-049','ヒンドルの祭日','ヒンドルの祭り'),
 ('dt-c08a-03-016','これを手がかりに、最後の手を打っている。','これを手がかりに、最後の手を打つつもりだ。'),
 ('dt-c08a-03-059','どこに行ってたか聞くよ。','どこに行ってたか聞く、かな？'),
 ('dt-c08a-04-017','デイヴィッド・ピンスキーの『宝』','デイヴィッド・ピンスキーの『宝物』'),
 ('dt-c08-note-8-text','1915年著作権取得','著作権表示1915年'),
 ('dt-c08-note-38-text','1910年著作権取得','著作権表示1910年')]
for i,a,b in edA:
 if i=='dt-c08a-02-049':
  for _ in range(2):editspan(i,'translation_ja',a,b,0)
 else:editspan(i,'translation_ja',a,b)
# Exact-match independent review packets. Report conflicts, never guess a target.
files=[('baker-qa-c08de.json','replacements'),('baker-qa-c08b.json','replacements'),('baker-qa-c08c-and-c10-de.json','suggestions'),('baker-qa-c09b-de.json','suggestions'),('review-ch02-english.json','edits'),('review-ch04-english.json','edits')]
if (w/'review-ch05-english.json').is_file():files.append(('review-ch05-english.json','edits'))
for fn,k in files:
 packet=q(fn);t0=len(changed)
 for r in packet[k]:
  i=r['id']; f=r.get('field','translation_ja'); a=r.get('find') or r.get('old') or r.get('before'); b=next((r[x] for x in ('replace','replacement','after') if x in r),None)
  if i in ('dt-c08b-04-023','dt-c08b-04-073'):
   # These two lines lie outside the agreed minimal Le Clerc comparison.
   continue
  if a is None or b is None or f not in ('source_text','translation_ja'):continue
  editspan(i,f,a,b)
 reviews.append(dict(file=fn,sha256=sha256((w/fn).read_bytes()).hexdigest(),applied=len(changed)-t0))
ed9=[
 ('01-016','コルガン部長','コルガン巡査部長'),('01-048','二人を順々になだめ、','二人に順々に甘い言葉で取り入り、'),
 ('02-003','兵隊なんかにならない','自分には兵隊は務まらない'),('02-011','マレトロワの扉をたたき壊そうとする','マレトロワの扉をたたき壊してやると言う'),
 ('02-025','彼の伯父','彼のおじ'),('02-025','妹。','デイヴィッドの姉妹。'),('02-029','酒商フェルスパー商会','ワイン商フェルスパー商会'),
 ('03-005','立派な閂や横木','頑丈な閂や横木'),('03-030','第1。出番。','最初の出番。'),
 ('03-034','話を共感を持って理解するのに必要な歴史的背景','物語に共感し、その成り行きを理解するのに必要な、それまでの事情'),
 ('04-008','いまはしゅうとめに任せている','いまは妻の母に預けている'),('04-043','部屋の三方に、タペストリーの幕を掛けた戸口が三つずつ。','部屋の三方に、タペストリーの幕を掛けた戸口がある。〔原文では戸口三つとあるが、一面あたりか全体か判然としない。〕'),
 ('05-003','日暮れも遅く、場面の初めのうちに夜が訪れる','暮れかかった空。場面が始まって間もなく夜になる'),
 ('05-003','バグパイプは、近くの国境で殺されたジャコバイトの葬列で','バグパイプを鳴らしていたのは、近くの国境で殺されたジャコバイトの葬列で'),
 ('05-007','ジョージはエレーヌを説得して駆け落ちしようとする','ジョージが駆け落ちしようと説得し、エレーヌは同意する')]
for i,a,b in ed9: editspan('dt-c09-a-'+i,'translation_ja',a,b)
editspan('dt-c09-a-03-004','source_text','attar','altar')
by['dt-c09-a-03-004']['source_locations'].insert(0,booksrc(434))
if 'ベアトリス・コープ嬢' in by['dt-index-quotations-122']['translation_ja']:
 editspan('dt-index-quotations-122','translation_ja','ベアトリス・コープ嬢','ビアトリス・コープ嬢')
# Remove only the generic holds whose items were actually restored.
done=set(restored)|{z['id'] for z in rt}|{x[0] for x in beq} | {z['id'] for z in de['anglin']['cells']}
for sg in d['scope']['known_gaps']:
 if sg.get('segment_ids') and ('引用例' in sg['description_ja'] or '第9章の一部' in sg['description_ja']):
  sg['segment_ids']=[i for i in sg['segment_ids'] if i not in done]
d['scope']['known_gaps']=[sg for sg in d['scope']['known_gaps'] if sg.get('segment_ids') or 'segment_ids' not in sg]
d['scope']['known_gaps'] += [
 dict(source_id=sid,segment_ids=[nid],description_ja='アンドレーエフの原著に戻って独立新訳で採録。1915年共訳の英語全文は転載しない。'),
 dict(source_id=sid,segment_ids=[z['id'] for z in de['anglin']['cells']],description_ja='アングリン上演版の原脚本を転載せず、ベイカーの本文・ワイルドの原作との比較を支える範囲の引用・編集注のみ。'),
]
d['provenance']['rights_restorations']=dict(case_details=rights_restored,legislation=[jlaw,cright,uslaw],andreyev_source=rv['source'],andreyev_variant=rv['variant'],le_clerc_comparison='1888年12月広告、1889扉年、記名の原作に不明点があるため比較に必要な短い部分のみ引用。出典を資料に示す。',anglin_6_8='初版原刊所載。Wilde原作とAnglin寄与を分離し、切り分けられる原作と、上演変更の必要部分だけを表示。')
d['provenance']['review_patch_progress']=dict(packets=reviews,local_review='第8章Aの固定151単位と、追加の4セル・ピンスキ52、原注72を照合。C8 A/Bの逐次校訂記録は別。',conflicts=[dict(id=x,field=y,find=z) for x,y,z in missing])
d['provenance']['chapter_9_10_progress']['rights_omission_register']=[z for z in d['provenance']['chapter_9_10_progress']['rights_omission_register'] if z['id'] not in done]
d['provenance']['chapter_8_progress']['declared_omissions_and_holds']={k:v for k,v in d['provenance']['chapter_8_progress']['declared_omissions_and_holds'].items() if k not in done}
print('restored:',[(k,len(v['segment_ids'])) for k,v in rights_restored.items()],'changed',len(changed),'edits unresolved',missing,flush=True)
assert len({z['id'] for z in d['segments']})==len(d['segments'])
sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')))
from translation_yaml import validate_document
err=validate_document(d,p.parent)
if err:print('\n'.join(err[:55]));raise ValueError(len(err))
class Dumper(yaml.SafeDumper):
 def ignore_aliases(self,data):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
def scalar(dr,s):return dr.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s and not any(l.endswith(' ') for l in s.splitlines()) else '"')
Dumper.add_representer(str,scalar)
out=yaml.dump(d,Dumper=Dumper,allow_unicode=True,sort_keys=False,width=168).encode('utf8')
assert yaml.safe_load(out)==d
temp=w/'baker-rights-restored-candidate.yaml';temp.write_bytes(out)
if '--write' in sys.argv:
 assert p.read_bytes()==ob
 f=p.with_suffix('.yaml.new');assert not f.exists();f.write_bytes(out);f.replace(p)
print('restored candidate',len(d['segments']),len(d['notes']),sha256(out).hexdigest(),len(out))

