
from pathlib import Path
from hashlib import sha256
from collections import Counter,defaultdict
from itertools import groupby
import re,sys,json,yaml
from lxml import html,etree
w=Path(__file__).resolve().parent
p=w.parent/'drafts/baker/dramatic-technique-en-ja.yaml'
fixed=(w/'theater-drama-36580.source').read_bytes()
assert sha256(fixed).hexdigest()=='c58bf6253b0f390ecf15208ceaf2cb518f0bd04102a8ba7b66db727b5c0907cb'
ls=fixed.decode('latin1').splitlines()
htmlp=w/'theater-drama-36580.htm'
assert sha256(htmlp.read_bytes()).hexdigest()=='a9f11f2017a23c2f5b267f3743f549f8aee224383c473642e337f880fbbE4625'.lower()
ht=html.parse(str(htmlp))
ob=p.read_bytes()
assert sha256(ob).hexdigest()=='3b456ad3f28d1c1b2d20eb6a6398d78f864fa88bb4731c7237b7add62d5134be'
d=yaml.safe_load(ob); assert len(d['segments'])==2332 and len(d['notes'])==263
e=[z for q in sorted(w.glob('ch08-*.json')) if re.fullmatch(r'ch08-[A-E]-\d\d\.json',q.name) for z in json.loads(q.read_text(encoding='utf8'))]
nts=json.loads((w/'ch08-notes-01-72.json').read_text(encoding='utf8'))
assert (len(e),len(nts))==(833,72)
all_rows=[z for z in e]
def line_src(a,b,newlines=False):
    return ('\n' if newlines else ' ').join(q.strip().replace('_','') for q in ls[a-1:b])
expected={i for i in range(12551,17239) if ls[i-1].strip()}
covered={i for z in e for i in range(z['line_start'],z['line_end']+1) if ls[i-1].strip()}
print('handed-original',len(e),'uncovered raw lines',sorted(expected-covered)[:100],'raw extra',sorted(covered-expected)[:30])
sid='pg-36580-2011';hid='pg-36580-html';bid='houghton-mifflin-1919';sec='dt-c08';ns=sec+'-notes'
def point(a,b,z=None):
    r=[dict(source_id=sid,precision='line',line_start=a,line_end=b)]
    if z:
        if z.get('xpath'):
            r.append(dict(source_id=hid,precision='block',xpath=z['xpath']))
        if z.get('printed_page'):
            a1=str(z['printed_page']); b1=str(z.get('printed_page_end',a1)); u=z.get('primary_authority')
            part=dict(source_id=bid,precision='page',printed_page=a1)
            if b1!=a1: part['printed_page_end']=b1
            if u:part['url']=u
            r.append(part)
    return r
def span(s,n,start=0):
    a=s.index(n,start); return dict(start=a,end=a+len(n),exact=n)
def resolve(z):
    if not z.get('xpath'): return []
    ev=ht.xpath(z['xpath'])
    assert len(ev)==1,(z['id'],z['xpath'])
    if z.get('xpath_end'):
        ev=ev[0].getparent()[ev[0].getparent().index(ev[0]):ev[0].getparent().index(ht.xpath(z['xpath_end'])[0])+1]
    return ev
def html_text(z):
    def walk(n):
        if 'pagenum' in n.get('class','').split():return ''
        h=re.fullmatch(r'#ft(\d+)h',n.get('href',''))
        if h:return '['+h[1]+']'
        if n.tag=='br':return '\n'
        return (n.text or '')+''.join(walk(c)+(c.tail or '') for c in n)
    v='\n'.join(walk(n) for n in resolve(z))
    v='\n'.join(re.sub(r'\s+',' ',l).strip() for l in v.replace('\r\n',' ').replace('\r',' ').split('\n'))
    return re.sub(r'\n{3,}','\n\n',v).strip()
def original(z,notes):
    # Preserve hand-reviewed paper readings or explicitly edited source slices.
    a,b=z['line_start'],z['line_end']
    src=z.get('source_text')
    h=''
    ctl=z.get('source_transcription_status')=='editorial_redaction' or bool(z.get('editorial_note'))
    if ctl:
        assert src and re.search(r'\[|〔',src),z['id']
    elif not src:
        h=html_text(z)
        src=h or line_src(a,b,z['kind'] in ('verse','cast_list'))
    if not ctl and len(notes):
        for n in notes:
            if f'[{n}]' in src:continue
            if not h: h=html_text(z)
            if f'[{n}]' in h or f'[{n}]' in line_src(a,b):
                trail=re.compile(r'(?<=[a-z.“”!?")])'+str(n)+r'(?=\s*(?:$|[.)]))')
                src,k=trail.subn(f'[{n}]',src,count=1)
                if not k:
                    if z.get('id')=='dt-c08b-03-027' and n==19:
                        pass
                    src=src.rstrip()+f'[{n}]'
    return src
