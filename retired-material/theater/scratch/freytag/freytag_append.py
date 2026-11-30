import hashlib,json,pathlib,sys,copy,re,subprocess,yaml
from collections import Counter
from argparse import ArgumentParser
d=pathlib.Path(__file__).parent
root=pathlib.Path(__file__).resolve().parents[7]
f=(pathlib.Path(__file__).resolve().parents[2] / 'drafts/freytag/freytag-technique-of-drama-de-ja.yaml')
val=(pathlib.Path(__file__).resolve().parents[5] / 'book-sources/translated-yaml/scripts/translation_yaml.py')
m=json.loads((pathlib.Path(r'[local-path]')/'freytag-manifest.json').read_text(encoding='utf-8'))
class Literal(str): pass
class Quote(str): pass
class Dumper(yaml.SafeDumper):
    def ignore_aliases(self, data): return True
    def increase_indent(self,flow=False,indentless=False):
        return super().increase_indent(flow,False)
Dumper.add_representer(Literal,lambda d,v:d.represent_scalar('tag:yaml.org,2002:str',v,style='|'))
Dumper.add_representer(Quote,lambda d,v:d.represent_scalar('tag:yaml.org,2002:str',v,style='"'))
def quote(o):
    if isinstance(o,Literal):return o
    if isinstance(o,str):return Quote(o)
    if isinstance(o,list):return [quote(x) for x in o]
    if isinstance(o,dict):return {k:quote(v) for k,v in o.items()}
    return o
def part(k,v):
    yd=yaml.dump(quote({k:v}),Dumper=Dumper,allow_unicode=True,width=100000,sort_keys=False,line_break='\n')
    return yd.partition('\n')[2]
def get_loc(p,end):
    service=m['sequences'][0]['canvases'][p+11]['images'][0]['resource']['service']['@id']
    loc={'source_id':'erara-1863','precision':'page','url':'https://www.e-rara.ch/zuz/content/zoom/'+service.rsplit('/',1)[-1],'printed_page':str(p)}
    if end!=p:loc['printed_page_end']=str(end)
    return loc
def make_span(s,t):
    x=s.index(t)
    return {'start':x,'end':x+len(t),'exact':t}
def assemble(id):
    rows=[]
    for p in sorted((d).glob(f'freytag-batch-section-{id}-*.json')):
        rows.extend(json.loads(p.read_text(encoding='utf-8')))
    if not rows:raise RuntimeError('No translated rows')
    return rows
def section(id,parent,kind,heading,begin,end):
    return {'id':id,'parent_id':parent,'kind':kind,'origin':'source','heading_segment_ids':[heading],'source_locations':[get_loc(begin,end)]}
