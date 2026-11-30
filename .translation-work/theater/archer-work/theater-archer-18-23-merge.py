from pathlib import Path
from collections import Counter
import copy, hashlib, json, os, re, sys, yaml
D=Path(__file__).resolve().parent
BASE='https://archive.org/details/cu31924026078448'
ROOT=D.parents[2]
sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')))
from translation_yaml import load_document, validate_document
C=D.parent/'drafts/archer/play-making-en-ja.yaml'
W=D/'chapter18-23'
OLD='14a3163c1323a0744dc95eff1eae4fceefd1013ddcf7e7770858f5c63fbc9e9a'
PG='pg-10865-2024'
PDF='chapman-hall-london-1912'
PGH='8885b04b447710403dc53e4b6c7accce05b8270e485e14ddab6b1b420e2f66f8'
PDFH='95122bfa13e26ae67c2c2eea4e505ddd983ce2cec3270371ffd85b6deece781c'
H='''215803080b0888b1db61c47989b5d3461a9ba56db988d116de94267fc5c76839
f1418c25ca32954e735e80af5fa95bb9cd27de1b55ce26b66bcae33a816d78cd
95d6090e02a56ffd34a8d55d6eab1f4151926a7785be9e86f16f2f8eb62a7006
e063d116ee1db0f39d105d615eb621d97e882c9f36a4686521ca86e93d7a38ad
f5c2b83b11b72f078e00a029787d7dfd540131f0c7430444a5ad2c78efaa2848
b0cddd3398dabe57efd80456aaa2e815598c1a8d775a592bb00d3320da097b7a'''.split()
def sha(x): return hashlib.sha256(x).hexdigest()
def read(p,h):
    b=p.read_bytes()
    assert sha(b)==h,p
    return b

def one(s,needle,end=False):
    if end:
        assert s.endswith(needle)
        start=len(s)-len(needle)
    else:
        assert s.count(needle)==1,(needle,s)
        start=s.index(needle)
    return dict(start=start,end=start+len(needle),exact=needle)

def paper(p,q=None):
    o=dict(source_id=PDF,precision='page',pdf_page=p,url=f'{BASE}/page/n{p-1}/mode/1up')
    if p not in (257,297): o['printed_page']=str(p-14)
    if q and q!=p:
        assert q>p
        o.update(pdf_page_end=q,printed_page_end=str(q-14))
    return o

def eid(s):
    m=re.fullmatch(r'(pm-c(?:18|19|2[0-3]))-note-(\d+)(-.+)?',s)
    return f'{m[1]}-n{int(m[2]):02d}-body{m[3] or ""}' if m else s

def clean(r,pg):
    a,b=r['line_start'],r['line_end']
    s='\n'.join(x.strip() for x in pg[a-1:b])
    if r['kind'] not in ('verse','list_item','quotation'): s=' '.join(s.splitlines()).replace(' --','--')
    if r['kind']=='note_body':
        if not r.get('note_continuation'):
            assert s.startswith('[Footnote ')
            s=re.sub(r'^\[Footnote (\d+): ',r'[\1] ',s)
        if s.endswith(']'): s=s[:-1]
    ann=[]
    while m:=re.search(r'_([^_]+)_',s):
        s=s[:m.start()]+m[1]+s[m.end():]
        ann.append(dict(side='source',kind='emphasis',span=dict(start=m.start(),end=m.start()+len(m[1]),exact=m[1])))
    assert s==r['source_text'] and ann==r.get('annotations',[]),r['id']

class Dumper(yaml.SafeDumper):
    def ignore_aliases(self,data): return True
    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,False)
    def represent_scalar(self,tag,value,style=None):
        if tag=='tag:yaml.org,2002:str':
            if '\n' in value: style='|'
            elif re.fullmatch(r'(pm-|pg-|william-archer|chatgpt|archer-play-making-1912|chapman-hall-london-1912)[A-Za-z0-9-]*',value): style='"'
        return super().represent_scalar(tag,value,style)


def segment(book,by,r,pg,seen):
    a,b=r['line_start'],r['line_end']
    seen.update(i for i in range(a,b+1) if pg[i-1].strip())
    clean(r,pg)
    ident=eid(r['id'])
    assert ident not in by
    k,st,j=r['kind'],r['source_text'],r['translation_ja']
    if k=='note_body' and not r.get('note_continuation'):
        j=re.match(r'^\[\d+\]',st)[0]+' '+j
    if k=='heading':
        tag,field=ident.split('-')[1:]
        j=by['pm-toc-'+tag]['translation_ja'].split('\u3000')[int(field=='heading')]
    line=dict(source_id=PG,precision='line',line_start=a)
    if a!=b: line['line_end']=b
    x=dict(id=ident,section_id=r['section_id'],kind=k,origin='source',source_text=st,source_languages=['en'],
           source_locations=[line,paper(r['pdf_page'],r.get('pdf_page_end'))],translation_ja=j,translation_status='draft')
    for k in ('annotations','source_kind'):
        if r.get(k): x[k]=r[k]
    book['segments'].append(x)
    by[ident]=x

def ref(book,ident,kind,x,ns,nj,dst,mode='segment',ev=None,end=False):
    src=dict(segment_id=x['id'],source_span=one(x['source_text'],ns,end),translation_span=one(x['translation_ja'],nj,end))
    result=dict(id=ident,kind=kind,origin='source',**{'from':src},to=dict(type=mode,id=dst),status='verified')
    if ev: result['evidence']=copy.deepcopy(ev)
    book['references'].append(result)

