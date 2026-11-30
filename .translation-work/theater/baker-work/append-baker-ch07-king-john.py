
from pathlib import Path
from lxml import etree, html
import json
w=Path(__file__).resolve().parent
tt=(w/'append-baker-ch06-chains-rostand-fritz.py').read_text(encoding='utf8')
exec(tt[:tt.index("cs='baker")].replace('cf8b7042cac83e3b9ef088ba1aefc649ad7a3f5c2599495679dd2d4623032d49','7aa6ab49072965b88eafffebe082bd0e1d55026d084da3cca163ba836a1ed576').replace("==1538 and d['segments'][-1]['id']=='dt-c06-p109'","==1857 and d['segments'][-1]['id']=='dt-c07-p035'").replace('dt-c06','dt-c07'))
mal='webster-duchess-of-malfi';hd='hazlitt-shakespeare-library-v-1875';kj='shakespeare-king-john'
compare(mal,'The Duchess of Malfi','en','https://www.gutenberg.org/ebooks/55625','John Webster、初刊1623年。ベイカー原注[35]は Macmillan、電子版比較資料は別刊。','ウェブスターの初期近代の原著。底本の引用綴りを採用。',jurisdiction='日本・英国・米国')
compare(hd,'The Troublesome Reign of John, King of England in Shakespeare’s Library','en','https://archive.org/details/cu31924029645060','W. Carew Hazlitt編、Shakespeare’s Library 第5巻。ベイカー第7章原注[36]はContemporary Dramatistsと併記なく、章中の同じ旧劇を示す原注[46]（第6章）に Reeves & Turner、ロンドン、279～280頁。ボストン公立図書館の旧刊目録を参照。','左欄は16世紀末の初期劇。シェイクスピアの同題材の作を示す右欄と別作品で、作者は決めつけない。本文の保護期間満了。',jurisdiction='日本・英国・米国')
# The chapter 7 footnote points to Contemporary Dramatists, a separate witness; record what each note states.
next(z for z in d['sources'] if z['id']==hd)['edition']='W. Carew Hazlitt編、Shakespeare’s Library 第5巻、Reeves & Turner、ロンドン。ベイカー第6章原注[46]が明記した旧劇の別照合先。第7章原注[36]の指す Contemporary Dramatists の同版とは断定しない。'
compare(kj,'The Life and Death of King John','en','https://www.folger.edu/explore/shakespeares-works/king-john/read/4/1/','William Shakespeare、第4幕第1場。右欄の作品。古い読みはベイカー底本に従う。','初期近代原作。現代の校訂本文や注の転載は行わない。',jurisdiction='日本・英国・米国')
# Normalize a prior Japanese slip without touching its footnote/heading anchor.
p0=next(q for q in d['segments'] if q['id']=='dt-c07-p031')
old='若くしてフィリップがもう自分を愛していないと認めるのを聞く。'
new='若い男フィリップがもう自分を愛していないと認めるのを聞く。'
assert p0['translation_ja'].count(old)==1
p0['translation_ja']=p0['translation_ja'].replace(old,new)
q=ch('malfi-cardinal',10573,10581,'枢機卿　彼らを弟のまわりにいさせなかったのは、\n真夜中に、人に見られず、\nジュリアの亡骸を、彼女自身の宿へ\n運びたいからだ。ああ、わが良心！\n今は祈りたいが、悪魔が心を奪って、\n祈りに何の望みも持たせてくれない。\nこの時刻に、ボーソラに亡骸を取りに来いと\n言いつけておいた。用を果たしてくれたら、\nあいつも死ぬのだ。［35］',kind='verse',form='verse',multiline=True)
cite(q,mal);whole(q,'ジョン・ウェブスター','John Webster','『マルフィ公爵夫人』第5幕第4場、ベイカー原注[35]。','[35]','［35］')
ch('p036',10583,10587,'したがって、よい動機づけは明瞭でなければならない。自然にもっともらしいか、劇作家の技によってもっともらしくされ、どの場合にも、それまでのその人物の行為や言葉と合っているべきである。しかも、場面の感情的な意味から注意をそらすほど強調してはならない。')
ch('p037',10589,10609,'演劇がメロドラマから物語劇へ、そこから悲劇へ、またはもっとも露骨な笑劇や奇想の劇から、低い喜劇を経て高い喜劇へと進むのは、十分な動機を備えた人物造形による。芝居の人物がどんな人であるかをほとんど気にせず、おかしい出来事や深刻な出来事ばかりを気にするうちは、状況をほとんど思いのままに並べられる。人物が生きだした瞬間、すでに指摘したように、ありうる材料を選ぶ作業が始まっている。生きだした人物にはまったく起こりえないため、メロドラマや露骨な笑劇にあった出来事のいくつかはなくなる。人物がかかわるには、そのほかの出来事も形を変えなくてはならない。メロドラマに一貫して説得力のある人物を与えれば、少なくとも物語劇、つまり深刻なこととおかしなことを混ぜ合わせ、悲劇的には終わらないものになるはずだ。深刻な結末を持つ物語で、悲劇的な結果がそれ以前の一連の場面から必然的に生まれるよう人物を描けば、悲劇が生まれる。古い『ジョン王』の劇のヒューバートとアーサーの場面を、シェイクスピアが人物造形を吹きこんでどう高めるか見てほしい。古い劇で作者が示すのは、場面に含まれる恐ろしさのみに頼る操り人形である。シェイクスピアは愛すべき勇敢な幼い王子、そして人間味あふれるヒューバートをつくりだす。この場面が私たちの心を動かすのは、肉体を痛めつけるおそろしさだけではない。命を守ろうとする少年への共感がつのっていくためである。',['ジョン王'])
plan=json.loads((w/'baker-c07-king-john-cells-private.json').read_text(encoding='utf8'))
jats={}
for jk in (w/'baker-c07-king-john-ja.txt').read_text(encoding='utf8').splitlines():
 if not jk.strip():continue
 xy,form,j=jk.split('|',2)
 jats[tuple(map(int,xy.split(',')))]=(form,j.replace('\\n','\n'))