hold_labels={
 'john-brown-unidentified':'『ジョン・ブラウン』を扱う無署名の試稿（原刊309～313頁）',
 'elise-serena-unidentified':'エリーズとセリーナの二つの版を比べる無署名例（原刊313～315頁）',
 'andreyev-meader-scott-life-of-man-1915':'レオニード・アンドレーエフ『人間の一生』メダー／スコット共訳（原刊328～329頁、原注8）',
 'pinski-lewisohn-treasure-1915':'デイヴィッド・ピンスキ『宝物』ルイソーン英訳（原刊329～332頁、原注9）',
 'b-senator-morse':'モース上院議員を描く無署名例（原刊334頁）',
 'b-le-clerc-beatrice-novel':'M・E・ル・クレール『ビアトリス・コープ嬢』の小説（原刊351～355頁）',
 'b-beatrice-stage-version':'『ビアトリス・コープ嬢』の作者表示がない脚色（原刊355～357頁）',
}
hold_details={
 'hold_author_identity':'先行発表・著作者を確定できず、引用英語とその訳はこの版に載せない。',
 'hold_author_dates':'小説の先行公刊は確認済みだが、著作者の同定・没年などの権利根拠が確定せず、引用英語とその訳はこの版に載せない。',
 'hold_cross_jurisdiction_separate':'1915年の米国・英国両版と共訳者は確認済みだが、最初の発行日とその関係を確定できず、引用英語とその訳はこの版に載せない。',
 'rights_review_near_clear':'原著の米国初出、英訳1915年の米国刊を確認。英訳の公刊条件の確認が済むまで引用英語とその訳の掲載を留保。'
}
def hstate(z):
    return z.get('publication_status') if z.get('publication_status') in hold_details else None
def nja(j):
    return [int(m.group(1)) for m in re.finditer(r'［(\d+)］',j)]
def norm_kind(x):
    return x if x in ('heading','table_cell','verse','separator','list_item') else 'paragraph'
def add(sec_id,z,src,j,issues=None):
    a,b=z['line_start'],z['line_end']
    k=norm_kind(z['kind'])
    if y:=z.get('note_xpath'): z={**z,'xpath':y}
    t=dict(id=z['id'],section_id=sec_id,kind=k,origin='source',source_text=src,source_languages=['en'],
           source_locations=point(a,b,z),translation_ja=j,translation_status='partial' if issues else 'draft')
    if issues:t['issues']=issues
    if k!=z['kind'] and z['kind'] not in ('prose','paragraph','quotation','note_body'):
        t['source_kind']=z['kind']
    d['segments'].append(t)
    return t
d['sections'].append(dict(id=sec,parent_id=None,kind='chapter',origin='source',heading_segment_ids=[z['id'] for z in e[:2]]))
d['sections'].append(dict(id=ns,parent_id=sec,kind='section',origin='source',heading_segment_ids=[ns+'-heading']))
groups=defaultdict(list)
quote_meta={}
rights_units={}
emit=[]
def groupkey(z):
    s=hstate(z)
    return ('range-hold',s,z.get('quote_id')) if s and not z.get('table_id') else ('separate',z['id'])
