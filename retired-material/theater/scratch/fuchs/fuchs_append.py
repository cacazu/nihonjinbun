import pathlib,sys,yaml,json,subprocess,hashlib,xml.etree.ElementTree as ET
d=pathlib.Path(__file__).parent
root=pathlib.Path(__file__).resolve().parents[7]
f=(pathlib.Path(__file__).resolve().parents[2] / 'drafts/fuchs/fuchs-revolution-of-the-theatre-de-ja.yaml')
val=(pathlib.Path(__file__).resolve().parents[5] / 'book-sources/translated-yaml/scripts/translation_yaml.py')
class Lit(str): pass
class Qu(str): pass
class Dumper(yaml.SafeDumper):
    def ignore_aliases(self, data): return True
    def increase_indent(self, flow=False, indentless=False): return super().increase_indent(flow,False)
Dumper.add_representer(Lit,lambda d,v:d.represent_scalar('tag:yaml.org,2002:str',v,style='|'))
Dumper.add_representer(Qu,lambda d,v:d.represent_scalar('tag:yaml.org,2002:str',v,style='"'))
def q(o):
    if isinstance(o,Lit):return o
    if isinstance(o,str):return Qu(o)
    if isinstance(o,dict):return {k:q(v) for k,v in o.items()}
    if isinstance(o,list):return [q(v) for v in o]
    return o
def dump(k,v):
    return yaml.dump(q({k:v}),Dumper=Dumper,allow_unicode=True,width=100000,sort_keys=False,line_break='\n')
_scan=ET.parse(pathlib.Path(r'[local-path]')/'fuchs-scandata.xml')
PAGE_LEAF={int(x.findtext('pageNumber')):int(x.attrib['leafNum']) for x in _scan.findall('.//page') if (x.findtext('pageNumber') or '').isdigit()}
def plate_leaf(leaf):
    return {'source_id':'uoft-1909','precision':'page','pdf_page':leaf,'url':f'https://archive.org/details/dierevolutiondes00fuchuoft/page/n{leaf}/mode/1up'}
def loc(p,z):
    a={'source_id':'uoft-1909','precision':'page','url':f'https://archive.org/details/dierevolutiondes00fuchuoft/page/n{PAGE_LEAF[p]}/mode/1up','printed_page':str(p)}
    if p!=z:a['printed_page_end']=str(z)
    return a
def span(x,t):
    n=x.index(t); return {'start':n,'end':n+len(t),'exact':t}
