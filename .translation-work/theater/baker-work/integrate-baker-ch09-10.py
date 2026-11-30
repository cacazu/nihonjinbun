
from pathlib import Path
from hashlib import sha256
from collections import Counter,defaultdict
from itertools import groupby
import re,sys,json,yaml
from lxml import html
w=Path(__file__).resolve().parent
p=w.parent/'drafts/baker/dramatic-technique-en-ja.yaml'
ob=p.read_bytes(); oldsha=sha256(ob).hexdigest()
assert oldsha=='7893553a09cea319e608dcd51b7241e95bc5d73531ed84269a88e787dac7407c'
d=yaml.safe_load(ob);assert (len(d['segments']),len(d['notes']))==(3119,335)
fixed=(w/'theater-drama-36580.source').read_bytes()
assert sha256(fixed).hexdigest()=='c58bf6253b0f390ecf15208ceaf2cb518f0bd04102a8ba7b66db727b5c0907cb'
ls=fixed.decode('latin1').splitlines()
htmlp=w/'theater-drama-36580.htm'
assert sha256(htmlp.read_bytes()).hexdigest()=='a9f11f2017a23c2f5b267f3743f549f8aee224383c473642e337f880fbbe4625'
ht=html.parse(str(htmlp))
file9=[q for q in sorted(w.glob('ch09-*.json')) if re.fullmatch(r'ch09-[A-C]-\d\d\.json',q.name)]
file10=[q for q in sorted(w.glob('ch10-*.json')) if re.fullmatch(r'ch10-\d\d\.json',q.name)]
rd=lambda p:json.loads(p.read_text(encoding='utf8'))
nine=[z for q in file9 for z in rd(q)]
nbody=[z for z in nine if z['line_end']<20789]
nnote=[z for z in nine if z['line_end']>=20789]
ten=[z for q in file10 for z in rd(q)]
tnote=rd(w/'ch10-notes-01-05.json')
assert (len(nine),len(nnote),len(ten),len(tnote))==(662,17,19,5)
def cov(a,b,rows,expect_missing=()):
    got={i for z in rows for i in range(z['line_start'],z['line_end']+1) if ls[i-1].strip()}
    exp={i for i in range(a,b+1) if ls[i-1].strip()}
    assert not got-exp and exp-got==set(expect_missing),(a,b,sorted(got-exp)[:20], sorted(exp-got)[:30])
    return len(got)
print('fixed nonblank',cov(17427,20828,nine),cov(20829,21208,ten+tnote,(21194,)))
sid='pg-36580-2011';hid='pg-36580-html';bid='houghton-mifflin-1919'
paper='https://archive.org/details/dramatictechniqu00bake/page/'
figs={18027:(435,'img444.jpg','/html/body/div[211]/img'),18047:(436,'img445.jpg','/html/body/div[212]/img'),18061:(437,'img446.jpg','/html/body/div[214]/img'),18082:(439,'img448.jpg','/html/body/div[216]/img'),18097:(441,'img450.jpg','/html/body/div[218]/img'),18120:(443,'img452.jpg','/html/body/div[220]/img'),18150:(445,'img454.jpg','/html/body/div[222]/img')}
textmark={17633:(425,'/html/body/div[200]/p[2]'),18172:(446,'/html/body/div[223]/p[1]'),18321:(450,'/html/body/div[225]/p[3]'),18379:(451,'/html/body/div[226]/p[2]')}
def point(z):
    a,b=z['line_start'],z['line_end']
    r=[dict(source_id=sid,precision='line',line_start=a,line_end=b)]
    if xp:=z.get('xpath'):
        assert len(ht.xpath(xp))==1,(z['id'],xp)
        r.append(dict(source_id=hid,precision='block',xpath=xp))
    if pg:=z.get('printed_page'):
        calc=dict(source_id=bid,precision='page',printed_page=str(pg),url=paper+str(pg)+'/mode/1up')
        pgend=str(z.get('printed_page_end') or pg)
        if str(pg)!=pgend:calc['printed_page_end']=pgend
        r.append(calc)
    return r