for key,g in groupby(e,groupkey):
    items=list(g)
    z=items[0]
    assert z['section_id']==sec
    j=re.sub(r'〔原注(\d+)〕',lambda m:f'［{m[1]}］',z['ja'])
    if state:=hstate(z):
        name=hold_labels[z['quote_id']]
        desc=hold_details[state]
        j=f'〔編注：{name}。{desc}〕'
        if z.get('table_id'): j=f'〔編注：{name}。{desc}〕'
        markers=sorted(set(n for h in items for n in nja(h['ja'])))
        j+=''.join(f'［{n}］' for n in markers)
        rights_units[z['id']]=(z.get('quote_id'),state,len(items),z['line_start'],max(x['line_end'] for x in items))
        if len(items)>1:
            z={**z,'line_end':max(x['line_end'] for x in items),'printed_page_end':items[-1].get('printed_page_end',z['printed_page'])}
        src=None
        issues=[dict(kind='source_untranscribed',status='open',message_ja=f'{name}。{desc}')]
    elif z.get('omit_source'):
        src=None
        desc=z.get('issue_ja','引用した他者の寄与の権利確認が済むまで、当該欄の原文・再訳は非掲載。')
        issues=[dict(kind='source_untranscribed',status='resolved' if z.get('invoke_note')==1 else 'open',message_ja=desc)]
        rights_units[z['id']]=(z.get('quote_id'),'omit_source',1,z['line_start'],z['line_end'])
        if z.get('invoke_note') and int(z['invoke_note']) not in nja(j):j+=f'［{z["invoke_note"]}］'
    else:
        if z['id']=='dt-c08-e-01-001':j=j.replace('あとに続くころは','あとに続くことは')
        if 'あとに続くころは' in j: j=j.replace('あとに続くころは','あとに続くことは')
        if 'お供の小舟も、馬鹿どもの群れを従えて' in j: j=j.replace('お供の小舟も、馬鹿どもの群れを従えて','馬鹿どもの群れがお供の小舟になって')
        src=original(z,nja(j))
        info=z.get('editorial_note') or z.get('suppression_note_ja') or (z.get('redact_source_description_only') or {}).get('description_ja')
        issues=[dict(kind='source_untranscribed',status='resolved',message_ja=info)] if info else None
    t=add(sec,z,src,j,issues)
    emit.append(t)
    qa=z.get('quote_id')
    if tab:=z.get('table_id'):
        groups[('table',tab)].append(dict(segment_id=t['id'],row=z['row'],column=z['column']))
    elif qa and z['kind']!='heading' and (src is not None or z.get('omit_source')):
        groups[('quotation',f'dt-c08-quote-{qa}')].append(dict(segment_id=t['id']))
    if qa and src and j and z.get('source_author') and not (z['kind'] in ('heading','separator','paragraph','prose') or z.get('source_author','').startswith('Baker;')):
        en=z['source_author']; st=z.get('source_title') or en
        sx=re.split(r'\[\d+\]',src,maxsplit=1)[0].rstrip()
        tx=re.split(r'［\d+］',j,maxsplit=1)[0].rstrip()
        if sx and tx:
            t['attributions']=[dict(voice='quoted_person',name_ja=en,name_original=en,source_span=span(src,sx),translation_span=span(j,tx),evidence_ja=f'ベイカーが引用した『{st}』の表記。')]
        if z.get('source_title') and z.get('web_authority'):
            quote_meta.setdefault(qa,(z['source_title'],en,z['web_authority'],z.get('source_identity_note_ja','')))
    # Keep detached comparison metadata in provenance without storing protected quotes.
    # Table geometry is represented by ordered cell coordinates, not flattened.
for (k,i),m in groups.items():
    d['groups'].append(dict(id=i,kind=k,members=m,separator='\n',
      description_ja='ベイカー第8章、原刊の左右比較。読者向け参考文または原文比較を各欄の位置に置く。' if k=='table'
      else 'ベイカー第8章に引用された劇例。'))
sheads=d['sections'][-2]['heading_segment_ids']
assert len(sheads)==2 and all(next(x for x in emit if x['id']==h)['kind']=='heading' for h in sheads)
heads=[z for z in emit if z['id'] in sheads]; print('headings',[(z['id'],z['translation_ja']) for z in heads])
add(ns,dict(id=ns+'-heading',line_start=17241,line_end=17241,kind='heading'),line_src(17241,17241),'原注')
refs=defaultdict(list)
for t in emit:
    j=t['translation_ja']; s=t['source_text']
    for n in nja(j):
        x=dict(segment_id=t['id'],translation_span=span(j,f'［{n}］'))
        if s and f'[{n}]' in s:x['source_span']=span(s,f'[{n}]')
        refs[n].append(x)