raw=f.read_bytes()
old=yaml.safe_load(raw)
s=raw.decode('utf-8')
sec='chapter-01'
batch=sys.argv[1] if len(sys.argv)>1 else '01a'
configs={
'01a':('frontispiece-lauchstaedt-caption','01', ['chapter-01-heading','chapter-01-p001','chapter-01-p002','chapter-01-separator-01'],None,4,'chapter-01-p003',
'略標題紙、標題紙、目次、著者序文（原刊VII〜XII頁）全文、直後の図版の題字、第1章冒頭（原刊1〜4頁途中、最初の区切りまで）を初稿として収録。',
'第1章の原刊4頁途中（Es gibt einen seltsamen Rausch …）'),
'01b':('chapter-01-separator-01','01b',['chapter-01-p003','chapter-01-separator-02'],4,7,'chapter-01-p004',
'略標題紙、標題紙、目次、著者序文（原刊VII〜XII頁）全文、直後の図版の題字、第1章冒頭（原刊1〜7頁途中、二つ目の区切りまで）を初稿として収録。',
'第1章の原刊7頁途中（Vergessen wir nicht, wo wir uns befinden!）'),
'01c':('chapter-01-separator-02','01c',['chapter-01-p004'],7,8,'chapter-01-p005',
'略標題紙、標題紙、目次、著者序文（原刊VII〜XII頁）全文、直後の図版の題字、第1章冒頭（原刊1〜8頁途中、観客が集う劇場の描写まで）を初稿として収録。',
'第1章の原刊8頁途中（Es geschieht etwas. Nun, was denn?）'),
'01d':('chapter-01-p004','01d',['chapter-01-p005','chapter-01-separator-03','chapter-01-p006'],8,11,'chapter-01-p007',
'略標題紙、標題紙、目次、著者序文（原刊VII〜XII頁）全文、直後の図版の題字、第1章冒頭（原刊1〜11頁途中、観客と舞台を分けた従来の理論への批判まで）を初稿として収録。',
'第1章の原刊11頁途中（Uns ist der Orgiasmus, der erhobene Rauschzustand …）'),
'01e':('chapter-01-p006','01e',['chapter-01-p007','chapter-01-p008'],11,13,'chapter-01-p009',
'略標題紙、標題紙、目次、著者序文（原刊VII〜XII頁）全文、直後の図版の題字、第1章冒頭（原刊1〜13頁途中、陶酔・演劇の効果と社会文化の関係まで）を初稿として収録。',
'第1章の原刊13頁途中（Wir sind ein aus langer Betäubung erwachendes Geschlecht.）'),
'01f':('chapter-01-p008','01f',['chapter-01-p009','chapter-01-p010','chapter-01-separator-04'],13,15,'chapter-01-p011',
'略標題紙、標題紙、目次、著者序文（原刊VII〜XII頁）全文、直後の図版の題字、第1章冒頭（原刊1〜15頁途中、新しい社会と未来の劇場の構想を論じる第四の区切りまで）を初稿として収録。',
'第1章の原刊15頁途中（Die bisher vorwiegend literarische „Geistes-Kultur“ Deutschlands …）'),
'01g':('chapter-01-separator-04','01g',['chapter-01-p011','chapter-01-p012'],15,17,'chapter-01-p013',
'略標題紙、標題紙、目次、著者序文（原刊VII〜XII頁）全文、直後の図版の題字、第1章冒頭（原刊1〜17頁途中、芸術家劇場と舞台装飾をめぐる論争まで）を初稿として収録。',
'第1章の原刊17頁途中（Der Erfolg des Künstlertheaters ist gegen die Literatur errungen worden …）'),
'01h':('chapter-01-p012','01h',['chapter-01-p013'],17,20,'chapter-01-p014',
'略標題紙、標題紙、目次、著者序文（原刊VII〜XII頁）全文、直後の図版の題字、第1章冒頭（原刊1〜20頁途中、芸術家劇場と従来の舞台装置の比較まで）を初稿として収録。',
'第1章の原刊20頁途中（Doch eben das Vorhandensein eines anspruchsvolleren … Geschmacksbedarfs …）'),
'01i':('chapter-01-p013','01i',['chapter-01-p014','chapter-01-p015'],20,22,'chapter-01-p016',
'略標題紙、標題紙、目次、著者序文（原刊VII〜XII頁）全文、直後の図版の題字、第1章冒頭（原刊1〜22頁途中、芸術家劇場の新しい観客層まで）を初稿として収録。',
'第1章の原刊22頁途中（Nicht weil die konventionellen Theater den Anforderungen …）'),
'01j':('chapter-01-p015','01j',['chapter-01-p016','chapter-01-separator-05','chapter-01-p017'],22,24,'chapter-01-p018',
'略標題紙、標題紙、目次、著者序文（原刊VII〜XII頁）全文、直後の図版の題字、第1章冒頭（原刊1〜24頁途中、近代の思想家・造形作家が従来の劇場を避けた理由まで）を初稿として収録。',
'第1章の原刊24頁途中（Das Bewußtsein dieses Kontrastes beherrschte …）'),
'01k':('chapter-01-p017','01k',['chapter-01-p018'],24,25,'chapter-01-p019',
'略標題紙、標題紙、目次、著者序文（原刊VII〜XII頁）全文、直後の図版の題字、第1章冒頭（原刊1〜25頁途中、最初の観劇経験とゲーテの引用まで）を初稿として収録。',
'第1章の原刊25頁途中（Die Geschichte, vornehmlich in der antiken Welt …）'),
'01l':('chapter-01-p018','01l',['chapter-01-p019','chapter-01-separator-06'],25,26,'chapter-01-p020',
'略標題紙、標題紙、目次、著者序文（原刊VII〜XII頁）全文、直後の図版の題字、第1章冒頭（原刊1〜26頁途中、個々の俳優と上演全体の違いを論じる第六の区切りまで）を初稿として収録。',
'第1章の原刊26頁途中（Es war das Unglück aller „Theaterreformer“ bisher …）'),
'01m':('chapter-01-separator-06','01m',['chapter-01-p020','chapter-01-p021','chapter-01-separator-07'],26,28,'chapter-01-p022',
'略標題紙、標題紙、目次、著者序文（原刊VII〜XII頁）全文、直後の図版の題字、第1章冒頭（原刊1〜28頁末、従来の劇場改革と文化施設としての限界を論じる第七の区切りまで）を初稿として収録。',
'第1章の原刊29頁冒頭（Noch einmal: Was wollen wir, wenn wir ins Theater gehen?）'),
'01n':('chapter-01-separator-07','01n',['chapter-01-p022'],28,29,'chapter-01-p023',
'略標題紙、標題紙、目次、著者序文（原刊VII〜XII頁）全文、直後の図版の題字、第1章冒頭（原刊1〜29頁途中、演劇と季節ごとの祭儀の由来まで）を初稿として収録。',
'第1章の原刊29頁途中（Die christliche Kirche drängte diese Lustbarkeiten …）'),
'01o':('chapter-01-p022','01o',['chapter-01-p023','chapter-01-p024','chapter-01-p025','chapter-01-p026','chapter-01-p027','chapter-01-separator-08'],29,31,'chapter-01-p028',
'略標題紙、標題紙、目次、著者序文（原刊VII〜XII頁）全文、直後の図版の題字、第1章冒頭（原刊1〜31頁途中、宗教劇・宮廷劇と既存の劇場の関係を論じる第八の区切りまで）を初稿として収録。',
'第1章の原刊31頁途中（Wir sind ganz genau darüber unterrichtet …）'),
'01p':('chapter-01-separator-08','01p',['chapter-01-p028','chapter-01-note-text-01','chapter-01-wolff-section-caption'],31,33,'chapter-01-p029',
'略標題紙、標題紙、目次、著者序文（原刊VII〜XII頁）全文、直後の図版の題字、第1章冒頭（原刊1〜33頁途中、ゲーテの舞台改革と巡業劇団の書割舞台まで）、原注1件とヴォルフ出典の図版の題字を初稿として収録。',
'第1章の原刊33頁途中（An eine illusorische Vortäuschung der Wirklichkeit …）'),
'01q':('chapter-01-wolff-section-caption','01q',['chapter-01-p029','chapter-01-p030'],33,35,'chapter-01-p031',
'略標題紙、標題紙、目次、著者序文（原刊VII〜XII頁）全文、直後の図版の題字、第1章冒頭（原刊1〜35頁途中、舞台の暗示的装置と大オペラの装飾の批判まで）、原注1件とヴォルフ出典の図版の題字を初稿として収録。',
'第1章の原刊35頁途中（Daß die Schaubühne neuer Kultur, wie sie das Künstlertheater …）'),
'01r':('chapter-01-p030','01r',['chapter-01-p031','chapter-01-p032','chapter-01-p033','chapter-01-note-text-02','chapter-01-break-05','chapter-01-p034'],35,37,'chapter-01-p035',
'略標題紙、標題紙、目次、著者序文（原刊VII〜XII頁）全文、序文直後の図版の題字、第1章冒頭（原刊1〜37頁途中、芸術家劇場の常連と舞台装飾批判から次の論の導入まで）、原注2件とヴォルフ出典の図版の題字を初稿として収録。',
'第1章の原刊37頁途中（Wie alle Ziele der kulturellen Bewegung …）'),
'01s':('chapter-01-p034','01s',['chapter-01-p035','chapter-01-p036','chapter-01-p037','chapter-01-p038','chapter-01-note-text-03','chapter-01-p039','chapter-01-p040'],37,42,'chapter-01-p041',
'略標題紙、標題紙、目次、著者序文（原刊VII〜XII頁）全文、序文直後の写真と題字、第1章冒頭（原刊1〜42頁途中、ミュンヘンの人形劇とダッハウの降誕劇の見聞）、原注3件とヴォルフ出典の断面図・題字・図中文字を初稿として収録。',
'第1章の原刊42頁途中（Da war gleich die erste Szene des eigentlichen Spieles ein Meisterstück …）'),
'01t':('chapter-01-p040','01t',['chapter-01-p041','chapter-01-p042','chapter-01-p043','chapter-01-p044','chapter-01-p045'],42,46,'chapter-01-p046',
'略標題紙、標題紙、目次、著者序文（原刊VII〜XII頁）全文、序文直後の写真と題字、第1章冒頭（原刊1〜46頁途中、ダッハウおよびミュンヘンの降誕劇の上演まで）、原注3件とヴォルフ出典の断面図・題字・図中文字を初稿として収録。',
'第1章の原刊46頁途中（Der monumentale Typ der alten deutschen Schaubühne …）'),
'01u':('chapter-01-p045','01u',['chapter-01-p046','chapter-01-note-text-04','chapter-01-p047','chapter-01-break-06','chapter-01-p048','chapter-01-p049','chapter-01-p050'],46,51,'chapter-01-p051',
'略標題紙、標題紙、目次、著者序文（原刊VII〜XII頁）全文、序文直後の写真と題字、第1章冒頭（原刊1〜51頁途中、受難劇の伝統と覗き箱の遠近法・脚光への批判まで）、原注4件とヴォルフ出典の断面図・題字・図中文字を初稿として収録。',
'第1章の原刊51頁途中（Und was für große, größte Meister …）'),
'01v':('chapter-01-p050','01v',['chapter-01-p051','chapter-01-p052','chapter-01-p053'],51,53,'chapter-02-heading','略標題紙・標題紙・献辞・序・目次・第1章（原刊1–53頁）を紙面と照合した初稿。','第2章「舞台の目的と様式について」の原刊54頁冒頭（II. Vom Zweck und Stil der Schaubühne）以降は未訳。'),
'02a':('chapter-01-p053','02a',['chapter-02-heading','chapter-02-p001','chapter-02-p002'],None,55,'chapter-02-p003','略標題紙・標題紙・献辞・序・目次・第1章全文（原刊1–53頁）および第2章の最初の二段落（原刊54–55頁途中）の紙面照合済み初稿。','第2章の原刊55頁末段落（Das nächste Mittel, das er dazu bei der Hand hat …）'),
'02b':('chapter-02-p002','02b',['chapter-02-p003','chapter-02-p004','chapter-02-littmann-1904-caption','chapter-02-p005','chapter-02-separator-01'],55,58,'chapter-02-p006','略標題紙・標題紙・献辞・序・目次・第1章全文、第2章の第一の区切り（原刊54–58頁途中）まで、および挿入図版を紙面と照合した初稿。','第2章の原刊58頁途中（Das „Kunstwerk“ an und für sich …）'),
'02c':('chapter-02-separator-01','02c',['chapter-02-p006','chapter-02-note-text-01','chapter-02-p007'],58,62,'chapter-02-p008','略標題紙・標題紙・献辞・序・目次・第1章全文、第2章原刊62頁の末段落直前まで、原注5件と画像3点を紙面と照合した初稿。','第2章の原刊62頁末段落（Der Schritt von jener Theaterform …）'),
'02d':('chapter-02-p007','02d',['chapter-02-p008','chapter-02-p009','chapter-02-separator-02'],62,64,'chapter-02-p010','略標題紙・標題紙・献辞・序・目次・第1章全文、第2章の第二の区切り（原刊64頁途中）まで、原注5件と画像3点を紙面と照合した初稿。','第2章の原刊64頁途中（Wie aber führte der Zweck überhaupt zu einer Bühne?）'),
'02e':('chapter-02-separator-02','02e',['chapter-02-p010','chapter-02-p011','chapter-02-separator-end'],64,66,'chapter-03-heading','略標題紙・標題紙・献辞・序・目次および第1、2章全文（原刊1–66頁）、原注5件と画像3点を紙面と照合した初稿。','第3章「俳優」の原刊67頁冒頭（III. Die Schauspieler）'),
'03a':('chapter-02-separator-end','03a',['chapter-03-heading','chapter-03-p001','chapter-03-p002','chapter-03-p003'],None,69,'chapter-03-p004','略標題紙・標題紙・献辞・序・目次、第1、2章全文および第3章の冒頭3段落（原刊67–69頁途中）、原注5件と画像3点を紙面と照合した初稿。','第3章の原刊69頁末段落（Sie lieben euch, wenn ihr die geistige Kunst …）'),
'03b':('chapter-03-p003','03b',['chapter-03-p004','chapter-03-p005','chapter-03-p006','chapter-03-p007','chapter-03-p008','chapter-03-separator-01','chapter-03-p009'],69,71,'chapter-03-p010','略標題紙・標題紙・献辞・序・目次、第1、2章全文および第3章原刊71頁末まで（俳優の身体と舞踊、引用2場面）、原注5件と画像3点を紙面と照合した初稿。','第3章の原刊72頁冒頭'),
'03c':('chapter-03-p009','03c',['chapter-03-p010','chapter-03-editorial-note-text-01','chapter-03-p011'],71,74,'chapter-03-p012','略標題紙・標題紙・献辞・序・目次、第1、2章全文および第3章原刊74頁途中（マグドレーヌの舞踊とゲーテ引用）までの紙面照合済み初稿。原注5件、訳注1件、画像3点。','第3章の原刊74頁途中（Sie ist Eva, die den Apfel reicht …）'),
'03d':('chapter-03-p011','03d',['chapter-03-p012','chapter-03-p013','chapter-03-p014'],74,76,'chapter-03-p015','略標題紙・標題紙・献辞・序・目次、第1、2章全文および第3章原刊76頁途中までの紙面照合済み初稿。原注5件、訳注1件、画像3点。','第3章の原刊76頁途中（Es gibt kein tragisches Phänomen …）'),
'03e':('chapter-03-p014','03e',['chapter-03-p015','chapter-03-p016'],76,78,'chapter-03-p017','略標題紙・標題紙・献辞・序・目次、第1、2章全文および第3章原刊78頁末までの紙面照合済み初稿。原注5件、訳注1件、画像3点。','第3章の原刊79頁冒頭'),
}
last,prefix,ids,oldpage,endpage,nextid,description,gap=configs[batch]
sec='chapter-'+batch[:2]
assert old['segments'][-1]['id']==last
rows=[r for p in sorted(d.glob(f'fuchs-batch-{prefix}-*.json')) for r in json.loads(p.read_text(encoding='utf-8'))]
assert [row[0] for row in rows]==ids
segs=[]
for id,typ,p,z,de,ja in rows:
    if id=='chapter-03-editorial-note-text-01':
        assert de is None and ja
        segs.append({'id':id,'section_id':sec,'kind':typ,'origin':'translator','source_text':None,'source_languages':[],'source_locations':[loc(p,z)],'translation_ja':Lit(ja),'translation_status':'draft'})
        continue
    assert de.strip() and ja.strip()
    sg={'id':id,'section_id':sec,'kind':typ,'origin':'source','source_text':Lit(de),'source_languages':['de'],'source_locations':[loc(p,z)],'translation_ja':Lit(ja),'translation_status':'draft'}
    if id=='chapter-01-p001':
        deq=de[de.index('„Ich wollte'):]; jaq=ja[ja.index('「楽しみたかった'):]
        sg['attributions']=[{'voice':'quoted_person','source_span':span(de,deq),'translation_span':span(ja,jaq),'evidence_ja':'本文でフックスが匿名の友人の発言として引く。発言者の実名は底本に記されていない。'}]
    if id=='chapter-01-p002':
        sg['annotations']=[{'side':side,'kind':'emphasis','span':span(tx,m)} for side,tx,m in [('source',de,'wie diesen'),('source',de,'gerade'),('translation',ja,'どう'),('translation',ja,'まさに')]]
        sg['annotations'][0]['span']=span(de,'wie')
    if id=='chapter-01-p003':
        deq='Spectatum veniunt, veniunt spectentur et ipsae; Et tacito pectore multa movent'
        jaq='見るために来る。自分たちも見られるために来る。そして声に出さず、胸のうちに多くを思いめぐらせる'
        sg['source_languages'].append('la')
        sg['annotations']=[{'side':'source','kind':'language','language':'la','span':span(de,deq)},{'side':'source','kind':'emphasis','span':span(de,'wir zu bekennen')},{'side':'translation','kind':'emphasis','span':span(ja,'私たちは')}]
        sg['annotations'][1]['span']=span(de,'wir zu bekennen')
        sg['annotations'][1]['span']['end']=sg['annotations'][1]['span']['start']+3
        sg['annotations'][1]['span']['exact']='wir'
        sg['annotations'][2]['span']=span(ja,'私たちはなぜ')
        sg['annotations'][2]['span']['end']=sg['annotations'][2]['span']['start']+5
        sg['annotations'][2]['span']['exact']='私たちは'
        sg['annotations'][2]['span']['end']=sg['annotations'][2]['span']['start']+len('私たちは')
        sg['attributions']=[{'voice':'quoted_person','name_ja':'オウィディウス','name_original':'Ovidius','source_span':span(de,deq),'translation_span':span(ja,jaq),'evidence_ja':'原著はローマ女性をめぐるオウィディウスの言葉を概略として引く。引用文は原著表記。'}]
    emphases={
        'chapter-01-p011':[('Geschmack','趣味'),('Handeln','行動')],
        'chapter-01-p013':[('gegen die Literatur','文学の反対を押し切って'),('technische Präzisionsarbeit','技術上の精密な仕事'),('praktischen Lebensbedürfnisse','生活の実際上の必要'),('künstlerische Präzisionsarbeit','芸術上の精密な仕事'),('seelischen Verlangen','心の求め'),('entsprechend präziser','それに見合って精密な'),('so anspruchsvoll, daß','要求が高くなり'),('jedesmal versagt','毎度うまく働かない'),('im Prinzip falsch','原理からして設計が誤っている')],
        'chapter-01-p014':[('aller Gesellschaftskreise','あらゆる社会集団'),('aller Berufe','あらゆる職業'),('aller Kategorien','どの分野でも')],
        'chapter-01-p015':[('jeden Standes','どの身分にも'),('jeder Berufsart','どの職種にも'),('endlich „unser“ Theater','ようやく「私たちの」劇場')],
        'chapter-01-p012':[('die ist die beste, von der man am wenigsten spricht','最も話題にのぼらないのが、いちばんよい')],
    }
    if id in emphases:
        sg['annotations']=[{'side':side,'kind':'emphasis','span':span(tx, pair[num])} for pair in emphases[id] for num,(side,tx) in enumerate([('source',de),('translation',ja)])]
    if id=='chapter-01-p015':
        remarks=[
            ('nun haben wir endlich „unser“ Theater!','ようやく「私たちの」劇場ができた！','著者が芸術家劇場で会った観客たちの言葉として引く。'),
            ('„Wenn man im Künstlertheater war, kann man solche Dekorationen überhaupt nicht mehr sehen.“','「芸術家劇場へ行ったことがあると、あんな舞台装飾にはもうまったく堪えられない」','ホテル支配人が宿泊客の言葉として著者に伝えたもの。'),
            ('„Sie soll der Teufel holen! Sie haben uns bloß das Publikum verwöhnt!“','「ちくしょう！　あなたはうちの観客をぜいたくにしただけじゃないか！」','同席したドイツの大劇場の責任者の言葉。底本に名前はない。'),
        ]
        sg['attributions']=[{'voice':'quoted_person','source_span':span(de,left),'translation_span':span(ja,right),'evidence_ja':ev} for left,right,ev in remarks]
    if id=='chapter-01-p018':
        a=de[de.index('„Ein großer dramatischer Dichter'):de.index('“ Daß er unbedingt')+1]
        b=ja[ja.index('「偉大な劇作家は、創作力'):ja.index('。」ゲーテが全面的')+2]
        sg['attributions']=[{'voice':'quoted_person','name_ja':'ヨハン・ヴォルフガング・フォン・ゲーテ','name_original':'Johann Wolfgang von Goethe','source_span':span(de,a),'translation_span':span(ja,b),'evidence_ja':'エッカーマン『ゲーテとの対話』1827年4月1日の所載箇所を照合。フックスの版では一部省略・句読点異同があり、引用はフックスの原刊の範囲・表記のまま。比較先：https://projekt-gutenberg.org/authors/johann-peter-eckermann/books/johann-peter-eckermann-gespraeche-mit-goethe/chapter/265/'}]
    if id=='chapter-01-p022':
        a=de[de.index('„Da ist Poesie'):de.index('“ In der Tat')+1]
        b=ja[ja.index('「そこには詩があり'):ja.index('。」実際、舞台')+2]
        sg['attributions']=[{'voice':'quoted_person','name_ja':'ヨハン・ヴォルフガング・フォン・ゲーテ','name_original':'Johann Wolfgang von Goethe','source_span':span(de,a),'translation_span':span(ja,b),'evidence_ja':'エッカーマン『ゲーテとの対話』1825年3月22日の所載箇所を照合。全体を引かず留めた原刊フックスの範囲・語形（anderen など）のまま。比較先：https://projekt-gutenberg.org/authors/johann-peter-eckermann/books/johann-peter-eckermann-gespraeche-mit-goethe/chapter/249/'}]
    if id=='chapter-01-p028':
        sg['attributions']=[]
        quotes=[
          ('„Schiller hatte den guten Gedanken, ein eigenes Haus für die Tragödie zu bauen“','「シラーには、悲劇のために専用の劇場を建てるという、よい考えがあった」','1909年版がゲーテの発言として引用。原典内の箇所は未照合。'),
          ('„Denn nicht allein, was auf dem Theater, sondern auch was vonseiten der bildenden Kunst geleistet worden, wäre wieder zu beleben und zu benützen“','「なぜなら、舞台で成し遂げられたことばかりでなく、造形芸術の側で成し遂げられたことも、よみがえらせ、生かすべきなのだから」','1909年版は1815年5月のゲーテ「『プロセルピナ』について」を出典とする。'),
          ('„zu diesem Endzwecke verbinden wollten, in dem die Talente des Landschaftsmalers und Architekten vereinigt angesprochen werden.“','「この最終目的のために協力していただきたい。そこでは風景画家と建築家の才能が一つになって求められるのである。」','同じくゲーテ「『プロセルピナ』について」からの引用。'),
        ]
        for a,b,ev in quotes:
            sg['attributions'].append({'voice':'quoted_person','name_ja':'ヨハン・ヴォルフガング・フォン・ゲーテ','name_original':'Johann Wolfgang von Goethe','source_span':span(de,a),'translation_span':span(ja,b),'evidence_ja':ev})
    if id=='chapter-01-p031':
        sg['annotations']=[{'side':side,'kind':'emphasis','span':span(tx,phrase)} for side,tx,phrase in [('source',de,'zahlreiches'),('translation',ja,'多くの')]]
    if id=='chapter-01-p033':
        ds=de[de.index('„Ich hasse'):de.index('“ *)')+1]
        js=ja[ja.index('「私は近代'):ja.index('」［*］')+1]
        sg['attributions']=[{'voice':'quoted_person','name_ja':'アンゼルム・フォイエルバッハ','name_original':'Anselm Feuerbach','source_span':span(de,ds),'translation_span':span(ja,js),'evidence_ja':'本文が画家アンゼルム・フォイエルバッハの発言として引用。正本に原注の出典を保持。'}]
    if id=='chapter-01-p036':
        ds=de[de.index('Kurz in München'):de.index('als irgend wo anders')].rstrip()
        js=ja[ja.index('要するに、'):ja.rindex('のである。')+len('のである。')]
        sg['annotations']=[{'side':'source','kind':'emphasis','span':span(de,ds)},{'side':'translation','kind':'emphasis','span':span(ja,js)}]
    if id=='chapter-01-p037':
        pairs=[('volkstümlichen','民衆の舞台'),('Singspielhallen','歌芝居小屋'),('„Papa“ Geis','〈おやじ〉ガイス'),('alte Marionettentheater','昔ながらの操り人形芝居'),('„Papa“ Schmidt','〈おやじ〉シュミット'),('Graf Pocci','ポッチ伯爵'),('Paul Brann','パウル・ブラン'),('Marionettentheater Münchener Künstler','ミュンヘン芸術家の操り人形劇場')]
        sg['annotations']=[{'side':side,'kind':'emphasis','span':span(tx,phrase)} for pair in pairs for side,tx,phrase in [('source',de,pair[0]),('translation',ja,pair[1])]]
    if id=='chapter-01-p038':
        sg['annotations']=[{'side':'source','kind':'emphasis','span':span(de,'Krippenspiele')},{'side':'translation','kind':'emphasis','span':span(ja,'降誕劇')}]
    if id=='chapter-01-note-text-03':
        pairs=[('„Bitteres Leyden','「肉となった神の御子','初出台本の標題。アウグスト・ハルトマンを介した孫引き。'),('„Die von Neydt','「妬みと嫉妬','市民による芝居台本の標題。アウグスト・ハルトマンを介した孫引き。')]
        sg['attributions']=[]
        for start,trans,ev in pairs:
            n=de.index(start);m=ja.index(trans)
            ds=de[n:de.index('“',n)+1];js=ja[m:ja.index('」',m)+1]
            sg['attributions'].append({'voice':'quoted_person','source_span':span(de,ds),'translation_span':span(ja,js),'evidence_ja':ev})
    if id=='chapter-01-p043':
        sg['annotations']=[{'side':'source','kind':'emphasis','span':span(de,'durch das Publikum')},{'side':'translation','kind':'emphasis','span':span(ja,'観客の真ん中を通って')}]
    if id=='chapter-01-p045':
        pairs=[('Falckenberg','ファルケンベルク'),('Stavenhagen','シュターフェンハーゲン'),('Schreyögg','シュライエック')]
        sg['annotations']=[{'side':side,'kind':'emphasis','span':span(tx,phrase)} for pair in pairs for side,tx,phrase in [('source',de,pair[0]),('translation',ja,pair[1])]]
    if id=='chapter-01-p046':
        parts=[('„Das Münchener Oktoberfest ist vielleicht berufen, das erste große Geschichtstheater','「ミュンヘンの十月祭は、最初の大規模な歴史劇場'),('aufzurichten. Die Genossenschaften der bildenden Künste, die Universität mit den Schulen gäben den Kern der Kraft im Geiste und Talente her.“','を建てる使命を持つのかもしれない。造形芸術の団体と大学、それに各学校が、精神と才能の面で、力の中核となるだろう。」')]
        sg['attributions']=[{'voice':'quoted_person','name_ja':'エドゥアルト・デーフリエント','name_original':'Eduard Devrient','source_span':span(de,ds),'translation_span':span(ja,js),'evidence_ja':'フックスが引用するデーフリエント『オーバーアマーガウの受難劇と新しい時代におけるその意義』1851年。括弧内の第三人称による補足はフックス。書誌 https://www.leo-bw.de/en/detail/-/Detail/details/DOKUMENT/bsz_swb/1170880150/'} for ds,js in parts]
    if id=='chapter-01-p050':
        parts=[('„Das ist etwas für Böcklin, der allein hat die richtige Phantasie dazu.“','「これはベックリン向きだ。これにふさわしい想像力は、彼にしかない。」','リヒャルト・ワーグナー','Richard Wagner'),('„technische Ansprüche, die Böcklin für künstlerisch unerfüllbar hielt“','「ベックリンから見れば、芸術として実現できない技術上の要求」','フリッツ・フォン・オスティーニ','Fritz von Ostini')]
        sg['attributions']=[{'voice':'quoted_person','name_ja':jj,'name_original':oo,'source_span':span(de,ds),'translation_span':span(ja,js),'evidence_ja':'Fritz von Ostini, Böcklin (1904), 原刊76–78頁の記述と、フックスの1905年版『未来の舞台』27頁にある原注で照合。フックスの1909年版の字句を保持。 https://archive.org/details/bocklin00osti_0'} for ds,js,jj,oo in parts]
    if id=='chapter-01-wolff-section-caption':
        sg['source_locations']=[plate_leaf(51)]
    if id=='chapter-02-p001':
        sg['attributions']=[{'voice':'quoted_person','name_ja':'ルドルフ・フォン・イェーリング','name_original':'Rudolph von Jhering','source_span':span(de,'„Der Zweck im Recht.“'),'translation_span':span(ja,'『法における目的』'),'evidence_ja':'法学者の名は本文には出ない。原刊1877年の第1巻の刊本で著者と書名を照合。この書名のみを帰属対象とする。https://iurisprudentia.online/de/collections/jhering/documents/crowd/6110'}]
    if id=='chapter-02-littmann-1904-caption':
        sg['source_locations']=[plate_leaf(77)]
    if id=='chapter-02-p003':
        sg['annotations']=[{'side':'source','kind':'emphasis','span':span(de,'Tanz')},{'side':'translation','kind':'emphasis','span':span(ja,'舞踊')}]
    if id=='chapter-02-p004':
        sg['annotations']=[{'side':'source','kind':'emphasis','span':span(de,'Tonfolgen')},{'side':'translation','kind':'emphasis','span':span(ja,'音の連なり')}]
    if id=='chapter-02-p005':
        pairs=[('ein bewegliches Relief','動く浮彫り'),('eins ist','一つである'),('erlebt','体験して'),('der Zustand des dramatischen Erlebens ist die maßgebende Wahrheit','劇を体験している状態こそ、基準となる真実である')]
        sg['annotations']=[{'side':side,'kind':'emphasis','span':span(tx,phrase)} for pair in pairs for side,tx,phrase in [('source',de,pair[0]),('translation',ja,pair[1])]]
        refs=[('Hippolyte Taine','イポリット・テーヌ','„Sie formt den Menschen','Schauspieler zu machen.“','「それは合唱隊によって','みずからの使命とする。」','原刊はH. Taineとして引用。仏語原著の箇所は未照合のため、原刊の独文から訳した。'),('Adolf von Hildebrand','アドルフ・フォン・ヒルデブラント','„der Zustand','Wahrheit,“','「劇を体験している','真実である」','同名の彫刻家による Gesammelte Aufsätze (1919) 72頁再録の実物で照合。接続語や句読点の違いはフックスの版のとおり。 https://archive.org/details/gesammelteaufsat00hild')]
        sg['attributions']=[]
        for o,n,ds,de1,js,je,ev in refs:
            i=de.index(ds);j=ja.index(js)
            sg['attributions'].append({'voice':'quoted_person','name_ja':n,'name_original':o,'source_span':span(de,de[i:de.index(de1,i)+len(de1)]),'translation_span':span(ja,ja[j:ja.index(je,j)+len(je)]),'evidence_ja':ev})
    if id=='chapter-02-p006':
        qde=de[:de.rfind(' *)')]
        qja=ja[:ja.rfind('［*］')]
        sg['attributions']=[{'voice':'quoted_person','name_ja':'ゲオルク・フックス','name_original':'Georg Fuchs','source_span':span(de,qde),'translation_span':span(ja,qja),'evidence_ja':'原注が拙著『ドイツの形』10頁からの再録と示す。原刊に閉じかぎのみあるため、日本語訳では外側のかぎを段落冒頭にも補った。書誌 https://ndlsearch.ndl.go.jp/books/R100000136-I1971149384850756280'}]
    if id in ('chapter-02-p006','chapter-02-p007'):
        def sub(tx,whole,part):
            i=tx.index(whole)+whole.index(part)
            return {'start':i,'end':i+len(part),'exact':part}
        if id=='chapter-02-p006':
            ds=[('ein Mensch zu dem „Kunstwerk“ in Wechselbeziehung',None),('„Erlebnis“','Erlebnis'),('sondern ist Bewegung','Bewegung')]
            ts=[('人が『芸術作品』と互いに働きかけ合い',None),('『体験』','体験'),('主体でもなく、動き','動き')]
        else:
            ds=[('Erlebnis vor','Erlebnis'),('auf der Bühne vorgeht','auf'),('künstlerische Realität','künstlerische'),('der Zuschauer ist','Zuschauer'),('anders erlebt','anders'),('Bewegungsform erlebt wird','erlebt'),('alles bei','alles'),('schlechthin alles','alles'),('wichtigsten auszulesen','wichtigsten'),('beides nötig','beides')]
            ts=[('舞台の前での体験','体験'),('舞台の上で起こること','上'),('芸術上の現実','芸術上の'),('観客のなかである','観客'),('違ったふうにそれを体験する','違ったふうに'),('形として体験される瞬間','体験される'),('すべて、文字どおり','すべて'),('文字どおりすべて','すべて'),('最も重要なもの',None),('どちらも必要','どちらも')]
        sg['annotations']=[{'side':side,'kind':'emphasis','span':sub(tx,whole,part or whole)} for side,tx,groups in [('source',de,ds),('translation',ja,ts)] for whole,part in groups]
    if id=='chapter-02-p008':
        sg['annotations']=[{'side':'source','kind':'emphasis','span':span(de,'Existenzfrage')},{'side':'translation','kind':'emphasis','span':span(ja,'存立できるかどうかという問題')}]
    if id=='chapter-03-p003':
        ds='„Wohl tausend Herzen schwellen mir im Busen!“'
        ts='「千の心がわが胸にみなぎる！」'
        sg['attributions']=[{'voice':'quoted_person','name_ja':'ウィリアム・シェイクスピア','name_original':'William Shakespeare','source_span':span(de,ds),'translation_span':span(ja,ts),'evidence_ja':'『リチャード三世』第5幕第3場リチャードの台詞。A. W. シュレーゲル訳と照合（フックスは一行を引き、終止を感嘆符にする）https://www.gutenberg.org/cache/epub/6924/pg6924-images.html 。英語の該当位置は Folger 5.3.369 https://www.folger.edu/explore/shakespeares-works/richard-iii/read/5/3/ 。'}]
    if id in ('chapter-03-p006','chapter-03-p007'):
        ds=de.split(': ',1)[1]
        ts=ja.split('　',1)[1]
        sg['attributions']=[{'voice':'quoted_person','name_ja':'ウィリアム・シェイクスピア','name_original':'William Shakespeare','source_span':span(de,ds),'translation_span':span(ja,ts),'evidence_ja':'『ハムレット』第3幕第1場。A. W. シュレーゲル訳の1891年版と照合。フックスはso vielをso vielen、句読点等も異にするため底本どおり。 https://de.wikisource.org/wiki/Hamlet/Dritter_Aufzug 。英語は Folger https://www.folger.edu/explore/shakespeares-works/hamlet/read/3/1/ 。'}]
    if id in ('chapter-03-p010','chapter-03-p011'):
        if id=='chapter-03-p010':
            refs=[('„Unbetretenen, nicht zu Betretenden“','「誰も足を踏み入れたことがなく、踏み入れられないところ」','ゲーテ『ファウスト』第二部・第一幕「暗い廊下」6222–6223行、メフィストフェレスの台詞。フックスは文中で格変化させて引く。 https://v1-3.faustedition.net/print/faust.30'),('„Was im Labyrinth der Brust wandelt durch die Nacht“','「胸の迷宮の中を夜通しさまようもの」','ゲーテ「月に寄せて」末尾の言葉をフックスが組み替えて引く。原詩は「胸の迷宮を／夜にさまよう」の語順と前置詞。 https://de.wikisource.org/wiki/An_den_Mond')]
        else:
            refs=[('„Alles Vergängliche ist nur ein Gleichnis.“','「移ろうものはすべて、ただのたとえにすぎない。」','ゲーテ『ファウスト』第二部末尾「神秘の合唱」、12104–12105行。フックスは散文中に一文で引用。 https://de.wikisource.org/wiki/Faust_-_Der_Tragödie_zweiter_Teil')]
        sg['attributions']=[{'voice':'quoted_person','name_ja':'ヨハン・ヴォルフガング・フォン・ゲーテ','name_original':'Johann Wolfgang von Goethe','source_span':span(de,dq),'translation_span':span(ja,jq),'evidence_ja':ev} for dq,jq,ev in refs]
    if id in ('chapter-03-p012','chapter-03-p013','chapter-03-p014'):
        refs={
         'chapter-03-p012':[
            ('„zur Rechten der Kraft“','「全能の方の右に」','イエス','Jesus','マタイ福音書26:64とマルコ福音書14:62に同じ句がある。 https://www.die-bibel.de/bibel/LU12/MAT.26'),
            ('„Das Schaudern ist der Menschheit bestes Teil.“','「身が震えることこそ、人間が持つ最上のものだ。」','ヨハン・ヴォルフガング・フォン・ゲーテ','Johann Wolfgang von Goethe','『ファウスト』第二部・第一幕「暗い廊下」6272行、ファウストの台詞。 https://v1-3.faustedition.net/print/faust.30')],
         'chapter-03-p013':[('„Alle Wohlgerüche Arabiens . . .“','「アラビアじゅうの香りを集めても……」','ウィリアム・シェイクスピア','William Shakespeare','『マクベス』第5幕第1場のマクベス夫人の台詞冒頭。訳語と省略はフックス版による。 https://www.folger.edu/explore/shakespeares-works/macbeth/read/5/1/')],
         'chapter-03-p014':[('„Himmelhoch jauchzend — zu Tode betrübt“','「天にも昇る歓び、死ぬほどの悲しみ」','ヨハン・ヴォルフガング・フォン・ゲーテ','Johann Wolfgang von Goethe','『エグモント』第3幕のクレールヒェンの歌。ゲーテの戯曲のzum Todeと異なるので、フックスのzu Todeを保持。 https://www.goethezeitportal.de/wissen/illustrationen/johann-wolfgang-von-goethe/illustrationen-zu-goethes-egmont.html')],
        }[id]
        sg['attributions']=[{'voice':'quoted_person','name_ja':n,'name_original':o,'source_span':span(de,dq),'translation_span':span(ja,jq),'evidence_ja':ev} for dq,jq,n,o,ev in refs]
    if id=='chapter-03-p016':
        ds=[('„Die griechische Kunst ist nicht denkbar ohne die griechische Gymnastik“','「ギリシアの体育なしに、ギリシアの芸術は考えられない」'),('„Auch in unserem Volke fehlt es nicht','「私たちの民衆にも、真に民衆に固有の')]
        qq=[]
        for i,(dq,jq) in enumerate(ds):
            if i:
                c=de.index(dq); dq=de[c:de.index('emporführen kann.“',c)+len('emporführen kann.“')]
                c=ja.index(jq); jq=ja[c:ja.index('達しうるかがわかる。」',c)+len('達しうるかがわかる。」')]
            qq.append({'voice':'quoted_person','name_ja':'アドルフ・フルトヴェングラー','name_original':'Adolf Furtwängler','source_span':span(de,dq),'translation_span':span(ja,jq),'evidence_ja':'1909年版のフックスがフルトヴェングラーとして引用。考古学者アドルフ・フルトヴェングラー（1853–1907）の同主題の著作 Die Bedeutung der Gymnastik in der griechischen Kunst（1905年）は当時のミュンヘン大学の著作記録 https://epub.ub.uni-muenchen.de/13629/1/lmu_chronik_1905_06.pdf にある。原掲載頁は未照合。'})
        sg['attributions']=qq
    segs.append(sg)