assert len(plan)==len(jats)==65
tree=html.parse(str(w/'theater-drama-36580.htm')); hs='https://www.gutenberg.org/files/36580/36580-h/36580-h.htm'
bpl='https://archive.org/details/dramatictechniqu00bake'
marker='[specific restraint and injury sequence omitted]';mja='〔拘束から加害までの具体的手順省略〕'; grp=[]; layout=[]
for v in plan:
 r,c=v['row'],v['column']; a,b=v['line_start'],v['line_end']
 p1,p2=min(v['pages']),max(v['pages'])
 if r==46 and c==1:p2=275  # Penultimate right-column marker guards the same facing physical page.
 raw=v['pg_text']; src=raw.replace('_','')
 f,j=jats[r,c]; i=f'dt-c07-king-john-r{r:02}-c{c}'
 td=tree.xpath(v['xpath'])[0]
 if f=='verse' and r!=3:
  cp=html.fragment_fromstring(etree.tostring(td,encoding='unicode'))
  for pn in cp.xpath('.//span[contains(@class,"pagenum")]'):pn.drop_tree()
  for at in cp.xpath('.//a[starts-with(@href,"#ft")]'):
   at.text='['+at.text_content()+']'
   for z in list(at):at.remove(z)
  way='\u2028'
  for br in cp.xpath('.//br'):br.tail=way+(br.tail or '')
  forms=[' '.join(k.split()) for k in cp.text_content().split(way)]
  tok=src.split()
  counts=[len(k.split()) for k in forms]
  if sum(counts)==len(tok):
   off=0;pr=[]
   for le in counts:
    pr.append(' '.join(tok[off:off+le]));off+=le
   src='\n'.join(pr).strip()
 assert src and j
 if r==3:
  if c==1:
   start=src.index('that entry,')
   end=src.index('finish the rest.')
   src=src[:start].strip()+' '+marker+' '+src[end:]
   # The leading part of the originally chosen phrase includes exact physical positioning.
   src=src.replace('stay within '+marker,marker)
  else:
   start=src.index(' ')+1;end=src.index('be heedful.')
   src=src[:start]+marker+' '+src[end:]
 sg=dict(id=i,section_id=sec,kind='table_cell',source_kind=f,origin='source',source_text=src,source_languages=['en'],source_locations=[dict(source_id=sid,precision='line',line_start=a,line_end=b),dict(source_id='pg-36580-html',precision='block',xpath=v['xpath'],url=hs+f'#page{p1}'),dict(source_id='houghton-mifflin-1919',precision='page',printed_page=str(p1),url=bpl+f'/page/{p1}/mode/1up')],translation_ja=j,translation_status='partial' if r==3 else 'draft')
 if p1!=p2:sg['source_locations'][-1]['printed_page_end']=str(p2)
 cite(sg,hd if c==1 else kj)
 whole(sg,'作者未詳（旧『ジョン王』）' if c==1 else 'ウィリアム・シェイクスピア','Anonymous (older King John play)' if c==1 else 'William Shakespeare','ベイカーが旧劇とシェイクスピアの人物造形を同じ出来事で対照した原刊表。','[36]' if '[36]' in src else None,'［36］' if '［36］' in j else None)
 if r==3:
  sg['issues']=[dict(kind='source_untranscribed',status='resolved',message_ja='子役の拘束から重大な加害を実行するまでの具体的な順序に限り、原文と和訳で意図的に省略。筋・人物の台詞・加害命令と後の和解は保存。',source_span=span(src,marker),translation_span=span(j,mja))]
 d['segments'].append(sg)
 grp.append(dict(segment_id=i,row=r,column=c))
 if v['rowspan']>1:layout.append(dict(segment_id=i,original_span_rows=v['rowspan']))