print('note markers',sorted(refs), 'missing',sorted(set(range(1,73))-set(refs)), 'repeated',[(n,[x['segment_id'] for x in a]) for n,a in sorted(refs.items()) if len(a)>1])
assert set(refs)==set(range(1,73))
known_sources={s['id'] for s in d['sources']}
for n,z in enumerate(nts,1):
    assert z['label']==n
    a,b=z['line_start'],z['line_end']
    body=add(ns,z, line_src(a,b),z['ja']); body['kind']='note_body'
    if (cs:=z.get('comparison_source_id_if_registered')) in known_sources:
        body['source_locations'].append(dict(source_id=cs,precision='work'))
    key=f'{sec}-note-{n}'
    note=dict(id=key,origin='author',form='footnote',label=str(n),body=[dict(segment_id=z['id'])],source_locations=body['source_locations'])
    if z.get('description_ja'):note['description_ja']=z['description_ja']
    d['notes'].append(note)
    for occ_i,x in enumerate(refs[n],1):
        rr=dict(id=f'{sec}-ref-{n}'+(f'-{occ_i}' if len(refs[n])>1 else ''),kind='note',origin='source',status='verified',
                **{'from':x,'to':dict(type='note',id=key)})
        d['references'].append(rr)
d['scope']['included'][0]['description_ja']='標題・刊記・著者序文、第1～8章本文と原注累計335件の通し初稿（電子翻刻17422行まで）。第8章の左右対照と限定不掲載は各欄の編注を参照。'
d['scope']['known_gaps'][0]['description_ja']='第9～10章（電子翻刻17427行以降）・後付の断片は未統合。第1～7章の限定非転記は『ネイサン・ヘイル』の具体操作1句、『放蕩者』自死場面の実在薬剤名1語、『ジョン王』二欄の拘束から加害への具体順2箇所。第8章の限定非転記は別記。引用権利、原刊目次・図、全稿対照は未完。'
for group in sorted({x[0] for x in rights_units.values()}):
    ids=[i for i,x in rights_units.items() if x[0]==group]
    d['scope']['known_gaps'].append(dict(source_id=sid,segment_ids=ids,description_ja='第8章引用例。該当段落または表セル内に、原刊／出典、収録を見送る理由、必要な版の情報を表示。ベイカーの解説や著者原注は残す。'))
d['provenance']['chapter_8_progress']=dict(coverage_start_source_line=12551,coverage_end_source_line=17422,next_source_line=17427,chapter_8_original_notes=72,staged_translation_units=len(e),integrated_body_units=len(emit),tables=sum(k=='table' for k,_ in groups),table_cells=sum(len(m) for (k,_),m in groups.items() if k=='table'),declared_omissions_and_holds={i:dict(quote_id=x[0],reason=x[1],original_segments=x[2],source_lines=list(x[3:])) for i,x in rights_units.items()},comparison_bibliography=quote_meta)
assert len(d['notes'])==335
# Validate no third-party strings from a held input enter the emitted segments.
by_id={t['id']:t for t in emit}
for i,x in rights_units.items():
    t=by_id[i]
    assert t['source_text'] is None and t['issues']
    orig=next(z for z in e if z['id']==i)
    if x[1]!='omit_source': assert t['translation_ja']!=orig['ja']
sane=next(t for t in emit if t['id']=='dt-c08a-02-002')
assert sane['source_text'] is None and '編注' in sane['translation_ja'] and '［1］' in sane['translation_ja']
assert sum(len(m) for (k,_),m in groups.items() if k=='table')==137

assert len({z['id'] for z in d['segments']})==len(d['segments'])
# Record comparison information as structured scalar lists, not Python tuples.
d['provenance']['chapter_8_progress']['comparison_bibliography']={k:list(v) for k,v in quote_meta.items()}
sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')))
from translation_yaml import validate_document
err=validate_document(d,p.parent)
if err:
    print('VALIDATOR',len(err))
    print('\n'.join(map(str,err[:90])))
    raise ValueError('validation failed')
class Dumper(yaml.SafeDumper):
    def ignore_aliases(self,data): return True
    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,False)
def scalar(dr,s):
    return dr.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s and not any(l.endswith(' ') for l in s.splitlines()) else '"')
Dumper.add_representer(str,scalar)
out=yaml.dump(d,Dumper=Dumper,allow_unicode=True,sort_keys=False,width=168).encode('utf-8')
assert yaml.safe_load(out)==d
tmp=w/'ch08-validated-candidate.yaml';tmp.write_bytes(out)
print('Baker candidate',len(d['segments']),len(d['notes']),len(emit),len(rights_units),sha256(out).hexdigest(),len(out))
if '--commit-draft' in sys.argv:
    assert p.read_bytes()==ob
    f=p.with_suffix('.yaml.new');assert not f.exists();f.write_bytes(out);f.replace(p)