EXTEND={'03b':{'chapter-01-section-03':('28','32')}}
EXTEND['03c']={'chapter-01-section-03':('32','37')}
EXTEND['03d']={'chapter-01-section-03':('37','40')}
EXTEND['03e']={'chapter-01-section-03':('40','43')}
EXTEND['04b']={'chapter-01-section-04':('47','51')}
EXTEND['04c']={'chapter-01-section-04':('51','53')}
EXTEND['06b']={'chapter-01-section-06':('61','64')}
EXTEND['06c']={'chapter-01-section-06':('64','68')}
EXTEND['06d']={'chapter-01-section-06':('68','73')}
EXTEND['07b']={'chapter-01-section-07':('78','81')}
EXTEND['07c']={'chapter-01-section-07':('81','85')}
EXTEND['07d']={'chapter-01-section-07':('85','90')}
EXTEND['2-01b']={'chapter-02-section-01':('94','96')}
EXTEND['2-01c']={'chapter-02-section-01':('96','99')}
PYRAMID={'asset':{'id':'pyramid-first-edition','status':'planned','path':'assets/freytag-technique-of-drama/pyramid-first-edition.jpg','media_type':'image/jpeg','rights':{'status':'public_domain','evidence_url':'https://doi.org/10.3931/e-rara-101698','attribution':'Zentralbibliothek Zürich, CFM K 65, p. 100 / e-rara','note_ja':'フライタークが1863年初版に載せた図。e-raraでPublic Domain Mark。図の範囲を公式IIIFから確認したが、公開用の正規画像は未配置。'},'source_locations':[{**get_loc(100,100),'url':'https://www.e-rara.ch/i3f/v20/28071102/285,1402,220,220/full/0/default.jpg'}]},'figure':{'id':'freytag-pyramid','asset_id':'pyramid-first-edition','caption_ja':None,'text_segment_ids':['chapter-02-section-02-pyramid-labels'],'alt_ja':'線は左下aから左斜面bを経て頂点cまで上がり、右斜面dを経て右下eまで下がる。aは導入、bは上昇、cは頂点、dは下降または転換、eは破局。','placement':{'anchor_type':'segment','anchor_id':'chapter-02-section-02-p002','position':'before'},'required':True,'description_ja':'著者の五部構成図。原版右下の e は印刷がかすれているため、同頁の本文の列挙でも確認した。'},'gap':{'source_id':'erara-1863','description_ja':'原刊100頁の五部構成図は図中文字と位置を初稿に収録。公開用の図版アセットは未配置。','figure_ids':['freytag-pyramid']}}
EXTEND['2-02b']={'chapter-02-section-02':('101','104')}
EXTEND['2-02c']={'chapter-02-section-02':('104','106')}
EXTEND['2-02d']={'chapter-02-section-02':('106','108')}
EXTEND['2-02e']={'chapter-02-section-02':('108','111')}
EXTEND['2-02f']={'chapter-02-section-02':('111','112')}
EXTEND['2-02g']={'chapter-02-section-02':('112','114')}
EXTEND['2-02h']={'chapter-02-section-02':('114','116')}
EXTEND['2-02i']={'chapter-02-section-02':('116','118')}
EXTEND['2-02j']={'chapter-02-section-02':('118','120')}
EXTEND['2-03b']={'chapter-02-section-03':('123','125')}
EXTEND['2-03c']={'chapter-02-section-03':('125','127')}
EXTEND['2-03d']={'chapter-02-section-03':('127','129')}
EXTEND['2-03e']={'chapter-02-section-03':('129','131')}
EXTEND['2-03f']={'chapter-02-section-03':('131','134')}
EXTEND['2-03g']={'chapter-02-section-03':('134','135')}
EXTEND['2-03h']={'chapter-02-section-03':('135','137')}
EXTEND['2-03i']={'chapter-02-section-03':('137','139')}
EXTEND['2-03j']={'chapter-02-section-03':('139','141')}
EXTEND['2-03k']={'chapter-02-section-03':('141','143')}
EXTEND['2-03l']={'chapter-02-section-03':('143','146')}
EXTEND['2-03m']={'chapter-02-section-03':('146','150')}
EXTEND['2-03n']={'chapter-02-section-03':('150','154')}
EXTEND['2-03o']={'chapter-02-section-03':('154','156')}
EXTEND['2-04b']={'chapter-02-section-04':('159','161')}
EXTEND['2-04c']={'chapter-02-section-04':('161','163')}
EXTEND['2-04d']={'chapter-02-section-04':('163','165')}
EXTEND['2-05b']={'chapter-02-section-05':('168','171')}
EXTEND['2-05c']={'chapter-02-section-05':('171','173')}
EXTEND['2-05d']={'chapter-02-section-05':('173','175')}
EXTEND['2-05e']={'chapter-02-section-05':('175','178')}
EXTEND['3-01b']={'chapter-03-section-01':('180','183')}
EXTEND['3-01c']={'chapter-03-section-01':('183','184')}
EXTEND['3-02b']={'chapter-03-section-02':('186','190')}
EXTEND['3-02c']={'chapter-03-section-02':('190','194')}
EXTEND['3-02d']={'chapter-03-section-02':('194','200')}
EXTEND['3-02e']={'chapter-03-section-02':('200','204')}
EXTEND['3-02f']={'chapter-03-section-02':('204','208')}
EXTEND['4-01b']={'chapter-04-section-01':('213','219')}
EXTEND['4-01c']={'chapter-04-section-01':('219','225')}
EXTEND['4-02b']={'chapter-04-section-02':('231','235')}
EXTEND['4-02c']={'chapter-04-section-02':('235','241')}
EXTEND['4-02d']={'chapter-04-section-02':('241','245')}
EXTEND['4-02e']={'chapter-04-section-02':('245','252')}
EXTEND['4-02f']={'chapter-04-section-02':('252','254')}
EXTEND['4-03b']={'chapter-04-section-03':('261','265')}
EXTEND['4-03c']={'chapter-04-section-03':('265','270')}
EXTEND['5-01b']={'chapter-05':('276','281')}
EXTEND['5-01c']={'chapter-05':('281','285')}
def merge(previous,rows,sections,notes_for,anno,nextid,nextdesc,included,id_b):
    old=yaml.safe_load(previous)
    allsections=old['sections']+sections
    segs=[];notes=[];refs=[]
    ids={r[0] for r in rows}
    assert len(ids)==len(rows)
    assert not ids.intersection({s['id'] for s in old['segments']})
    for id,sec,typ,p,end,de,ja in rows:
        assert bool(de.strip()) and bool(ja.strip())
        info={'id':id,'section_id':sec,'kind':typ,'origin':'source','source_text':Literal(de),'source_languages':['de'],'source_locations':[get_loc(p,end)],'translation_ja':Literal(ja),'translation_status':'draft'}
        if id in anno:
            info['annotations']=[]
            for side,kind,match,lang in anno[id]:
                text={'source':de,'translation':ja}[side]
                ann={'side':side,'kind':kind,'span':make_span(text,match)}
                if lang:
                    ann['language']=lang
                    if lang not in info['source_languages']:info['source_languages'].append(lang)
                info['annotations'].append(ann)
        if id=='chapter-02-section-05-p021':
            quote_de='„Trau ihnen nicht, sie meinen’s falsch,“'
            quote_ja='「信じてはだめ。あの人たちは本心を隠している」'
            info['attributions']=[{'voice':'quoted_person','name_ja':'フリードリヒ・シラー','name_original':'Friedrich Schiller','source_span':make_span(de,quote_de),'translation_span':make_span(ja,quote_ja),'evidence_ja':'『ピッコローミニ』第3幕第5場、テクラの台詞。原戯曲の https://www.friedrich-schiller-archiv.de/wallenstein-text/3-aufzug-5-auftritt-3/ と照合し、フライターク版の句読点を保持。'}]
        if id=='chapter-03-section-02-p008':
            attribution_data=[
                ('„Es gibt im Menschenleben“','「人の一生には」','『ヴァレンシュタインの死』第2幕第3場、ヴァレンシュタインの台詞。https://www.friedrich-schiller-archiv.de/wallenstein-text/2-aufzug-3-auftritt-4/2/ 。原戯曲の続く語はこの引用に補わない。'),
                ('„Wir standen keines Ueberfalls gewärtig“','「不意を突かれるとは思わず、われわれは陣を取っていた」','同第4幕第10場、スウェーデン軍の大尉の台詞。https://projekt-gutenberg.org/authors/friedrich-schiller/books/friedrich-schiller-wallenstein/chapter/23/ 。原戯曲の読点はフライタークの抜粋に補わない。'),
            ]
            info['attributions']=[{'voice':'quoted_person','name_ja':'フリードリヒ・シラー','name_original':'Friedrich Schiller','source_span':make_span(de,quote_de),'translation_span':make_span(ja,quote_ja),'evidence_ja':evidence} for quote_de,quote_ja,evidence in attribution_data]
        if id=='chapter-03-section-02-p034':
            attribution_data=[
                ('„Ihr habt seltsame Schlangen dort“','「そちらには妙な蛇がいるそうですな」','シェイクスピア『アントニーとクレオパトラ』第2幕第7場、レピドゥス。ヴォルフ・フォン・バウディッシンのドイツ語訳（1878年没） https://projekt-gutenberg.org/authors/william-shakespeare/books/william-shakespeare-antonius-und-cleopatra/chapter/13/ の該当台詞と Folger 原文1355行 https://www.folger.edu/explore/shakespeares-works/antony-and-cleopatra/read/2/7/#line-2.7.24 を照合。フライターク底本の句読を保持。'),
                ('„Gut, gebt die Hand, Herr“','「よし、手をお貸しください、閣下」','同第2幕第7場末、アントニー。Folger 原文1482行 https://www.folger.edu/explore/shakespeares-works/antony-and-cleopatra/read/2/7/ の対応箇所を照合。台詞は1863年初版の引用形、解釈もフライタークのもの。'),
            ]
            info['attributions']=[{'voice':'quoted_person','name_ja':'ウィリアム・シェイクスピア','name_original':'William Shakespeare','source_span':make_span(de,quote_de),'translation_span':make_span(ja,quote_ja),'evidence_ja':evidence} for quote_de,quote_ja,evidence in attribution_data]
        segs.append(info)
    positions={item['id']:item for item in segs}
    for note_spec in notes_for:
        call,textid,label,ja_label,*occurrence=note_spec
        pseg=positions[call]
        nseg=positions[textid]
        def occurrence_span(value, token):
            matches=[m.start() for m in re.finditer(re.escape(token), value)]
            index=occurrence[0] if occurrence else 0
            hit=matches[index]
            return {'start':hit,'end':hit+len(token),'exact':token}
        noteid=textid.replace('-note-text-','-note-')
        refid=textid.replace('-note-text-','-note-ref-')
        notes.append({'id':noteid,'origin':'author','contributor_id':'gustav-freytag','label':label,'form':'footnote','source_locations':nseg['source_locations'],'body':[{'segment_id':textid}]})
        refs.append({'id':refid,'kind':'note','origin':'source','from':{'segment_id':call,'source_span':occurrence_span(pseg['source_text'],label),'translation_span':occurrence_span(pseg['translation_ja'],ja_label)},'to':{'type':'note','id':noteid},'status':'verified'})
    if id_b=='2-02c':
        call='chapter-02-section-02-p010'
        textid='chapter-02-section-02-variant-text-01'
        noteid='chapter-02-section-02-variant-01'
        s0=positions[call]
        location=[get_loc(104,104)]
        t='初版の原刊104頁は「ist nicht überwindlich」（乗り越えられない）と印刷する。後続の文意と、後版の電子版で照合できる「ist nicht unüberwindlich」（Project Gutenberg 第50616号、同節）に従って訳した。原文欄は初版のまま。'
        segs.insert(1,{'id':textid,'section_id':s0['section_id'],'kind':'note_body','origin':'translator','source_text':None,'source_languages':[],'source_locations':location,'translation_ja':Literal(t),'translation_status':'draft'})
        notes.append({'id':noteid,'origin':'translator','label':'訳注','form':'footnote','source_locations':location,'body':[{'segment_id':textid}]})
        refs.append({'id':'chapter-02-section-02-variant-ref-01','kind':'note','origin':'translator','from':{'segment_id':call,'source_span':make_span(s0['source_text'],'ist nicht überwindlich'),'translation_span':make_span(s0['translation_ja'],'乗り越えられないわけではない')},'to':{'type':'note','id':noteid},'status':'verified'})
    if id_b=='2-05d':
        call='chapter-02-section-05-p020'
        textid='chapter-02-section-05-variant-text-01'
        noteid='chapter-02-section-05-variant-01'
        s0=positions[call]
        location=[get_loc(175,175)]
        t='1863年版175頁の「der erste jener drei von Theil」は語の並びが不規則。直前の三部分の説明および次頁の各作に組み込んだ具体例を根拠に「『ヴァレンシュタインの死』の三部分のうち第一」と訳し、原文欄は紙面どおり。1876年第3版では当該文を、二作品が全十幕と一つの序幕をなすという別の文に改稿している（https://www.e-rara.ch/zuz/content/titleinfo/20422115）。'
        segs.append({'id':textid,'section_id':s0['section_id'],'kind':'note_body','origin':'translator','source_text':None,'source_languages':[],'source_locations':location,'translation_ja':Literal(t),'translation_status':'draft'})
        notes.append({'id':noteid,'origin':'translator','label':'訳注','form':'footnote','source_locations':location,'body':[{'segment_id':textid}]})
        refs.append({'id':'chapter-02-section-05-variant-ref-01','kind':'note','origin':'translator','from':{'segment_id':call,'source_span':make_span(s0['source_text'],'der erste jener drei von Theil'),'translation_span':make_span(s0['translation_ja'],'『ヴァレンシュタインの死』の三部分のうち第一')},'to':{'type':'note','id':noteid},'status':'verified'})
    if id_b=='2-05e':
        sec='chapter-02-section-05'
        assert len(notes)==1
        notes[0]['body'].extend({'segment_id':sec+suffix} for suffix in ('-note-text-02','-note-text-03'))
        notes[0]['source_locations']=[get_loc(177,178)]
        notes[0]['description_ja']='本文の参照箇所に付された一つの長い原注。177頁の図3点は個別に裁ち出し、図中字と周囲の説明の翻刻・訳を分けた。原注本文末尾は178頁に続く。'
    if id_b=='4-01a':
        stem='chapter-04-section-01-historical-01'
        call='chapter-04-section-01-p005'
        s0=positions[call]
        where=[get_loc(212,213)]
        textid=stem+'-text'
        note='ここでいう Romanen は古代ローマ人ではなく、フランスなどロマンス諸語を話す諸民族を指す。フライタークは1863年の視点から、劇作の伝統の違いを広い民族区分に結び付けて論じ、作家の資質に「男らしさ」（209頁）を挙げる。これらは著者当時の分類と価値判断であって、今日の国民性や性別についての事実として述べたものではない。'
        segs.append({'id':textid,'section_id':s0['section_id'],'kind':'note_body','origin':'translator','source_text':None,'source_languages':[],'source_locations':where,'translation_ja':Literal(note),'translation_status':'draft'})
        notes.append({'id':stem,'origin':'translator','label':'訳注','form':'footnote','source_locations':where,'body':[{'segment_id':textid}]})
        refs.append({'id':stem+'-ref','kind':'note','origin':'translator','from':{'segment_id':call,'source_span':make_span(s0['source_text'],'bei Romanen und Germanen'),'translation_span':make_span(s0['translation_ja'],'ロマンス諸語を話す諸民族とゲルマン諸民族')},'to':{'type':'note','id':stem},'status':'verified'})
    if id_b=='4-01c':
        stem='chapter-04-section-01-variant-01'
        call='chapter-04-section-01-p019'
        s0=positions[call]
        where=[get_loc(222,222)]
        textid=stem+'-text'
        note='初版222頁は「durch Energie die Charaktere」と印刷する。文法と文の対照、および1876年第3版の「durch Energie der Charaktere」（https://www.e-rara.ch/zuz/content/titleinfo/20422115）の読みを根拠に「人物の力強さによる」と訳した。原文欄は初版のまま。'
        segs.insert(len(segs)-1,{'id':textid,'section_id':s0['section_id'],'kind':'note_body','origin':'translator','source_text':None,'source_languages':[],'source_locations':where,'translation_ja':Literal(note),'translation_status':'draft'})
        notes.append({'id':stem,'origin':'translator','label':'訳注','form':'footnote','source_locations':where,'body':[{'segment_id':textid}]})
        refs.append({'id':stem+'-ref','kind':'note','origin':'translator','from':{'segment_id':call,'source_span':make_span(s0['source_text'],'durch Energie die Charaktere'),'translation_span':make_span(s0['translation_ja'],'人物の力強さによる')},'to':{'type':'note','id':stem},'status':'verified'})
    if id_b=='4-02c':
        stem='chapter-04-section-02-variant-01'
        call='chapter-04-section-02-p019'
        s0=positions[call]
        where=[get_loc(238,238)]
        note='初版238頁では「Die Geschichte der attischen Tragödie in der That eine Geschichte」とあって定動詞がない。1876年第3版（https://www.e-rara.ch/zuz/content/titleinfo/20422115）は Tragödie の後に ist を置く。この読みと文脈に従って訳し、原文欄には語を補わない。'
        segs.append({'id':stem+'-text','section_id':s0['section_id'],'kind':'note_body','origin':'translator','source_text':None,'source_languages':[],'source_locations':where,'translation_ja':Literal(note),'translation_status':'draft'})
        notes.append({'id':stem,'origin':'translator','label':'訳注','form':'footnote','source_locations':where,'body':[{'segment_id':stem+'-text'}]})
        refs.append({'id':stem+'-ref','kind':'note','origin':'translator','from':{'segment_id':call,'source_span':make_span(s0['source_text'],'Tragödie in der That eine Geschichte'),'translation_span':make_span(s0['translation_ja'],'悲劇の歴史はじつのところ')},'to':{'type':'note','id':stem},'status':'verified'})
    original_sections=previous.index('\nsections:\n')
    original_segments=previous.index('\nsegments:\n')
    delimiter='\nnotes:\n' if '\nnotes:\n' in previous else '\nworkflow:\n'
    end_segments=previous.index(delimiter)
    secpart=previous[original_sections+len('\nsections:\n'):original_segments]
    for k,spec in EXTEND.get(id_b, {}).items():
        assert old['sections'][[u['id'] for u in old['sections']].index(k)]['source_locations'][0]['printed_page_end']==spec[0]
        pat=r'(  - id: "'+re.escape(k)+r'"\n(?:(?!  - id: ").)*?      printed_page_end: ")'+re.escape(spec[0])+r'(")'
        secpart,nc=re.subn(pat,lambda m: m[1]+spec[1]+m[2],secpart,flags=re.S)
        assert nc==1,(nc,k)
    segpart=previous[original_segments+len('\nsegments:\n'):end_segments]
    w=previous[previous.index('\nworkflow:\n')+1:]
    newsc=copy.deepcopy(old['scope'])
    newsc['included'][0]['section_ids']=[s['id'] for s in allsections]
    newsc['included'][0]['description_ja']=included
    newsc['known_gaps'][0]['description_ja']=nextdesc+f' 次の固定IDは {nextid}。'
    if id_b=='2-02a':newsc['known_gaps'].append(PYRAMID['gap'])
    s=previous[:previous.index('\nscope:\n')+1]
    s+='scope:\n'+part('scope',newsc)
    s+='sections:\n'+secpart+'\n'+part('sections',sections)
    s+='segments:\n'+segpart+'\n'+part('segments',segs)
    for key,arr in [('notes',notes),('references',refs)]:
        arr=old.get(key,[])+arr
        if arr:s+=key+':\n'+part(key,arr)
    for key,idx in [('assets','asset'),('figures','figure')]:
        arr=old.get(key,[])+([PYRAMID[idx]] if id_b=='2-02a' else [])
        if id_b=='2-05e':
            diagrams=json.loads((d/'freytag-wallenstein-figures.json').read_text(encoding='utf8'))[key]
            if key=='figures':
                for i,g in enumerate(diagrams,1):
                    g['placement']['anchor_id']=f'chapter-02-section-05-wallenstein-fig-{i}-labels'
                    g['caption_ja']=f'構成図{i}（原刊177頁の原注）'
            arr.extend(diagrams)
        if arr:s+=key+':\n'+part(key,arr)
    s+=w
    wnew=yaml.safe_load(s)
    assert len(wnew['segments'])==len(old['segments'])+len(segs)
    assert wnew['segments'][:len(old['segments'])]==old['segments']
    assert len({x['id'] for x in wnew['segments']})==len(wnew['segments'])
    assert all(sg['translation_status']=='draft' for sg in segs)
    return s, wnew