def chapter(book,by,f,pg,seen):
    book['sections'].extend(f['sections'])
    for r in f['rows']: segment(book,by,r,pg,seen)
    for e in f['exceptions']:
        x=by[eid(e['segment_id'])]
        typ=e['type']
        if typ=='electronic_separator':
            x['source_kind']='electronic_separator'
            text=''
        elif typ in ('word_variant','punctuation_variant'):
            assert e['pg_reading'] in x['source_text'],e
            text=e['first_edition_reading']
        elif typ=='paragraph_boundary': text='M. Brieux experienced'
        else: continue
        x.setdefault('source_variants',[]).append(dict(kind='comparison',text=text,
            source_locations=[paper(e['pdf_page'],e.get('pdf_page_end'))],description_ja=e['reason_ja']))
    for s in f['sections']:
        dst=s['id']+'-number'
        t=by['pm-toc-'+s['id'][3:]]
        if s['kind']=='part':
            es,ja=by[dst]['source_text'],by[dst]['translation_ja']
        else:
            es=ja=t['source_text'].rsplit('\u3000',1)[-1]
            assert by[dst]['source_locations'][1]['printed_page']==es
        ref(book,t['id']+'-ref','cross_reference',t,es,ja,dst,ev=t['source_locations'],end=s['kind']=='chapter')
    for n in f['notes']:
        label=n['label']
        nid=f"pm-c{f['chapter']}-n{int(label):02d}"
        body=[eid(r) for r in n.get('body_segment_ids',[n['segment_id']])]
        p=n['pdf_page']
        lst=[by[r]['source_locations'][1] for r in body]
        q=max(l.get('pdf_page_end',l['pdf_page']) for l in lst)
        pp=n.get('printed_label',label)
        desc=(f'初版{p-14}頁下欄の原注{pp}。' if p==q else f'初版{p-14}–{q-14}頁下欄の原注{pp}。')
        if pp!=label: desc+=f'電子翻刻は章内通番[{label}]。本文参照と注の表示はこれに従う。'
        book['notes'].append(dict(id=nid,origin='author',label=label,body=[dict(segment_id=r) for r in body],form='footnote',
            source_locations=[by[r]['source_locations'][0] for r in body]+[paper(p,q)],description_ja=desc))
        ref(book,nid+'-ref','note',by[n['target_segment_id']],n['source_marker'],n['translation_marker'],nid,'note')
        if n.get('internal_target_id'):
            ref(book,nid+'-chapter-ref','cross_reference',by[body[0]],'Chapter XIX.','第19章。',n['internal_target_id'],ev=[paper(p)])

def main(write):
    read(C,OLD)
    book=load_document(C)
    old=copy.deepcopy(book)
    assert old['segments'][-1]['id']=='pm-c17-n02-body'
    assert not validate_document(book,ROOT)
    pg=read(D/'theater-drama-10865.source',PGH).decode('utf-8-sig').splitlines()
    read(D/'cu31924026078448.pdf',PDFH)
    read(D/'cu31924026078448_djvu.xml','d27238787d0b1c812d7c19aee7c2cec12143a551e689f89a5e750753c0d838a3')
    by={x['id']:x for x in book['segments']}
    seen=Counter()
    for n,h in enumerate(H,18):
        f=json.loads(read(W/f'c{n}.json',h))
        assert [n,PGH,PDFH]==[f['chapter'],f['pg_source_sha256'],f['first_edition']['sha256']]
        chapter(book,by,f,pg,seen)
    expected={i for i in range(7511,9544) if pg[i-1].strip()}
    assert len(expected)==1843 and set(seen)==expected and set(seen.values())=={1}
    sub=book['segments'][len(old['segments']):]
    assert sum(s.get('source_kind')=='electronic_separator' for s in sub)==12
    assert sum(bool(v['text']) for s in sub for v in s.get('source_variants',[]))==6
    book['scope']['included'][0]['description_ja']='電子翻刻を底本として、1912年ロンドン初版の全5部23章の本文・引用・原注を収録する（本文末は電子翻刻9543行）。'
    book['scope']['included'][1]['description_ja']='初版の略扉・標題紙・献辞・著者前書き・目次ix–x頁の順序と内容を復元した。第18–23章は初版紙面と対照した。電子版にない初版巻末の書誌案内313–316頁と索引317–322頁も収録対象。'
    book['scope']['known_gaps']=[dict(source_id=PDF,description_ja='初版の巻末書誌案内313–316頁・索引317–322頁の統合と、原刊目次の巻末二項からのリンクは未実施。全巻の独立対訳校正・刊行判定は別途行う。')]
    ids=[]
    counts={}
    for k in ('sections','segments','notes','references'):
        assert book[k][:len(old[k])]==old[k]
        counts[k]=len(book[k])-len(old[k])
        ids.extend(x['id'] for x in book[k])
    assert len(ids)==len(set(ids)),[x for x,n in Counter(ids).items() if n>1]
    assert counts==dict(sections=8,segments=163,notes=19,references=28),counts
    assert book['workflow']==old['workflow']
    out=yaml.dump(book,Dumper=Dumper,allow_unicode=True,sort_keys=False,width=160).encode('utf-8')
    candidate=W/'archer-18-23-integrated-candidate.yaml'
    candidate.write_bytes(out)
    assert load_document(candidate)==book
    errors=validate_document(book,ROOT)
    assert not errors,errors
    print('VALID',sha(out),counts,'lines',len(expected),'globally unique ids',len(ids))
    if write:
        tmp=W/'archer-18-23-atomic-write.tmp'
        read(C,OLD)
        assert not tmp.exists() and tmp.resolve().is_relative_to(D)
        tmp.write_bytes(out)
        os.replace(tmp,C)
        read(C,sha(out))
        print('CENTRAL',C)

if __name__=='__main__':
    assert sys.argv[1:] in ([],['--write-central'])
    main(sys.argv[1:]==['--write-central'])