section={'id':sec,'parent_id':None,'kind':'chapter','origin':'source','heading_segment_ids':[sec+'-heading'],'source_locations':[loc({'chapter-01':1,'chapter-02':54,'chapter-03':67}[sec],endpage)]}
sc=old['scope']
if sec not in sc['included'][0]['section_ids']:sc['included'][0]['section_ids'].append(sec)
sc['included'][0]['description_ja']=description
sc['known_gaps'][0]['description_ja']=f'{gap}から全9章と付録の末尾まで未訳。次の本文の固定IDは {nextid}。第三者の寄稿・引用と図版は帰属・権利を別に調査する。'
a,b,c,asset_start=(s.index('\n'+w+':\n') for w in ('scope','sections','segments','assets'))
e=s.index('\nnotes:\n') if '\nnotes:\n' in s else asset_start
ss=s[b+1:c+1]
if oldpage is None:
    ss+=dump('sections',[section]).split('\n',1)[1]
else:
    assert old['sections'][-1]['id']==sec
    token='  - id: "'+sec+'"'
    ss0,ss1=ss.rsplit(token,1)
    oldloc=f'printed_page_end: "{oldpage}"'
    assert ss1.count(oldloc)==1
    ss=ss0+token+ss1.replace(oldloc,f'printed_page_end: "{endpage}"')