d['groups'].append(dict(id=sec+'-king-john',kind='table',members=grp,separator='\n',description_ja='原刊268～275頁、旧『ジョン王』の左欄とシェイクスピア『ジョン王』第4幕第1場の右欄。論理行46、文字のある枠65、最終行の両欄内に複数の発話を連綴。左右に別々の行数がある。'))
d['provenance']['king_john_table']=dict(pg_range=[10611,10933],printed_pages=[268,269,270,271,272,273,274,275],html_xpath='/html/body/table[18]',rows=46,content_cells=65,source_spans=layout,notes_ja='左右はHTML各セルとPGプレーンテキストのトークンを別々に突合。空欄を訳文に数えず、実際には縦にまたぐセルは最初の論理行に置く。原典右欄の退場のト書き一語がPG10930で通常より右へ出るため、右欄として復元。')
d['provenance']['king_john_limited_mechanics']=dict(affected_segments=[sec+'-king-john-r03-c1',sec+'-king-john-r03-c2'],source_line_windows=[[10629,10637],[10616,10625]],note_ja='拘束と加害を連動させる具体的な実行順のみに限り非転記。失明の命令とお願い、最後の中止と劇比較に必要な記述は維持。')
ch('p038',10935,10943,'単に恐怖を誘う状況より、よく描き分けられた人物の感情の方が観客の心を動かすと、シェイクスピアがはっきり理解していた。それをさらに例で確かめるには、『リチャード三世』や『ジュリアス・シーザー』の亡霊の扱いを、『ハムレット』の同じようなところと比べて研究してほしい。トマス・キッドの『原ハムレット』を、あらゆる時代のもっとも大きな悲劇の一つへと変えたものは、何よりシェイクスピアがそこへ入れた人物造形だった。たしかに人物造形は、劇作家にとって、命のない過去の自分を離れ、もっと高いところへ上がるための飛び石となる。',['リチャード三世','ジュリアス・シーザー','ハムレット','原ハムレット'])
d['scope']['included'][0]['description_ja']='標題・刊記・著者序文、第1～6章本文・原注207件、第7章の動機づけと旧劇／シェイクスピア『ジョン王』二欄比較（電子翻刻10943行まで）を初稿収録。'
d['scope']['known_gaps'][0]['description_ja']='第7章の人物造形を伝える技法（電子翻刻10945行）以降と後付は未収録。限定非転記：『ネイサン・ヘイル』の具体操作1句、『放蕩者』自死場面の実在薬剤名1語、『ジョン王』二欄の拘束と加害の具体順にあたる2箇所。各物語・論旨は保持。引用権利、原刊目次・図、全稿対照は未完。'
end=tt[tt.index("end=t[t.index('ranges={}'):]."):].replace("s['section_id']=='dt-c06'","s['section_id']=='dt-c07'").replace("ranges[i].startswith('dt-c06-orchids-r')","ranges[i].startswith(('dt-c07-hamlet-table-','dt-c07-king-john-'))").replace('5955,8957','9356,10944').replace('==1591','==1926').replace('8956','10943').replace('8958','10945')
print("actual",len(d['segments']))
exec(end)