def save(id,contents):
    raw=f.read_bytes()
    assert not raw.startswith(b'\xef\xbb\xbf') and b'\r\n' not in raw
    old=yaml.safe_load(raw)
    rows=assemble(id)
    ids, sections, notes, anno, nid, ndesc, inc=contents
    assert old['segments'][-1]['id']==ids, (old['segments'][-1]['id'],ids)
    prev=hashlib.sha256(raw).hexdigest()
    s,new=merge(raw.decode('utf-8'),rows,sections,notes,anno,nid,ndesc,inc,id)
    temp=d/f'freytag-validate-01-{id}.yaml'
    temp.write_text(s,encoding='utf-8',newline='\n')
    subprocess.run([sys.executable,str(val),'--root',str(f.parent),str(temp)],check=True)
    assert hashlib.sha256(f.read_bytes()).hexdigest()==prev, 'Concurrent changes'
    f.write_bytes(temp.read_bytes())
    print(json.dumps({'prior':prev,'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'added':len(rows),'total':len(new['segments']),'sections':len(new['sections']),'notes':len(new.get('notes',[])),'last':rows[-1][0],'next':nid},ensure_ascii=False))
id=sys.argv[1]
pref='標題紙、標題紙裏、バウディッシン伯爵への献辞全文、序論'
if id=='01':
    first='chapter-01-section-01'
    anno={first+'-p011':[('source','emphasis','neben',None),('source','emphasis','durch',None),('translation','emphasis','隣り合う',None),('translation','emphasis','互いによって',None)],first+'-note-text-01':[('source','language','οὗ στοχάζεται ἡ ποίησις ὀνόματα ἐπιτιθεμένη','grc')]}
    save(id,('introduction-p011',[section('chapter-01',None,'chapter','chapter-01-heading',7,7),section(first,'chapter-01','section',first+'-heading',7,15)],[(first+'-p010',first+'-note-text-01','*)','［*］')],anno,'chapter-01-section-02-heading','第1章第2節「何が劇的か」（原刊16頁）から全6章末尾の目次まで未訳。',pref+'、第1章第1節「着想」全文と原注1件（原刊1〜15頁）の初稿を収録。'))
elif id=='02':
    sec='chapter-01-section-02'
    anno={
        sec+'-p001':[('source','emphasis','Dramatisch',None),('source','emphasis','Werden',None),('source','emphasis','Folgen',None),('translation','emphasis','劇的なのは',None),('translation','emphasis','生まれる過程',None),('translation','emphasis','結果',None)],
        sec+'-p002':[('source','emphasis','Nicht dramatisch',None),('translation','emphasis','劇的でないのは',None)],
        sec+'-p003':[('source','emphasis','Was wird',None),('translation','emphasis','いままさに生まれつつあること',None)],
        sec+'-p005':[('source','emphasis','zwei',None),('translation','emphasis','二つ',None)],
        sec+'-p006':[('source','emphasis','Charaktere',None),('translation','emphasis','キャラクター',None)],
        sec+'-p007':[('source','emphasis','Handlung',None),('translation','emphasis','筋と呼ぶ',None)],
        sec+'-note-text-01':[('source','emphasis','Thätigkeit',None),('translation','emphasis','働き',None)],
    }
    save(id,('chapter-01-section-01-note-text-01',[section(sec,'chapter-01','section',sec+'-heading',16,23)],[(sec+'-p007',sec+'-note-text-01','*)','［*］')],anno,'chapter-01-section-03-heading','第1章第3節「筋の統一」（原刊24頁）から全6章末尾の目次まで未訳。',pref+'、第1章第1・2節と原注2件（原刊1〜23頁）の初稿を収録。'))
elif id=='03a':
    sec='chapter-01-section-03'
    anno={
        sec+'-p004':[('source','emphasis','Sie muß eine festgeschlossene Einheit bilden.',None),('translation','emphasis','筋は堅く結びついた一つのまとまりをなさなければならない。',None)],
        sec+'-p009':[('source','emphasis','dramatische',None),('translation','emphasis','戯曲として',None)],
    }
    save(id,('chapter-01-section-02-note-text-01',[section(sec,'chapter-01','section',sec+'-heading',24,28)],[(sec+'-p005',sec+'-note-text-01','*)','［*］'),(sec+'-p010',sec+'-note-text-02','*)','［*］')],anno,sec+'-p012','第1章第3節「筋の統一」の原刊28頁途中（Die Thatsachen sind sämmtlich unverändert geblieben, nur ihre Verbindung ist eine andere geworden.）から全6章末尾の目次まで未訳。',pref+'、第1章第1・2節と第3節冒頭、原注4件（原刊1〜28頁の途中）の初稿を収録。'))
elif id=='03b':
    sec='chapter-01-section-03'
    anno={
        sec+'-p017':[('source','emphasis','unglücklichen Zufall als das Wahrscheinliche betrachtet',None),('translation','emphasis','不幸な偶然が起こるほうがありそうだと考える',None)],
    }
    save(id,(sec+'-note-text-02',[],[],anno,sec+'-p021','第1章第3節「筋の統一」の原刊32頁途中（Die innere Einheit einer dramatischen Handlung wird aber nicht dadurch hervorgebracht）から全6章末尾の目次まで未訳。',pref+'、第1章第1・2節と第3節の『ロミオとジュリエット』の例解まで、原注4件（原刊1〜32頁途中）の初稿を収録。'))
elif id=='03c':
    sec='chapter-01-section-03'
    anno={
        sec+'-p021':[('source','emphasis','nicht dadurch',None),('translation','emphasis','わけではない',None)],
        sec+'-p023':[('source','emphasis','falsche Einheit',None),('source','emphasis','seine Kunst geben könne',None),('translation','emphasis','見せかけの統一',None),('translation','emphasis','自分の技芸',None)],
        sec+'-p026':[('source','emphasis','innerlich zusammenhängende einheitliche Handlung durch Charaktereigenthümlichkeiten der Helden erklären dürfen',None),('translation','emphasis','内的につながり、統一のある筋を、主人公の性格の特徴からより自由に説明できる',None)],
    }
    anno[sec+'-p021'][0]=('source','emphasis','nicht',None)
    anno[sec+'-p023'][1]=('source','emphasis','seine',None)
    save(id,(sec+'-p020',[],[],anno,sec+'-p027','第1章第3節「筋の統一」の原刊37頁途中（Unter den Griechen ist, wie erwähnt, Sophokles Meister …）から全6章末尾の目次まで未訳。',pref+'、第1章第1・2節と第3節途中、原注4件（原刊1〜37頁途中）の初稿を収録。'))
elif id=='03d':
    sec='chapter-01-section-03'
    anno={}
    save(id,(sec+'-p026',[],[(sec+'-p030',sec+'-note-text-03','*)','［*］')],anno,sec+'-p031','第1章第3節「筋の統一」の原刊40頁途中（Die Handlung hat die Aufgabe, uns den innern Zusammenhang einer Begebenheit darzustellen …）から全6章末尾の目次まで未訳。',pref+'、第1章第1・2節と第3節の副筋についての考察まで、原注5件（原刊1〜40頁途中）の初稿を収録。'))
elif id=='03e':
    sec='chapter-01-section-03'
    anno={}
    save(id,(sec+'-note-text-03',[],[(sec+'-p032',sec+'-note-text-04','*)','［*］')],anno,'chapter-01-section-04-heading','第1章第4節「筋の蓋然性」（原刊44頁、Wahrscheinlichkeit der Handlung）から全6章末尾の目次まで未訳。',pref+'、第1章第1〜3節全文と原注6件（原刊1〜43頁）の初稿を収録。'))
elif id=='04a':
    sec='chapter-01-section-04'
    anno={sec+'-p001':[('source','emphasis','Die Handlung des ernsten Dramas soll wahrscheinlich sein.',None),('translation','emphasis','シリアスな戯曲の筋には蓋然性がなければならない。',None)]}
    save(id,('chapter-01-section-03-note-text-04',[section(sec,'chapter-01','section',sec+'-heading',44,47)],[],anno,sec+'-p007','第1章第4節「筋の蓋然性」の原刊47頁途中（Diese Rücksicht muß den Dichter zumeist da bestimmen …）から全6章末尾の目次まで未訳。',pref+'、第1章第1〜3節全文と第4節冒頭、原注6件（原刊1〜47頁途中）の初稿を収録。'))
elif id=='04b':
    sec='chapter-01-section-04'
    anno={sec+'-p008':[('source','emphasis','Menschen',None),('translation','emphasis','人間だけしか描けず',None)]}
    save(id,(sec+'-p006',[],[],anno,sec+'-p012','第1章第4節「筋の蓋然性」の原刊51頁途中（Damit ist nicht gesagt, daß das Geheimnißvolle …）から全6章末尾の目次まで未訳。',pref+'、第1章第1〜3節全文と第4節途中（異文化の描写と『ファウスト』の例解まで）、原注6件（原刊1〜51頁途中）の初稿を収録。'))
elif id=='04c':
    sec='chapter-01-section-04'
    anno={sec+'-p012':[('source','emphasis','seiner',None),('translation','emphasis','自分の作品',None)]}
    save(id,(sec+'-p011',[],[],anno,'chapter-01-section-05-heading','第1章第5節「筋の重要さと大きさ」（原刊54頁、Wichtigkeit und Größe der Handlung）から全6章末尾の目次まで未訳。',pref+'、第1章第1〜4節全文と原注6件（原刊1〜53頁）の初稿を収録。'))
elif id=='05':
    sec='chapter-01-section-05'
    anno={sec+'-p001':[('source','emphasis','Die Handlung des ernsten Dramas muß Wichtigkeit und Größe haben.',None),('translation','emphasis','シリアスな戯曲の筋は、重要さと大きさをそなえていなければならない。',None)]}
    save(id,('chapter-01-section-04-p014',[section(sec,'chapter-01','section',sec+'-heading',54,57)],[],anno,'chapter-01-section-06-heading','第1章第6節「筋の動きと高まり」（原刊58頁、Bewegung und Steigerung der Handlung）から全6章末尾の目次まで未訳。',pref+'、第1章第1〜5節全文と原注6件（原刊1〜57頁）の初稿を収録。'))
elif id=='06a':
    sec='chapter-01-section-06'
    anno={sec+'-p001':[('source','emphasis','Die dramatische Handlung muß alles für das Verständniß Wichtige in starker Bewegung der Charaktere, in fortlaufender Steigerung der Wirkungen darstellen.',None),('translation','emphasis','戯曲の筋は、理解に欠かせないことのすべてを、人物たちの強い動きと、効果のたえまない高まりのなかで描かなければならない。',None)]}
    save(id,('chapter-01-section-05-p008',[section(sec,'chapter-01','section',sec+'-heading',58,61)],[],anno,sec+'-p006','第1章第6節「筋の動きと高まり」の原刊61頁途中（Eher dagegen als dem Griechen …）から全6章末尾の目次まで未訳。',pref+'、第1章第1〜5節全文と第6節の冒頭、原注6件（原刊1〜61頁途中）の初稿を収録。'))
elif id=='06b':
    sec='chapter-01-section-06'
    anno={sec+'-note-text-01':[('source','emphasis','großen',None),('translation','emphasis','大きな',None)]}
    save(id,(sec+'-p005',[],[(sec+'-p007',sec+'-note-text-01','*)','［*］')],anno,sec+'-p010','第1章第6節「筋の動きと高まり」の原刊65頁冒頭（Die Gründe, aus denen der Dichter ein Geschehendes hinter die Scene verlegt …）から全6章末尾の目次まで未訳。',pref+'、第1章第1〜5節全文と第6節途中、原注7件（原刊1〜64頁）の初稿を収録。'))
elif id=='06c':
    sec='chapter-01-section-06'
    anno={sec+'-p012':[('source','emphasis','sehen',None),('translation','emphasis','目で見',None)]}
    save(id,(sec+'-p009',[],[],anno,sec+'-p016','第1章第6節「筋の動きと高まり」の原刊69頁冒頭（Der Dichter hat aber nicht nur darzustellen …）から全6章末尾の目次まで未訳。',pref+'、第1章第1〜5節全文と第6節途中、原注7件（原刊1〜68頁）の初稿を収録。'))
elif id=='06d':
    sec='chapter-01-section-06'
    anno={}
    save(id,(sec+'-p015',[],[(sec+'-p021',sec+'-note-text-02','*)','［*］')],anno,'chapter-01-section-07-heading','第1章第7節「何が悲劇的か」（原刊74頁、Was ist tragisch?）から全6章末尾の目次まで未訳。',pref+'、第1章第1〜6節全文と原注8件（原刊1〜73頁）の初稿を収録。'))
elif id=='07a':
    sec='chapter-01-section-07'
    anno={}
    save(id,('chapter-01-section-06-summary-li04',[section(sec,'chapter-01','section',sec+'-heading',74,78)],[(sec+'-p006',sec+'-note-text-01','*)','［*］')],anno,sec+'-p009','第1章第7節「何が悲劇的か」の原刊78頁途中（Allerdings sind die Wirkungen des Dramas bei uns nicht mehr ganz dieselben …）から全6章末尾の目次まで未訳。',pref+'、第1章第1〜6節全文と第7節冒頭、原注9件（原刊1〜78頁途中）の初稿を収録。'))
elif id=='07b':
    sec='chapter-01-section-07'
    anno={}
    save(id,(sec+'-p008',[],[],anno,sec+'-p014','第1章第7節「何が悲劇的か」の原刊82頁冒頭（Denn der letzte Grund jener großen und besonderen Wirkung des Dramas …）から全6章末尾の目次まで未訳。',pref+'、第1章第1〜6節全文と第7節途中、原注9件（原刊1〜81頁）の初稿を収録。'))
elif id=='07c':
    sec='chapter-01-section-07'
    anno={}
    save(id,(sec+'-p013',[],[],anno,sec+'-p020','第1章第7節「何が悲劇的か」の原刊86頁冒頭（Die Hellenen waren, nebenbei bemerkt …）から全6章末尾の目次まで未訳。',pref+'、第1章第1〜6節全文と第7節途中、原注9件（原刊1〜85頁）の初稿を収録。'))
elif id=='07d':
    sec='chapter-01-section-07'
    anno={
        sec+'-p021':[('source','emphasis','ein Punkt',None),('translation','emphasis','一点',None)],
        sec+'-note-text-02':[('source','language','περιπέτεια','grc'),('source','language','ἀναγνώρισις','grc')],
    }
    save(id,(sec+'-p019',[],[(sec+'-p025',sec+'-note-text-02','*)','［*］')],anno,'chapter-02-heading','第2章「戯曲の構成」（原刊91頁、Zweites Kapitel. Der Bau des Dramas.）から全6章末尾の目次まで未訳。',pref+'、第1章全7節と原注10件（原刊1〜90頁）の初稿を収録。'))
elif id=='2-01a':
    ch='chapter-02'
    sec=ch+'-section-01'
    anno={}
    save(id,('chapter-01-section-07-p027',[section(ch,None,'chapter',ch+'-heading',91,91),section(sec,ch,'section',sec+'-heading',91,94)],[],anno,sec+'-p011','第2章第1節「働きかけと対抗」の原刊94頁途中（Es könnte scheinen, daß diese zweite Methode der Dramenbildung …）から全6章末尾の目次まで未訳。',pref+'、第1章全7節と第2章第1節冒頭、原注10件（原刊1〜94頁途中）の初稿を収録。'))
elif id=='2-01b':
    sec='chapter-02-section-01'
    anno={sec+'-p013':[('source','emphasis','ob derselbe im Spiel oder Gegenspiel aufsteigt',None),('translation','emphasis','働きかけによって高まるのか、それとも対抗によって高まるのか',None)]}
    save(id,(sec+'-p010',[],[],anno,sec+'-p016','第2章第1節「働きかけと対抗」の原刊96頁途中（Weit bekannter, aber von geringerer Bedeutung …）から全6章末尾の目次まで未訳。',pref+'、第1章全7節と第2章第1節途中、原注10件（原刊1〜96頁途中）の初稿を収録。'))
elif id=='2-01c':
    sec='chapter-02-section-01'
    anno={}
    save(id,(sec+'-p015',[],[],anno,'chapter-02-section-02-heading','第2章第2節「戯曲の五つの部分と三つの要所」（原刊100頁、Fünf Theile und drei Stellen des Dramas）から全6章末尾の目次まで未訳。',pref+'、第1章全7節と第2章第1節全文、原注10件（原刊1〜99頁）の初稿を収録。'))
elif id=='2-02a':
    sec='chapter-02-section-02'
    anno={sec+'-p003':[('source','emphasis','Einleitung',None),('translation','emphasis','導入',None)]}
    save(id,('chapter-02-section-01-p019',[section(sec,'chapter-02','section',sec+'-heading',100,101)],[],anno,sec+'-p004','第2章第2節「戯曲の五つの部分と三つの要所」の原刊101頁途中「Daß solche Ablösung der Eröffnungsscene …」から全6章末尾の目次まで未訳。',pref+'、第1章全7節と第2章第1節全文、第2節のピラミッド形の説明・図中文字と最初の「導入」段落、原注10件（原刊1〜101頁途中）の初稿を収録。'))
elif id=='2-02b':
    sec='chapter-02-section-02'
    anno={}
    save(id,(sec+'-p003',[],[],anno,sec+'-p010','第2章第2節「戯曲の五つの部分と三つの要所」の原刊104頁途中「Die Schwierigkeit, auch den Vertretern des Gegenspiels …」から全6章末尾の目次まで未訳。',pref+'、第1章全7節と第2章第1節全文、第2節のピラミッド形の説明・図中文字と「導入」途中、原注10件（原刊1〜104頁途中）の初稿を収録。'))
elif id=='2-02c':
    sec='chapter-02-section-02'
    anno={sec+'-p012':[('source','emphasis','Das erregende Moment',None),('source','emphasis','zwei Helden',None),('translation','emphasis','筋を動かす契機',None),('translation','emphasis','二人を主人公',None)]}
    save(id,(sec+'-p009',[],[],anno,sec+'-p014','第2章第2節「戯曲の五つの部分と三つの要所」の原刊106頁途中「Shakespeare behandelt dies Eintreten der Bewegung …」から全6章末尾の目次まで未訳。',pref+'、第1章全7節と第2章第1節全文、第2節のピラミッド形の説明・図中文字、「導入」末尾、「筋を動かす契機」の『ファウスト』の例まで、原注10件・底本異同の訳注1件（原刊1〜106頁途中）の初稿を収録。'))
elif id=='2-02d':
    sec='chapter-02-section-02'
    save(id,(sec+'-p013',[],[],{},sec+'-p019','第2章第2節「戯曲の五つの部分と三つの要所」の原刊108頁途中「Die Steigerung. Die Handlung ist in Bewegung gesetzt …」から全6章末尾の目次まで未訳。',pref+'、第1章全7節と第2章第1節全文、第2節のピラミッド形の説明・図中文字、「導入」と「筋を動かす契機」の末尾まで、原注10件・底本異同の訳注1件（原刊1〜108頁途中）の初稿を収録。'))
elif id=='2-02e':
    sec='chapter-02-section-02'
    anno={
        sec+'-p019':[('source','emphasis','Die Steigerung',None),('translation','emphasis','上昇',None)],
        sec+'-p020':[(side,'emphasis',label,None) for side, labels in [('source',['Der Maskenball','Die Gartenscene','Die Trauung','Tybalt’s Tod']),('translation',['第一段階、仮面舞踏会','第二段階、庭の場','第三段階、婚礼','第四段階、ティボルトの死'])] for label in labels],
        sec+'-p022':[(side,'emphasis',label,None) for side,labels in [('source',['Zweite Stufe','Dritte Stufe','Vierte Stufe']),('translation',['第二段階','第三段階','第四段階'])] for label in labels],
    }
    save(id,(sec+'-p018',[],[],anno,sec+'-p025','第2章第2節「戯曲の五つの部分と三つの要所」の原刊111頁途中「Der Höhenpunkt des Dramas ist die Stelle des Stückes …」から全6章末尾の目次まで未訳。',pref+'、第1章全7節と第2章第1節全文、第2節のピラミッド形の説明・図中文字、「導入」「筋を動かす契機」「上昇」末尾まで、原注10件・底本異同の訳注1件（原刊1〜111頁途中）の初稿を収録。'))
elif id=='2-02f':
    sec='chapter-02-section-02'
    anno={sec+'-p025':[('source','emphasis','Der Höhenpunkt',None),('translation','emphasis','戯曲の頂点',None)]}
    save(id,(sec+'-p024',[],[],anno,sec+'-p027','第2章第2節「戯曲の五つの部分と三つの要所」の原刊112頁途中「In dem Fall, wo die sinkende Handlung durch ein tragisches Moment …」から全6章末尾の目次まで未訳。',pref+'、第1章全7節と第2章第1節全文、第2節のピラミッド形の説明・図中文字、「導入」「筋を動かす契機」「上昇」と「頂点」末尾まで、原注10件・底本異同の訳注1件（原刊1〜112頁途中）の初稿を収録。'))
elif id=='2-02g':
    sec='chapter-02-section-02'
    anno={sec+'-p027':[('source','emphasis','tragisches Moment',None),('translation','emphasis','悲劇的な契機',None)]}
    save(id,(sec+'-p026',[],[],anno,sec+'-p032','第2章第2節「戯曲の五つの部分と三つの要所」の原刊114頁途中「Der schwierigste Theil des Dramas ist die Scenenfolge der fallenden Handlung …」から全6章末尾の目次まで未訳。',pref+'、第1章全7節と第2章第1節全文、第2節のピラミッド形の説明・図中文字、「導入」「筋を動かす契機」「上昇」「頂点」「悲劇的な契機」の末尾まで、原注10件・底本異同の訳注1件（原刊1〜114頁途中）の初稿を収録。'))
elif id=='2-02h':
    sec='chapter-02-section-02'
    anno={sec+'-p032':[('source','emphasis','fallenden Handlung',None),('source','emphasis','Umkehr',None),('translation','emphasis','下降する筋',None),('translation','emphasis','転換',None)]}
    save(id,(sec+'-p031',[],[],anno,sec+'-p037','第2章第2節「戯曲の五つの部分と三つの要所」の原刊116頁途中「Das Moment der letzten Spannung …」から全6章末尾の目次まで未訳。',pref+'、第1章全7節と第2章第1節全文、第2節のピラミッド形の説明・図中文字、「導入」「筋を動かす契機」「上昇」「頂点」「悲劇的な契機」「下降または転換」の末尾まで、原注10件・底本異同の訳注1件（原刊1〜116頁途中）の初稿を収録。'))
elif id=='2-02i':
    sec='chapter-02-section-02'
    anno={sec+'-p037':[('source','emphasis','Das Moment der letzten Spannung',None),('source','emphasis','später',None),('translation','emphasis','最後の緊張の契機',None),('translation','emphasis','あとになって',None)]}
    save(id,(sec+'-p036',[],[],anno,sec+'-p040','第2章第2節「戯曲の五つの部分と三つの要所」の原刊118頁途中「Katastrophe des Dramas ist uns die Schlußhandlung …」から全6章末尾の目次まで未訳。',pref+'、第1章全7節と第2章第1節全文、第2節のピラミッド形の説明・図中文字から「最後の緊張の契機」の末尾まで、原注10件・底本異同の訳注1件（原刊1〜118頁途中）の初稿を収録。'))
elif id=='2-02j':
    sec='chapter-02-section-02'
    anno={sec+'-p040':[('source','emphasis','Katastrophe',None),('translation','emphasis','破局',None)],
          sec+'-p041':[('source','emphasis','nach der Handlung',None),('translation','emphasis','筋のあと',None)]}
    save(id,(sec+'-p039',[],[],anno,'chapter-02-section-03-heading','第2章第3節「ソポクレスの戯曲構成」（原刊121頁、Der Bau des Dramas bei Sophokles.）から全6章末尾の目次まで未訳。',pref+'、第1章全7節と第2章第1・2節全文（ピラミッド形の図中文字を含む）、原注10件・底本異同の訳注1件（原刊1〜120頁）の初稿を収録。'))
elif id=='2-03a':
    sec='chapter-02-section-03'
    save(id,('chapter-02-section-02-separator-01',[section(sec,'chapter-02','section',sec+'-heading',121,123)],[],{},sec+'-p006','第2章第3節「ソポクレスの戯曲構成」の原刊123頁途中「Die Gattung der Poesie, welche die Sagenstoffe …」から全6章末尾の目次まで未訳。',pref+'、第1章全7節と第2章第1・2節全文（ピラミッド形の図中文字を含む）、第3節冒頭（古代悲劇の合唱と題材の由来）、原注10件・底本異同の訳注1件（原刊1〜123頁途中）の初稿を収録。'))
elif id=='2-03b':
    sec='chapter-02-section-03'
    save(id,(sec+'-p005',[],[],{},sec+'-p009','第2章第3節「ソポクレスの戯曲構成」の原刊125頁途中「In anderer Weise wurde der Bau der Dramen durch die eigenthümlichen Verhältnisse bestimmt …」から全6章末尾の目次まで未訳。',pref+'、第1章全7節と第2章第1・2節全文（ピラミッド形の図中文字を含む）、第3節途中（古代悲劇の合唱・題材・場面の型）、原注10件・底本異同の訳注1件（原刊1〜125頁途中）の初稿を収録。'))
elif id=='2-03c':
    sec='chapter-02-section-03'
    notes=[(sec+'-p009',sec+'-note-text-01','*)','［*］'),(sec+'-p010',sec+'-note-text-02','*)','［*］')]
    save(id,(sec+'-p008',[],notes,{},sec+'-p012','第2章第3節「ソポクレスの戯曲構成」の原刊127頁途中「Der Dichter kämpfte aber an seinem Theatertage …」から全6章末尾の目次まで未訳。',pref+'、第1章全7節と第2章第1・2節全文（ピラミッド形の図中文字を含む）、第3節途中（古代劇の合唱、題材、場面の型、競演と衣装）、原注12件・底本異同の訳注1件（原刊1〜127頁途中）の初稿を収録。'))
elif id=='2-03d':
    sec='chapter-02-section-03'
    notes=[(sec+'-p013',sec+'-note-text-03','*)','［*］')]
    save(id,(sec+'-p011',[],notes,{},sec+'-p014','第2章第3節「ソポクレスの戯曲構成」の原刊129頁冒頭「Diese Aufgabe wäre groß …」から全6章末尾の目次まで未訳。',pref+'、第1章全7節と第2章第1・2節全文（ピラミッド形の図中文字を含む）、第3節途中（古代劇の合唱・題材・競演・三人の俳優と第一俳優の受け持ち）、原注13件・底本異同の訳注1件。連続本文は原刊128頁末まで、原注は原刊129頁掲載分の続きまでの初稿を収録。'))
elif id=='2-03e':
    sec='chapter-02-section-03'
    save(id,(sec+'-note-text-03',[],[],{},sec+'-p019','第2章第3節「ソポクレスの戯曲構成」の原刊131頁途中「Daraus ergab sich eine merkwürdige Art von Bühneneffekten …」から全6章末尾の目次まで未訳。',pref+'、第1章全7節と第2章第1・2節全文（ピラミッド形の図中文字を含む）、第3節途中（古代劇の題材・演目・場面と三俳優の役割分担）、原注13件・底本異同の訳注1件（原刊1〜131頁途中）の初稿を収録。'))
elif id=='2-03f':
    sec='chapter-02-section-03'
    notes=[(sec+'-p019',sec+'-note-text-04','*)','［*］')]
    save(id,(sec+'-p018',[],notes,{},sec+'-p021','第2章第3節「ソポクレスの戯曲構成」の原刊134頁途中「Diese eigenthümliche Verstärkung des Effekts …」から全6章末尾の目次まで未訳。',pref+'、第1章全7節と第2章第1・2節全文（ピラミッド形の図中文字を含む）、第3節途中（俳優の兼役、悲劇7作品の配役と助演）、原注14件・底本異同の訳注1件（原刊1〜134頁途中）の初稿を収録。'))
elif id=='2-03g':
    sec='chapter-02-section-03'
    notes=[(sec+'-p022',sec+'-note-text-05','*)','［*］')]
    anno={sec+'-p022':[('source','emphasis','wir Hauptrolle nennen',None),('translation','emphasis','私たちが主役と呼ぶもの',None)]}
    save(id,(sec+'-p020',[],notes,anno,sec+'-p023','第2章第3節「ソポクレスの戯曲構成」の原刊135頁途中「Die erhaltenen Tragödien des Sophokles unterscheiden sich aber …」から全6章末尾の目次まで未訳。',pref+'、第1章全7節と第2章第1・2節全文（ピラミッド形の図中文字を含む）、第3節途中（俳優の兼役、七つの悲劇の配役と、主役の分量の調整）、原注15件・底本異同の訳注1件（原刊1〜135頁途中）の初稿を収録。'))
elif id=='2-03h':
    sec='chapter-02-section-03'
    notes=[(sec+'-p023',sec+'-note-text-06','*)','［*］',0),(sec+'-p023',sec+'-note-text-07','*)','［*］',1)]
    save(id,(sec+'-note-text-05',[],notes,{},sec+'-p025','第2章第3節「ソポクレスの戯曲構成」の原刊137頁途中「Diese Construction der Handlung bei Sophokles …」から全6章末尾の目次まで未訳。',pref+'、第1章全7節と第2章第1・2節全文（ピラミッド形の図中文字を含む）、第3節途中（ソポクレスの神話題材と筋の前提、アイスキュロス・エウリピデスとの比較）、原注17件・底本異同の訳注1件（原刊1〜137頁途中）の初稿を収録。'))
elif id=='2-03i':
    sec='chapter-02-section-03'
    save(id,(sec+'-p024',[],[],{},sec+'-p026','第2章第3節「ソポクレスの戯曲構成」の原刊139頁途中「Der Kampf des griechischen Helden war ein egoistischer …」から全6章末尾の目次まで未訳。',pref+'、第1章全7節と第2章第1・2節全文（ピラミッド形の図中文字を含む）、第3節途中（古代劇の題材と、ソポクレスにおける人物像の不変性）、原注17件・底本異同の訳注1件（原刊1〜139頁途中）の初稿を収録。'))
elif id=='2-03j':
    sec='chapter-02-section-03'
    save(id,(sec+'-p025',[],[],{},sec+'-p028','第2章第3節「ソポクレスの戯曲構成」の原刊141頁途中「In derselben Abhängigkeit vom Haupthelden …」から全6章末尾の目次まで未訳。',pref+'、第1章全7節と第2章第1・2節全文（ピラミッド形の図中文字を含む）、第3節途中（古代劇の主人公と近代劇の違い、『アイアース』の中心人物と対照）、原注17件・底本異同の訳注1件（原刊1〜141頁途中）の初稿を収録。'))
elif id=='2-03k':
    sec='chapter-02-section-03'
    save(id,(sec+'-p027',[],[],{},sec+'-p030','第2章第3節「ソポクレスの戯曲構成」の原刊143頁途中「Aber gegenüber dieser Grundlage der Charaktere …」から全6章末尾の目次まで未訳。',pref+'、第1章全7節と第2章第1・2節全文（ピラミッド形の図中文字を含む）、第3節途中（『アイアース』の役割の対照と、ソポクレスの劇的人物の性格の軸）、原注17件・底本異同の訳注1件（原刊1〜143頁途中）の初稿を収録。'))
elif id=='2-03l':
    sec='chapter-02-section-03'
    save(id,(sec+'-p029',[],[],{},sec+'-p034','第2章第3節「ソポクレスの戯曲構成」の原刊146頁途中「Eine andere Eigenthümlichkeit des Sophokles …」から全6章末尾の目次まで未訳。',pref+'、第1章全7節と第2章第1・2節全文（ピラミッド形の図中文字を含む）、第3節途中（ソポクレスの主要人物に見える対照、受け身に見える主人公を行動させる技法、古代劇の場面の大きさ）、原注17件・底本異同の訳注1件（原刊1〜146頁途中）の初稿を収録。'))
elif id=='2-03m':
    sec='chapter-02-section-03'
    save(id,(sec+'-p033',[],[],{},sec+'-p040','第2章第3節「ソポクレスの戯曲構成」の原刊150頁途中「Der Inhalt des …“Oedipus auf Kolonos”」から全6章末尾の目次まで未訳。',pref+'、第1章全7節と第2章第1・2節全文（ピラミッド形の図中文字を含む）、第3節途中（ソポクレスの均整のとれた構成と『アンティゴネー』『オイディプース王』『エーレクトラー』）、原注17件・底本異同の訳注1件（原刊1〜150頁途中）の初稿を収録。'))
elif id=='2-03n':
    sec='chapter-02-section-03'
    save(id,(sec+'-p039',[],[(sec+'-p043',sec+'-note-text-08','*)','［*］')],{},sec+'-p044','第2章第3節「ソポクレスの戯曲構成」の原刊154頁途中「Auch hier hat der erste Schauspieler Philoktetes die pathetische Rolle …」から全6章末尾の目次まで未訳。',pref+'、第1章全7節と第2章第1・2節全文（ピラミッド形の図中文字を含む）、第3節途中（ソポクレスの劇別分析、とくに『ピロクテーテース』の対称構造と原注の場面一覧）、原注18件・底本異同の訳注1件（原刊1〜154頁途中）の初稿を収録。'))
elif id=='2-03o':
    sec='chapter-02-section-03'
    save(id,(sec+'-note-text-08',[],[],{},'chapter-02-section-04-heading','第2章第4節「ゲルマン諸民族の戯曲」の原刊157頁冒頭「Das Drama der Germanen.」から全6章末尾の目次まで未訳。',pref+'、第1章全7節と第2章第1～3節全文（ピラミッド形の図中文字を含む）、原注18件・底本異同の訳注1件（原刊1～156頁）の初稿を収録。'))
elif id=='2-04a':
    sec='chapter-02-section-04'
    z='chapter-02-section-03-p045'
    notes=[(sec+'-p003',sec+'-note-text-01','*)','［*］')]
    save(id,(z,[section(sec,'chapter-02','section',sec+'-heading',157,159)],notes,{},sec+'-p007','第2章第4節「ゲルマン諸民族の戯曲」の原刊159頁末段落「Zunächst ist für unsere Bühne der Wechsel seiner Scenen zu häufig …」から全6章末尾の目次まで未訳。',pref+'、第1章全7節と第2章第1～3節全文（ピラミッド形の図中文字を含む）、第4節冒頭（シェイクスピア時代の舞台のしくみと『ロミオとジュリエット』）、原注19件・底本異同の訳注1件（原刊1～159頁途中）の初稿を収録。'))
elif id=='2-04b':
    sec='chapter-02-section-04'
    save(id,('chapter-02-section-04-p006',[],[],{},'chapter-02-section-04-p010','第2章第4節「ゲルマン諸民族の戯曲」の原刊161頁の末段落「Es ist also natürlich, daß vom Höhenpunkt ab …」から全6章末尾の目次まで未訳。',pref+'、第1章全7節と第2章第1～3節全文（ピラミッドの図と図中文字を含む）、第4節途中（シェイクスピアの舞台・劇の前半と後半における人物と場面）、原注19件・底本異同の訳注1件（原刊1～161頁途中）の初稿を収録。'))
elif id=='2-04c':
    sec='chapter-02-section-04'
    save(id,('chapter-02-section-04-p009',[],[],{},'chapter-02-section-04-p017','第2章第4節「ゲルマン諸民族の戯曲」の原刊163頁末「Das aufregende Moment.」から全6章末尾の目次まで未訳。',pref+'、第1章全7節と第2章第1～3節全文（ピラミッドの図と図中文字を含む）、第4節途中（シェイクスピア作品の転回と『ハムレット』の導入部の場面一覧）、原注19件・底本異同の訳注1件（原刊1～163頁途中）の初稿を収録。'))
elif id=='2-04d':
    sec='chapter-02-section-04'
    save(id,('chapter-02-section-04-p016',[],[],{},'chapter-02-section-05-heading','第2章第5節「五つの幕」の原刊166頁冒頭「Die fünf Akte.」から全6章末尾の目次まで未訳。',pref+'、第1章全7節と第2章第1～4節全文（ピラミッドの図と図中文字を含む）、原注19件・底本異同の訳注1件（原刊1～165頁）の初稿を収録。'))
elif id=='2-05a':
    sec='chapter-02-section-05'
    notes=[]
    save(id,('chapter-02-section-04-separator-01',[section(sec,'chapter-02','section',sec+'-heading',166,168)],notes,{},sec+'-p007','第2章第5節「五つの幕」の原刊169頁冒頭から全6章末尾の目次まで未訳。',pref+'、第1章全7節と第2章第1～4節全文（ピラミッドの図と図中文字を含む）、第5節の冒頭（古代・シェイクスピア・ドイツの舞台、幕で区切ることと五幕の構成）、原注19件・底本異同の訳注1件（原刊1～168頁）の初稿を収録。'))
elif id=='2-05b':
    sec='chapter-02-section-05'
    save(id,('chapter-02-section-05-p006',[],[],{},'chapter-02-section-05-p012','第2章第5節「五つの幕」の原刊171頁途中「Der Akt des Höhenpunktes hat immer das Bestreben …」から全6章末尾の目次まで未訳。',pref+'、第1章全7節と第2章第1～4節全文（ピラミッドの図と図中文字を含む）、第5節途中（導入の幕・上昇の幕とレッシング・ゲーテ・シラー作品での例）、原注19件・底本異同の訳注1件（原刊1～171頁途中）の初稿を収録。'))
elif id=='2-05c':
    sec='chapter-02-section-05'
    save(id,('chapter-02-section-05-p011',[],[],{},'chapter-02-section-05-p016','第2章第5節「五つの幕」の原刊173頁末段落「Von allen deutschen Dramen hat die Doppeltragödie Wallenstein …」から全6章末尾の目次まで未訳。',pref+'、第1章全7節と第2章第1～4節全文（ピラミッドの図と図中文字を含む）、第5節途中（頂点・転回・破局の幕とドイツ戯曲4作の各例）、原注19件・底本異同の訳注1件（原刊1～173頁途中）の初稿を収録。'))
elif id=='2-05d':
    sec='chapter-02-section-05'
    ann={sec+'-p017':[('source','emphasis','wird',None),('translation','emphasis','「なる」',None)]}
    save(id,(sec+'-p015',[],[],ann,sec+'-p021','第2章第5節「五つの幕」の原刊175頁末「In den „Piccolomini“ …」から全6章末尾の目次まで未訳。',pref+'、第1章全7節と第2章第1～4節全文（ピラミッドの図と図中文字を含む）、第5節途中（『ヴァレンシュタイン』の二つの筋と初版語順の訳注）、原注19件・訳注2件（原刊1～175頁途中）の初稿を収録。'))
elif id=='2-05e':
    sec='chapter-02-section-05'
    notes=[(sec+'-p023',sec+'-note-text-01','*)','［*］')]
    save(id,(sec+'-variant-text-01',[],notes,{},'chapter-02-section-06-heading','第2章第6節の原刊179頁から全6章末尾の目次まで未訳。',pref+'、第1章全7節と第2章第1～5節全文（ピラミッド図および『ヴァレンシュタイン』の構成図3点を含む）、原注20件・訳注2件（原刊1～178頁）の初稿を収録。'))
elif id=='3-01a':
    sec='chapter-03-section-01'
    save(id,('chapter-02-section-05-separator-01',[section('chapter-03',None,'chapter','chapter-03-heading',179,179),section(sec,'chapter-03','section',sec+'-heading',179,180)],[],{},sec+'-p004','第3章第1節「区分」の原刊180頁途中「Aus den dramatischen Momenten fügt er die Scenen zusammen.」から全6章末尾の目次まで未訳。',pref+'、第1、2章全文（ピラミッド図と『ヴァレンシュタイン』の構成図3点を含む）、第3章第1節冒頭（上演のための場と劇作家の構成上の単位）、原注20件・訳注2件（原刊1～180頁途中）の初稿を収録。'))
elif id=='3-01b':
    sec='chapter-03-section-01'
    notes=[(sec+'-p004',sec+'-note-text-01','*)','［*］')]
    ann={sec+'-note-text-01':[('source','emphasis','dramatischen',None),('translation','emphasis','劇的な意味での',None)],sec+'-p004':[('source','emphasis','einen Coulissenwechsel',None),('translation','emphasis','一度装置を替える',None)]}
    save(id,(sec+'-p003',[],notes,ann,sec+'-p009','第3章第1節「区分」の原刊183頁末段落「Aber auch ein Wechsel der Decorationen …」から全6章末尾の目次まで未訳。',pref+'、第1、2章全文（ピラミッド図と『ヴァレンシュタイン』の構成図3点を含む）、第3章第1節途中（劇的な場面と『メアリー・スチュアート』第四幕、幕間）、原注21件・訳注2件（原刊1～183頁途中）の初稿を収録。'))
elif id=='3-01c':
    sec='chapter-03-section-01'
    save(id,('chapter-03-section-01-p008',[],[],{},'chapter-03-section-02-heading','第3章第2節「登場人物の数による場面の区分」の原刊185頁冒頭「Die Scenen nach der Personenzahl.」から全6章末尾の目次まで未訳。',pref+'、第1、2章全文（ピラミッド図と『ヴァレンシュタイン』の構成図3点を含む）、第3章第1節「区分」全文、原注21件・訳注2件（原刊1～184頁）の初稿を収録。'))
elif id=='3-02a':
    sec='chapter-03-section-02'
    save(id,('chapter-03-section-01-separator-01',[section(sec,'chapter-03','section',sec+'-heading',185,186)],[],{},sec+'-p005','第3章第2節「登場人物の数による場面の区分」の原刊186頁末段落「Die Monologe geben dem Charakter der modernen Bühne …」から全6章末尾の目次まで未訳。',pref+'、第1、2章全文（ピラミッド図と『ヴァレンシュタイン』の構成図3点を含む）、第3章第1節全文、第2節冒頭（場面の構成と対話の向き）、原注21件・訳注2件（原刊1～186頁途中）の初稿を収録。'))
elif id=='3-02b':
    sec='chapter-03-section-02'
    save(id,(sec+'-p004',[],[],{},sec+'-p012','第3章第2節「登場人物の数による場面の区分」の原刊190頁末段落「Eine berühmte Scene solcher Beredung …」から全6章末尾の目次まで未訳。',pref+'、第1、2章全文（ピラミッド図と『ヴァレンシュタイン』の構成図3点を含む）、第3章第1節全文、第2節途中（独白・使者の報告・対話）、原注21件・訳注2件（原刊1～190頁途中）の初稿を収録。'))
elif id=='3-02c':
    sec='chapter-03-section-02'
    save(id,('chapter-03-section-02-p011',[],[],{},'chapter-03-section-02-p023','第3章第2節「登場人物の数による場面の区分」の原刊194頁末段落「Oder der dritte Schauspieler ist selbst Partei und Bundesgenosse …」から全6章末尾の目次まで未訳。',pref+'、第1、2章全文（ピラミッド図と『ヴァレンシュタイン』の構成図3点を含む）、第3章第1節全文、第2節途中（二人の対話、恋の場面、三人目の参加）、原注21件・訳注2件（原刊1～194頁途中）の初稿を収録。'))
elif id=='3-02d':
    sec='chapter-03-section-02'
    anno={sec+'-p025':[('source','emphasis','daß weniger spannt und fesselt, was aus Vielen entsteht, als was aus der Seele der Hauptgestalten lebendig wird.',None),('translation','emphasis','多くの人物から生じることは、主要人物の心から生き生きと現れることほどには、人を緊張させ、引きつけない',None)],sec+'-p031':[('source','emphasis','seiner Rolle',None),('translation','emphasis','自分の役',None)]}
    save(id,(sec+'-p022',[],[],anno,sec+'-p034','第3章第2節「登場人物の数による場面の区分」の原刊200頁途中「Eine der schönsten Ensemblescenen Shakespeare’s …」から全6章末尾の目次まで未訳。',pref+'、第1、2章全文（ピラミッド図と『ヴァレンシュタイン』の構成図3点を含む）、第3章第1節全文、第2節途中（三人の対話とアンサンブル場面の構成）、原注21件・訳注2件（原刊1～200頁途中）の初稿を収録。'))
elif id=='3-02e':
    sec='chapter-03-section-02'
    notes=[(sec+'-p035',sec+'-note-text-01','*)','［*］')]
    save(id,(sec+'-p033',[],notes,{},sec+'-p039','第3章第2節「登場人物の数による場面の区分」の原刊204頁末「Goethe hat uns, wenn man von den kurzen Scenen im …」から全6章末尾の目次まで未訳。',pref+'、第1、2章全文（ピラミッド図と『ヴァレンシュタイン』の構成図3点を含む）、第3章第1節全文、第2節途中（シェイクスピアとシラーのアンサンブル場面の構成、および舞台配置の原注）、原注22件・訳注2件（原刊1～204頁途中）の初稿を収録。'))
elif id=='3-02f':
    sec='chapter-03-section-02'
    save(id,('chapter-03-section-02-p038',[],[],{},'chapter-04-heading','第4章「人物」の原刊209頁冒頭「Viertes Kapitel. Die Charaktere.」から全6章末尾の目次まで未訳。',pref+'、第1～3章全文（ピラミッド図と『ヴァレンシュタイン』の構成図3点を含む）および原注22件・訳注2件（原刊1～208頁）の初稿を収録。'))
elif id=='4-01a':
    sec='chapter-04-section-01'
    anno={sec+'-p004':[('source','emphasis','als Einheit empfundene',None),('translation','emphasis','一つのまとまりとして感じた',None)],sec+'-p005':[('source','emphasis','Werden',None),('translation','emphasis','形づくられていく過程',None)]}
    save(id,('chapter-03-section-02-separator-01',[section('chapter-04',None,'chapter','chapter-04-heading',209,209),section(sec,'chapter-04','section',sec+'-heading',209,213)],[],anno,sec+'-p006','第4章第1節「諸民族と作家」の原刊213頁途中「Was also dem Germanen die Seele füllt …」から全6章末尾の目次まで未訳。',pref+'、第1～3章全文（ピラミッド図と『ヴァレンシュタイン』の構成図3点を含む）、第4章第1節冒頭（劇作家・観客の人物造形と演劇の伝統）、原注22件・訳注3件（原刊1～213頁途中）の初稿を収録。'))
elif id=='4-01b':
    sec='chapter-04-section-01'
    save(id,('chapter-04-section-01-historical-01-text',[],[],{},'chapter-04-section-01-p015','第4章第1節「諸民族と作家」の原刊219頁末段落「Von den großen Dichtern der Deutschen hat Lessing …」から全6章末尾の目次まで未訳。',pref+'、第1～3章全文（ピラミッド図と『ヴァレンシュタイン』の構成図3点を含む）、第4章第1節途中（シェイクスピアの人物造形、観客と演者による人物の解釈）、原注22件・訳注3件（原刊1～219頁途中）の初稿を収録。'))
elif id=='4-01c':
    sec='chapter-04-section-01'
    save(id,(sec+'-p014',[],[],{},'chapter-04-section-02-heading','第4章第2節「題材と舞台の人物」の原刊226頁冒頭「Die Charaktere im Stoff und auf der Bühne.」から全6章末尾の目次まで未訳。',pref+'、第1～3章全文（ピラミッド図と『ヴァレンシュタイン』の構成図3点を含む）、第4章第1節全文（人物の造形とシェイクスピア、レッシング、ゲーテ、シラー）、原注22件・訳注4件（原刊1～225頁）の初稿を収録。'))
elif id=='4-02a':
    sec='chapter-04-section-02'
    anno={sec+'-p002':[('source','emphasis','Charakter unter dem Zwange',None),('translation','emphasis','促されて人物の性格が',None)],sec+'-p004':[('source','emphasis','zum Verräther wird',None),('translation','emphasis','裏切り者になっていく',None)]}
    save(id,('chapter-04-section-01-separator-01',[section(sec,'chapter-04','section',sec+'-heading',226,231)],[],anno,sec+'-p007','第4章第2節「題材と舞台の人物」の原刊231頁末段落「Namentlich vor historischen Charakteren …」から全6章末尾の目次まで未訳。',pref+'、第1～3章全文（ピラミッド図と『ヴァレンシュタイン』の構成図3点を含む）、第4章第1節全文、第2節途中（史実上の人物を筋に即して作り替える過程）、原注22件・訳注4件（原刊1～231頁途中）の初稿を収録。'))
elif id=='4-02b':
    sec='chapter-04-section-02'
    save(id,('chapter-04-section-02-p006',[],[],{},'chapter-04-section-02-p014','第4章第2節「題材と舞台の人物」の原刊235頁末段落「Der stille Kampf des Dichters …」から全6章末尾の目次まで未訳。',pref+'、第1～3章全文（ピラミッド図と『ヴァレンシュタイン』の構成図3点を含む）、第4章第1節全文、第2節途中（肖像と史実、時代色と人物、筋との緊張）、原注22件・訳注4件（原刊1～235頁途中）の初稿を収録。'))
elif id=='4-02c':
    sec='chapter-04-section-02'
    save(id,(sec+'-p013',[],[],{},sec+'-p024','第4章第2節「題材と舞台の人物」の原刊241頁末段落「Und sieht man die Helden sehr entfernter Zeiten …」から全6章末尾の目次まで未訳。',pref+'、第1～3章全文（ピラミッド図と『ヴァレンシュタイン』の構成図3点を含む）、第4章第1節全文、第2節途中（英雄伝説・エウリピデスと伝説の舞台化）、原注22件・訳注5件（原刊1～241頁途中）の初稿を収録。'))
elif id=='4-02d':
    sec='chapter-04-section-02'
    save(id,('chapter-04-section-02-variant-01-text',[],[],{},'chapter-04-section-02-p027','第4章第2節「題材と舞台の人物」の原刊245頁末段落「So schwebte die Seele des Germanen schon in ältester Zeit …」から全6章末尾の目次まで未訳。',pref+'、第1～3章全文（ピラミッド図と『ヴァレンシュタイン』の構成図3点を含む）、第4章第1節全文、第2節途中（中世史料の人物像と叙事詩の対照）、原注22件・訳注5件（原刊1～245頁途中）の初稿を収録。'))
elif id=='4-02e':
    sec='chapter-04-section-02'
    save(id,('chapter-04-section-02-p026',[],[],{},'chapter-04-section-02-p036','第4章第2節「題材と舞台の人物」の原刊252頁末段落「Eine andere Schwierigkeit entsteht dem Dichter …」から全6章末尾の目次まで未訳。',pref+'、第1～3章全文（ピラミッド図と『ヴァレンシュタイン』の構成図3点を含む）、第4章第1節全文、第2節途中（信仰と歴史的人物、強い情熱を舞台で表す技法）、原注22件・訳注5件（原刊1～252頁途中）の初稿を収録。'))
elif id=='4-02f':
    sec='chapter-04-section-02'
    anno={sec+'-p037':[('source','emphasis','seiner Kunst',None),('translation','emphasis','自分の芸術の',None)]}
    save(id,(sec+'-p035',[],[],anno,'chapter-04-section-03-heading','第4章第3節「いくつかの規則」の原刊255頁冒頭「Kleine Regeln.」から全6章末尾の目次まで未訳。',pref+'、第1～3章全文（ピラミッド図と『ヴァレンシュタイン』の構成図3点を含む）、第4章第1・2節全文、原注22件・訳注5件（原刊1～254頁）の初稿を収録。'))
elif id=='4-03a':
    sec='chapter-04-section-03'
    notes=[(sec+'-p007',sec+'-note-text-01','*)','［*］')]
    anno={sec+'-p002':[('source','emphasis','Die Charaktere des Dramas dürfen deßhalb nur diejenigen Seiten der menschlichen Natur zeigen, durch welche die Handlung fortgeführt und motivirt wird.',None),('translation','emphasis','したがって、戯曲の人物が見せてよいのは、筋を先へ運び、その展開に動機を与えるような人間性の側面だけである。',None)],sec+'-p003':[('source','emphasis','das Drama soll nur einen Haupthelden haben',None),('translation','emphasis','戯曲にはただ一人の主人公がいるべき',None)],sec+'-p007':[('source','emphasis','daß ihr erfolgreiches Thun immer auf dem leicht verständlichen Grundzuge ihres Wesens beruht',None),('translation','emphasis','その行動が結果を生むのは、いつもその人の本性をなすわかりやすい特徴に基づいていなければならない',None)],sec+'-p009':[('source','emphasis','aus böse und gut',None),('translation','emphasis','善と悪が混ざって',None)]}
    save(id,('chapter-04-section-02-separator-01',[section(sec,'chapter-04','section',sec+'-heading',255,261)],notes,anno,sec+'-p012','第4章第3節「いくつかの規則」の原刊261頁途中「Grundlage des Humors ist die souveräne Freiheit …」から第6章・巻末目次まで未訳。',pref+'、第1～3章全訳、第4章第1・2節全訳、第3節途中（一人の主人公・人物の動機・悪役の造形）、原注23件・訳注5件（原刊1～261頁途中）の初稿収録。'))

elif id=='4-03b':
    sec='chapter-04-section-03'
    save(id,('chapter-04-section-03-p011',[],[],{},'chapter-04-section-03-p022','第4章第3節「いくつかの規則」の原刊266頁に続く。第5章と第6章・巻末は本稿未統合。',pref+'、第1～3章全訳、第4章第1・2節全訳、第3節途中（ユーモア・偶然・各幕の人物造形）、原注23件・訳注5件（原刊1～265頁）の初稿収録。'))
elif id=='4-03c':
    sec='chapter-04-section-03'
    anno={sec+'-p023':[('source','emphasis','werden',None),('translation','emphasis','形づくられていく',None)],sec+'-p024':[('source','emphasis','seiner',None),('translation','emphasis','自分の',None)]}
    save(id,(sec+'-p021',[],[],anno,'chapter-05-heading','第5章「韻文と色合い」の原刊271頁冒頭「Fünftes Kapitel. Vers und Farbe.」から第6章・巻末まで未統合。',pref+'、第1～4章全訳、原注23件・訳注5件（原刊1～270頁）の初稿収録。'))

elif id=='5-01a':
    sec='chapter-05'
    save(id,('chapter-04-section-03-separator-01',[section(sec,None,'chapter',sec+'-heading',271,276)],[],{},sec+'-p012','第5章「韻文と色合い」の原刊276頁途中「Vorhin war gesagt …」から。第6章・巻末は本稿未統合。',pref+'、第1～4章全訳、第5章途中（散文との比較、韻律、五歩格を劇に生かすには）、原注23件・訳注5件（原刊1～276頁途中）の初稿収録。'))

elif id=='5-01b':
    sec='chapter-05'
    save(id,('chapter-05-p011',[],[],{},'chapter-05-p019','第5章「韻文と色合い」の原刊282頁から。第6章・巻末は本稿未統合。',pref+'、第1～4章全訳、第5章途中（劇詩のリズム、演技のせりふと文体、色合いの導入）、原注23件・訳注5件（原刊1～281頁）の初稿収録。'))
elif id=='5-01c':
    sec='chapter-05'
    save(id,('chapter-05-p018',[],[],{},'chapter-06-heading','第6章（原刊286～306頁）と巻末目次・奥付（原刊307～310頁）の完訳済み断片が本稿未統合。',pref+'、第1～5章全訳、原注23件・訳注5件（原刊1～285頁）の初稿収録。'))
else:
    raise RuntimeError('unrecognized batch')