extra=set()
tail=s[e+1:]
part=''
if batch=='01p':
    ps,se,cp=segs
    note={'id':'chapter-01-note-01','origin':'author','label':'*)','form':'footnote','source_locations':se['source_locations'],'body':[{'segment_id':se['id']}]}
    ref={'id':'chapter-01-note-ref-01','kind':'note','origin':'source','from':{'segment_id':ps['id'],'source_span':span(ps['source_text'],'*)'),'translation_span':span(ps['translation_ja'],'［*］')},'to':{'type':'note','id':note['id']},'status':'verified'}
    asset={'id':'asset-wolff-lauchstaedt-section','status':'planned','path':'assets/fuchs-revolution-of-the-theatre/wolff-lauchstaedt-section.jpg','media_type':'image/jpeg','rights':{'status':'unknown','note_ja':'1909年版原刊32–33頁の間の無頁番号の図版。G. ヴォルフの1908年刊本からの転載と題字が示す。図自体の作者・権利は未確定。'},'source_locations':cp['source_locations']}
    figure={'id':'figure-wolff-lauchstaedt-section','asset_id':asset['id'],'caption_ja':None,'caption_segment_ids':[cp['id']],'alt_ja':'ゲーテ劇場の長手方向の断面。客席の床の傾きと、舞台前後の建物の高さが見える。','placement':{'anchor_type':'segment','anchor_id':cp['id'],'position':'before'},'required':True,'description_ja':'無頁番号の図版は原刊32頁と33頁の間に挿入される。連続する本文段落は分割せず、正本では当該本文の後ろに図版・題字単位を置く。'}
    part=dump('notes',old.get('notes',[])+[note])+dump('references',old.get('references',[])+[ref])
    tail=dump('assets',old['assets']+[asset])+dump('figures',old['figures']+[figure])+s[s.index('workflow:\n',e+1):]
    sc['known_gaps'].append({'source_id':'uoft-1909','description_ja':'原刊32–33頁間のG. ヴォルフ出典の断面図は題字のみ収録。図の画像は個別の権利・帰属調査を経てから配置する。','figure_ids':[figure['id']]})
    extra={'assets','figures','notes','references'}
