from pathlib import Path
import copy,hashlib,json,os,re,sys,xml.etree.ElementTree as E
import yaml
D=Path(__file__).resolve().parent
ROOT=D.parents[3]
WORK=D.parents[1]/'drafts/fuchs'
FILE=WORK/'fuchs-revolution-of-the-theatre-de-ja.yaml'
SOURCE='uoft-1909'
URL='https://archive.org/details/dierevolutiondes00fuchuoft'
MAN=D/'fuchs-1909-scandata.xml'
SYS=(Path(__file__).resolve().parents[5] / 'book-sources/translated-yaml/scripts')
sys.path.insert(0,str(SYS))
from translation_yaml import load_document,validate_document
def sha(x): return hashlib.sha256(x).hexdigest()
def locate(p,q=None):
    o=dict(source_id=SOURCE,precision='page',url=f'{URL}/page/n{MAP[p]}/mode/1up',printed_page=str(p))
    if q and p!=q:
        assert p<q and q in MAP
        o['printed_page_end']=str(q)
    return o
def span(x,t):
    assert x.count(t)==1,(t,x[:120])
    i=x.index(t)
    return dict(start=i,end=i+len(t),exact=t)
class Q(str): pass
class L(str): pass
class Dumper(yaml.SafeDumper):
    def ignore_aliases(self,x): return True
    def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
Dumper.add_representer(Q,lambda d,v:d.represent_scalar('tag:yaml.org,2002:str',v,style='"'))
Dumper.add_representer(L,lambda d,v:d.represent_scalar('tag:yaml.org,2002:str',v,style='|'))
def quote(o):
    if isinstance(o,str):return (L if '\n' in o else Q)(o)
    if isinstance(o,dict):return {k:quote(v) for k,v in o.items()}
    if isinstance(o,list):return [quote(v) for v in o]
    return o
def unambiguous(s,q):
    i=s.index(q)
    return dict(start=i,end=i+len(q),exact=q)

def addref(book,ident,k,src,source_span,ja,dst,dtype,origin):
    f=dict(segment_id=src['id'])
    if source_span: f['source_span']=span(src['source_text'],source_span)
    if ja: f['translation_span']=span(src['translation_ja'],ja)
    book['references'].append(dict(id=ident,kind=k,origin=origin,**{'from':f},to=dict(type=dtype,id=dst),status='verified'))

def compose(conf,write):
    orig=FILE.read_bytes(); assert sha(orig)==conf['base_sha256']
    old=load_document(FILE)
    # Repair the inherited half-title section/segment collision without changing content IDs.
    for candidate in old['sections']:
        if candidate['id']=='half-title':
            candidate['id']='half-title-section'
            assert candidate['heading_segment_ids']==['half-title']
            for unit in old['segments']:
                if unit['section_id']=='half-title': unit['section_id']='half-title-section'
            for part in old['scope']['included']:
                part['section_ids']=['half-title-section' if i=='half-title' else i for i in part.get('section_ids',[])]
            assert not any(x.get('parent_id')=='half-title' for x in old['sections'])
            assert not any(x['to']=={'type':'section','id':'half-title'} for x in old['references'])
    b=copy.deepcopy(old)
    assert b['segments'][-1]['id']==conf['last']
    assert not validate_document(b,WORK)
    sec=conf['section']
    start,end=conf['start'],conf['end']
    byid={x['id']:x for x in b['segments']}
    codes=[]
    for j in conf['files']:
        codes.extend(json.loads((D/j).read_bytes()))
    for ident,k,p,q,de,ja in codes:
        if ident=='chapter-03-separator-05': ident='chapter-03-separator-02'
        assert ident not in byid and p<=q<=end and de.strip() and ja.strip()
        x=dict(id=ident,section_id=sec,kind=k,origin='source',source_text=de,source_languages=['de'],
               source_locations=[locate(p,q)],translation_ja=ja,translation_status='draft')
        byid[ident]=x
        b['segments'].append(x)
    for ident,where,kind,words in conf.get('emphasis',[]):
        x=byid[ident]
        text=x['source_text' if where=='source' else 'translation_ja']
        x.setdefault('annotations',[]).append(dict(side=where,kind=kind,span=unambiguous(text,words)))
    for row in conf.get('attributions',[]):
        ident, name, person, st, jt, evidence=row
        x=byid[ident]
        x.setdefault('attributions',[]).append(dict(voice='quoted_person',name_ja=name,name_original=person,
          source_span=unambiguous(x['source_text'],st),translation_span=unambiguous(x['translation_ja'],jt),evidence_ja=evidence))
    for ident,tgt,body,lab,origin,st,jt in conf.get('notes',[]):
        x,y=byid[tgt],byid[body]
        if origin=='translator':
            y['origin']='translator'
            y['source_languages']=[]
            y['source_text']=None
        b['notes'].append(dict(id=ident,origin=origin,label=lab,form='footnote',source_locations=y['source_locations'],body=[dict(segment_id=body)]))
        addref(b,ident+'-link','note',x,st,jt,ident,'note','source' if origin=='author' else origin)
    se=next((u for u in b['sections'] if u['id']==sec),None)
    if not se:
        assert codes[0][1]=='heading' and codes[0][0]==sec+'-heading'
        b['sections'].append(dict(id=sec,parent_id=None,kind=conf.get('section_kind','chapter'),
                                  origin='source',heading_segment_ids=[sec+'-heading'],source_locations=[locate(start,end)]))
        b['scope']['included'][0]['section_ids'].append(sec)
    else:
        assert start==int(se['source_locations'][0]['printed_page'])
        se['source_locations']=[locate(start,end)]
    b['scope']['included'][0]['description_ja']=conf['scope_done']
    b['scope']['known_gaps'][0]['description_ja']=conf['scope_left']
    assert b['segments'][:len(old['segments'])]==old['segments']
    assert all(old[k]==b[k] for k in old.keys()-{'segments','sections','scope','notes','references'})
    ids=[x['id'] for k in ('sections','segments','notes','references','assets','figures') for x in b[k]]
    assert len(ids)==len(set(ids))
    out=yaml.dump(quote(b),Dumper=Dumper,allow_unicode=True,width=100000,sort_keys=False,line_break='\n').encode('utf8')
    candidate=D/(conf['name']+'-candidate.yaml')
    candidate.write_bytes(out)
    assert load_document(candidate)==b
    errors=validate_document(b,WORK)
    assert not errors,errors
    print('VALID',sha(out),len(b['segments']),len(b['notes']),len(b['figures']),b['segments'][-1]['id'])
    if write:
        assert FILE.read_bytes()==orig
        tmp=D/(conf['name']+'-write.tmp')
        assert not tmp.exists()
        tmp.write_bytes(out)
        os.replace(tmp,FILE)
        assert FILE.read_bytes()==out
if __name__=='__main__':
    assert sha(MAN.read_bytes())=='1affbe88421ef3eca692cb19e3609a492590e3a8b1aa718b28386dc663a89729'
    MAP={int(t.findtext('pageNumber')):int(t.attrib['leafNum']) for t in E.parse(MAN).findall('.//page') if (t.findtext('pageNumber') or '').isdigit()}
    assert MAP[79]==101 and MAP[290]==340
    conf=json.loads((D/sys.argv[1]).read_bytes())
    compose(conf,'--write' in sys.argv)