def span(s,x,start=0):
    a=s.index(x,start);return dict(start=a,end=a+len(x),exact=x)
def raw_text(z):
    sep='\n' if z['kind'] in ('cast_list','verse') else ' '
    return sep.join(x.strip().replace('_','') for x in ls[z['line_start']-1:z['line_end']])
def normalize_src(z,j,letter):
    ks=re.findall(r'［(\d+)］',j)
    s=z.get('source_text') or raw_text(z)
    for label in ks:
        if f'[{label}]' in s:continue
        if '[%s]'%label in raw_text(z) or z.get('note_numbers'):
            ss,cn=re.subn(r'(?<=[.!””?"a-z])'+label+r'(?=\s*[.)]?$)',f'[{label}]',s,count=1)
            s=ss if cn else s.rstrip()+f'[{label}]'
    return s
def add(sec,z,j,s,issues=None):
    k=z['kind']
    if k not in ('heading','table_cell','verse','figure_text','note_body','list_item'):
        nk='list_item' if k=='cast_member' else 'paragraph'
    else:nk=k
    t=dict(id=z['id'],section_id=sec,kind=nk,origin='source',source_text=s,source_languages=['en'],source_locations=point(z),translation_ja=j,translation_status='partial' if issues else 'draft')
    if nk!=k and k not in ('prose','paragraph','quotation'):
        t['source_kind']=k
    if issues:t['issues']=issues
    d['segments'].append(t)
    return t
def marks(j):return [int(x) for x in re.findall(r'［(\d+)］',j)]
def cj(j):return re.sub(r'〔原注(\d+)〕',lambda m:f'［{m[1]}］',j)
def sourcemark(t,n):
    src=t['source_text']
    return ({'source_span':span(src,f'[{n}]')} if src and f'[{n}]' in src else {})