if batch=='01r':
    ps,se=segs[2:4]
    assert ps['id']=='chapter-01-p033' and se['id']=='chapter-01-note-text-02'
    note={'id':'chapter-01-note-02','origin':'author','label':'*)','form':'footnote','source_locations':se['source_locations'],'body':[{'segment_id':se['id']}]}
    ref={'id':'chapter-01-note-ref-02','kind':'note','origin':'source','from':{'segment_id':ps['id'],'source_span':span(ps['source_text'],'*)'),'translation_span':span(ps['translation_ja'],'［*］')},'to':{'type':'note','id':note['id']},'status':'verified'}
    part=dump('notes',old['notes']+[note])+dump('references',old['references']+[ref])
    tail=s[asset_start+1:]
    extra={'notes','references'}
if batch=='01s':
    ps,se=segs[3:5]
    assert ps['id']=='chapter-01-p038' and se['id']=='chapter-01-note-text-03'
    note={'id':'chapter-01-note-03','origin':'author','label':'*)','form':'footnote','source_locations':se['source_locations'],'body':[{'segment_id':se['id']}]}
    ref={'id':'chapter-01-note-ref-03','kind':'note','origin':'source','from':{'segment_id':ps['id'],'source_span':span(ps['source_text'],'*)'),'translation_span':span(ps['translation_ja'],'［*］')},'to':{'type':'note','id':note['id']},'status':'verified'}
    part=dump('notes',old['notes']+[note])+dump('references',old['references']+[ref])
    tail=s[asset_start+1:]
    extra={'notes','references'}
if batch=='01u':
    ps,se=segs[:2]
    assert ps['id']=='chapter-01-p046' and se['id']=='chapter-01-note-text-04'
    note={'id':'chapter-01-note-04','origin':'author','label':'*)','form':'footnote','source_locations':se['source_locations'],'body':[{'segment_id':se['id']}]}
    ref={'id':'chapter-01-note-ref-04','kind':'note','origin':'source','from':{'segment_id':ps['id'],'source_span':span(ps['source_text'],'*)'),'translation_span':span(ps['translation_ja'],'［*］')},'to':{'type':'note','id':note['id']},'status':'verified'}
    part=dump('notes',old['notes']+[note])+dump('references',old['references']+[ref])
    tail=s[asset_start+1:]
    extra={'notes','references'}
if batch=='02b':
    cp=segs[2]
    assert cp['id']=='chapter-02-littmann-1904-caption'
    a3=json.loads((d/'fuchs-littmann-asset.json').read_text(encoding='utf8'))
    ft={'id':'figure-littmann-theatre-section-1904','asset_id':a3['id'],'caption_ja':None,'caption_segment_ids':[cp['id']],'alt_ja':'左側に段状の客席、右側に浅い舞台と背後の建物がある劇場の断面。','placement':{'anchor_type':'segment','anchor_id':cp['id'],'position':'before'},'required':True,'description_ja':'無頁番号、原刊56–57頁間の挿入図版。二頁に連続する本文を分けず、その段落の直後に配置。'}
    tail=s[e+1:asset_start+1]+dump('assets',old['assets']+[a3])+dump('figures',old['figures']+[ft])+s[s.index('workflow:\n',asset_start+1):]
    extra={'assets','figures'}