ch9='dt-c09';ch10='dt-c10'; rights=[]; diagram_ids=[]; notes_by_c={}; group_details={}; a_pending=defaultdict(list)
for (cs,rs,ns,letter) in ((ch9,nbody,nnote,'i'),(ch10,ten,tnote,'j')):
    d['sections'].append(dict(id=cs,parent_id=None,kind='chapter',origin='source',heading_segment_ids=[z['id'] for z in rs[:2]]))
    cnotes=cs+'-notes'; nh=cnotes+'-heading'
    d['sections'].append(dict(id=cnotes,parent_id=cs,kind='section',origin='source',heading_segment_ids=[nh]))
    bulk=defaultdict(list); call=defaultdict(list); review_conditions=[]
    def key(z):
        h=z.get('publication_status','')
        return ('hold',z.get('quote_id'),h) if h.startswith('hold_') and not z.get('table_id') else ('only',z['id'])
    for unit_key,chunk in groupby(rs,key):
        same=list(chunk); z=same[0]; j=cj(z['ja']); issues=None
        a=z['line_start']
        if a==20829: j='第10章'
        if a in figs:
            pg,fn,xp=figs[a]
            z={**z,'xpath':xp,'printed_page':pg};diagram_ids.append((z['id'],pg,fn,xp))
        elif a in textmark:
            pg,xp=textmark[a]
            z={**z,'xpath':xp,'printed_page':pg}
        elif a in (17427,17429):
            title_xpath={17427:'/html/body/p[620]',17429:'/html/body/p[621]'}[a]
            z={**z,'xpath':title_xpath,'printed_page':420}
        if unit_key[0]=='hold':
            lab=z.get('source_title') or '無署名シナリオ'
            spanpages=f'{z["printed_page"]}頁' if z['printed_page']==same[-1]['printed_page_end'] else f'{z["printed_page"]}～{same[-1]["printed_page_end"]}頁'
            msg=f'原刊{spanpages}の引用例『{lab}』。脚色者または原発表を確定できないため、引用原文と再訳の掲載を留保。'
            j='〔編注：'+msg+'〕'+''.join(f'［{n}］' for n in sorted(set(x for y in same for x in marks(cj(y['ja'])))))
            z={**z,'line_end':max(x['line_end'] for x in same),'printed_page_end':same[-1]['printed_page_end']}
            s=None
            issues=[dict(kind='source_untranscribed',status='open',message_ja=msg)]
            rights.append(dict(id=z['id'],lines=[z['line_start'],z['line_end']],case=unit_key[1],private_units=len(same),source_authority=z.get('web_authority') or z['primary_authority'],evidence_ja=z.get('source_identity_note_ja')))
        elif z.get('omit_source'):
            assert z['translation_status']=='safety_excluded_display_note'
            s=None
            issues=[dict(kind='source_untranscribed',status='resolved',message_ja=z['editorial_reason_ja'])]
            review_conditions.append(z['id'])
        else:
            s=normalize_src(z,j,letter)
            if z.get('embedded_quote'):
                assert z['id']=='dt-c09b-02-016'
                a1=s.index('“'); a2=s.rindex('”')+1
                b1=j.index('「'); b2=j.rindex('」')+1
                assert (a1,a2,b1,b2)==(1179,2303,437,852)
                en='[Editorial note: the quotation from Archibald Henderson’s European Dramatists, pp. 175–176, is not reproduced pending bibliographic verification.]'
                jp='〔編注：アーチボルド・ヘンダーソン『ヨーロッパの劇作家たち』175～176頁からの引用。ベイカーが自ら述べる前半は載せ、米英両版の発行日を確認するまで引用部分の原文・再訳は載せない。〕'
                s=s[:a1]+en+s[a2:];j=j[:b1]+jp+j[b2:]
                issues=[dict(kind='source_untranscribed',status='open',message_ja=jp)]
                rights.append(dict(id=z['id'],lines=[z['line_start'],z['line_end']],case='henderson-european-dramatists',private_units=1,source_authority=z['embedded_quote']['web_authority'],evidence_ja=z['embedded_quote']['source_identity_note_ja']))
            if z.get('provenance_status')=='needs_original_attribution':
                a_pending[z['quote_id']].append(z['id'])
        t=add(cs,z,j,s,issues)
        for n in marks(j):call[n].append(dict(segment_id=t['id'],translation_span=span(j,f'［{n}］'),**sourcemark(t,n)))
        if tb:=z.get('table_id'):
            bulk[('table',tb)].append(dict(segment_id=t['id'],row=z['row'],column=z['column']))
            if (z.get('colspan') or 1)>1 or (z.get('rowspan') or 1)>1:
                group_details.setdefault(tb,[]).append(dict(id=t['id'],row=z['row'],column=z['column'],colspan=z.get('colspan',1),rowspan=z.get('rowspan',1)))
        elif z.get('quote_id') and unit_key[0]!='hold' and z['kind']!='heading':
            bulk[('quotation',f'{cs}-quote-{z["quote_id"]}')].append(dict(segment_id=t['id']))
        if z.get('source_author') and s and z.get('quote_id') and not z.get('embedded_quote') and z['kind'] not in ('paragraph','heading','prose'):
            a=z['source_author'];st=z.get('source_title',z['quote_id']); se=re.split(r'\[\d+\]',s,maxsplit=1)[0].strip();je=re.split(r'［\d+］',j,maxsplit=1)[0].strip()
            if se and je:
                t['attributions']=[dict(voice='quoted_person',name_ja=a,name_original=a,source_span=span(s,se),translation_span=span(j,je),evidence_ja=f'本文掲載の劇例（原題・作家情報：{st}）。')]
    for (k,g),m in bulk.items():
        d['groups'].append(dict(id=g,kind=k,members=m,separator='\n',description_ja='原刊の左右稿比較。行・欄の順序を保持。' if k=='table' else 'ベイカーの挙げる劇例・台本例。'))
    print(cs,'units',sum(z['section_id']==cs for z in d['segments']),'tables',sum(k=='table' for k,_ in bulk),'cells',sum(len(m) for (k,_),m in bulk.items() if k=='table'),'note refs',dict((n,len(h)) for n,h in sorted(call.items())))
    if letter=='i': assert len(call)==16 and all(len(v)==1 for v in call.values())
    else: assert len(call)==5 and all(len(v)==1 for v in call.values())
    start=20789 if letter=='i' else 21194
    labrows={int(z.get('note_number') or z['label']):z for z in ns if z['kind'] in ('note','note_body')}
    assert set(labrows)==set(call)
    # In the print edition these notes were on individual pages. The chapter-end
    # wrapper makes the digitized references readable without claiming paper structure.
    hg=dict(id=nh,line_start=start,line_end=start,kind='heading')
    add(cnotes,hg,'原注',ls[start-1].strip())
    for n,z in sorted(labrows.items()):
        z={**z,'kind':'note_body'}
        j=cj(z['ja'])
        if letter=='j' and n==2:j=j.replace('劇の作り方','戯曲の書き方')
        s=z.get('source_text') or raw_text(z)
        v=add(cnotes,z,j,s)
        nk=f'{cs}-note-{n}' 
        d['notes'].append(dict(id=nk,origin='author',form='footnote',label=str(n),body=[dict(segment_id=v['id'])],source_locations=v['source_locations']))
        d['references'].append(dict(id=f'{cs}-ref-{n}',kind='note',origin='source',status='verified',**{'from':call[n][0],'to':dict(type='note',id=nk)}))
    notes_by_c[cs]=len(labrows)
    if review_conditions:
        d['scope']['known_gaps'].append(dict(source_id=sid,segment_ids=review_conditions,description_ja='『キスメット』の比較稿で再現可能な危害手順の細部だけ限定非転記。構成・人物・台詞および劇中の結果は注記付きで残す。'))