if batch=='02c':
    ps,se=segs[:2]
    assert ps['id']=='chapter-02-p006' and se['id']=='chapter-02-note-text-01'
    note={'id':'chapter-02-note-01','origin':'author','label':'*)','form':'footnote','source_locations':se['source_locations'],'body':[{'segment_id':se['id']}]}
    ref={'id':'chapter-02-note-ref-01','kind':'note','origin':'source','from':{'segment_id':ps['id'],'source_span':span(ps['source_text'],'*)'),'translation_span':span(ps['translation_ja'],'［*］')},'to':{'type':'note','id':note['id']},'status':'verified'}
    part=dump('notes',old['notes']+[note])+dump('references',old['references']+[ref])
    tail=s[asset_start+1:]
    extra={'notes','references'}
if batch=='03c':
    ps,se=segs[:2]
    assert ps['id']=='chapter-03-p010' and se['id']=='chapter-03-editorial-note-text-01'
    note={'id':'chapter-03-editorial-note-01','origin':'translator','label':'訳注','form':'footnote','source_locations':se['source_locations'],'body':[{'segment_id':se['id']}]}
    ref={'id':'chapter-03-editorial-ref-01','kind':'note','origin':'translator','from':{'segment_id':ps['id'],'source_span':span(ps['source_text'],'die leichte Hysterie, welche die Aerzte an ihr diagnostiziert haben'),'translation_span':span(ps['translation_ja'],'医師たちが彼女に軽いヒステリーがあると診断したということ')},'to':{'type':'note','id':note['id']},'status':'verified'}
    part=dump('notes',old['notes']+[note])+dump('references',old['references']+[ref])
    tail=s[asset_start+1:]
    extra={'notes','references'}
out=s[:a+1]+dump('scope',sc)+ss+s[c+1:e+1]+dump('segments',segs).split('\n',1)[1]+part+tail
new=yaml.safe_load(out)
for k in old.keys()-{'scope','sections','segments'}-extra: assert old[k]==new[k],k
assert new['segments'][:-len(ids)]==old['segments'] and new['sections'][-1]==section
tmp=d/f'fuchs-validate-{batch}.yaml'
tmp.write_text(out,encoding='utf-8',newline='\n')
subprocess.run([sys.executable,str(val),'--root',str(f.parent),str(tmp)],check=True)
assert f.read_bytes()==raw,'Concurrent modification'
f.write_bytes(tmp.read_bytes())
print(json.dumps({'total':len(new['segments']),'last':new['segments'][-1]['id'],'next':nextid,'sha256':hashlib.sha256(f.read_bytes()).hexdigest()}))