assert len(d['notes'])==356
assert len({z['id'] for z in d['segments']})==len(d['segments'])
d['provenance']['chapter_9_10_progress']=dict(fixed_pg_line_ranges=[[17427,20828],[20829,21208]],private_input_units=[len(nine),len(ten)+len(tnote)],chapter_9_raw_plans_pending_author_attribution=dict(a_pending),chapter_9_diagram_index=[list(x) for x in diagram_ids],chapter_9_plain_diagram_marks={str(k):list(v) for k,v in textmark.items()},rights_omission_register=rights,table_merged_cells=group_details,original_notes=notes_by_c)
d['scope']['included'][0]['description_ja']='標題・刊記・序文、第1～10章本文と原注356件の初稿（電子翻刻21208行まで）。比較表、原注呼出位置、限定非掲載は個別に示す。'
d['scope']['known_gaps'][0]['description_ja']=d['scope']['known_gaps'][0]['description_ja'].replace('第9～10章（電子翻刻17427行以降）・後付の断片は未統合。','原刊目次、索引・後付（電子翻刻21209行以降）と図7点は別紙。')
d['scope']['known_gaps'].append(dict(source_id=sid,segment_ids=[x['id'] for x in rights],description_ja='第9章の一部の引用例は、英国／米国版の関係または脚色の作者・公刊を確定するまで原文・再訳を留保。ベイカーの論述と原注は収録。'))
sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')))
from translation_yaml import validate_document
err=validate_document(d,p.parent)
if err:print('VALIDATOR',len(err),'\n'.join(err[:40]));raise ValueError(len(err))
class Dumper(yaml.SafeDumper):
    def ignore_aliases(self,data):return True
    def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
def scalar(dr,s):return dr.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s and not any(l.endswith(' ') for l in s.splitlines()) else '"')
Dumper.add_representer(str,scalar)
out=yaml.dump(d,Dumper=Dumper,allow_unicode=True,sort_keys=False,width=168).encode('utf8')
assert yaml.safe_load(out)==d
tmp=w/'ch09-10-validated-candidate.yaml';tmp.write_bytes(out)
if '--write' in sys.argv:
 assert p.read_bytes()==ob
 temp=p.with_suffix('.yaml.new');assert not temp.exists();temp.write_bytes(out);temp.replace(p)
print('C9/10 candidate',len(d['segments']),len(d['notes']),sha256(out).hexdigest(),len(out))

