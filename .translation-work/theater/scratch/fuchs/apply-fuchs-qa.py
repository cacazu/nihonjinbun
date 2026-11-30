from pathlib import Path
import copy,hashlib,importlib.util,json,os,sys,re,datetime
import yaml
D=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('fuchs_composer',D/'continue-1909.py')
h=importlib.util.module_from_spec(spec); spec.loader.exec_module(h)
BASE='920294a9b4a794a6fbc3d97b68928540a2c944e5c5b3f78b045f45f57cbb14fc'
FILE=h.FILE
sha=lambda b:hashlib.sha256(b).hexdigest()
raw=FILE.read_bytes()
assert sha(raw)==BASE
b=h.load_document(FILE)
old=copy.deepcopy(b)
u={s['id']:s for s in b['segments']}
S='source_text'; J='translation_ja'

def walk_span(o,kind,ctx=None):
    if isinstance(o,list):
        for i in o: yield from walk_span(i,kind,ctx)
    elif isinstance(o,dict):
        if set(('start','end','exact'))<=o.keys():
            if ctx==kind: yield o
            return
        for k,v in o.items():
            q={'source_span':'source','translation_span':'ja'}.get(k,ctx)
            yield from walk_span(v,kind,q)

def spans(s,kind):
    yield from walk_span({k:v for k,v in s.items() if k!='annotations'},kind)
    for a in s.get('annotations',[]):
        if a['side']==('source' if kind=='source' else 'translation'):
            yield a['span']
    for ref in b['references']:
        if ref['from']['segment_id']==s['id']:
            yield from walk_span(ref['from'],kind)
    if kind=='source':
        for group in b['scope'].values():
            for item in group:
                for r in item.get('source_ranges',[]):
                    if r['segment_id']==s['id']: yield r['span']

log=[]
def replace(i,kind,a,c,n=1,why=''):
    assert kind in ('source','ja')
    s=u[i]; key={'source':S,'ja':J}[kind]; txt=s[key]
    if txt.count(a)!=n: raise ValueError((i,kind,a,txt.count(a),n,why))
    for start in reversed([m.start() for m in re.finditer(re.escape(a), txt)]):
        stop=start+len(a); delta=len(c)-len(a)
        new=txt[:start]+c+txt[stop:]
        for sp in spans(s,kind):
            l,r=sp['start'],sp['end']
            assert txt[l:r]==sp['exact'],(i,kind,sp,txt[l:r])
            if r<=start: continue
            if l>=stop: l,r=l+delta,r+delta
            elif l<=start and r>=stop: r+=delta
            elif start<=l and r<=stop and c.count(sp['exact'])==1:
                l=start+c.index(sp['exact']);r=l+len(sp['exact'])
            else:
                raise ValueError(('SPAN COLLISION',i,kind,a,c,sp))
            sp.update(start=l,end=r,exact=new[l:r])
        txt=new
    s[key]=txt
    log.append((i,kind,a,c,n,why))

def read_changes(f):
    d=json.loads((D/f).read_bytes())
    assert d['base_sha256']==BASE
    for n,row in enumerate(d['entries']):
        i,side,a,c,w,*rest=row
        replace(i,side,a,c,rest[0] if rest else 1,w)
    for a,c,role,name,jp,why in d.get('attribution_ranges',[]):
        for n in range(a,c+1):
            s=u[f'appendix-p{n:03d}']
            s['attributions']=[dict(voice=role,name_ja=jp,name_original=name,evidence_ja=why)]
            if role=='author': s['attributions'][0]['contributor_id']='georg-fuchs'

for f in ['li-fuchs-appendix-review.json','li-fuchs-review-main7-9.json']:
    read_changes(f)
# The tentative sources in the shared affixing calls refer to the 1908 Munich institution.
theatre_ids=set()
for s in list(b['segments']):
    i=s['id']; src=s[S] or ''; ja=s[J]
    if s['section_id']!='appendix' and '芸術劇場' in ja:
        assert any(kw.lower() in src.lower() for kw in ('Künstlertheater','Künstler-Theater','M. K. Th.')),(i,src)
        replace(i,'ja','芸術劇場','芸術家劇場',ja.count('芸術劇場'),'原語と文脈が同一のミュンヘン施設を指す。')
        theatre_ids.add(i)
    for oldname,newname,pattern in (
        ('プリンツレゲンテン劇場','摂政宮劇場',r'Prinz\s*-?\s*R?r?egent'),
        ('展覧会公園','博覧会公園',r'Ausstellungspark'),
        ('デヴリーント','デフリーント',r'Devrient'),
        ('バージル','バジル',r'\bBasil\b'),
        ('ルエーデラー','ルーデラー',r'\bRuederer'),
        ('小さな舞踊伝説','踊りの小伝説',r'Tanzlegendchen')):
        count=s[J].count(oldname)
        if count:
            assert re.search(pattern,src,re.I),(i,oldname,src)
            replace(i,'ja',oldname,newname,count,'同一固有名の表記を本書中で統一。')
assert b['metadata']['subtitle_ja']==old['metadata']['subtitle_ja']=='ミュンヘン芸術劇場の成果'
b['metadata']['subtitle_ja']='ミュンヘン芸術家劇場の成果'
assert u['appendix-p057'][J].count('芸術劇場')==1 # Critic's generic French phrase théâtre d’art, not a proper name quoted.
assert 'théâtre d’art' in u['appendix-p057'][S]
for i in ('appendix-p219','appendix-p230'):
    assert set(u[i][S])<=set('* 　')
    u[i]['kind']='separator'
for i in ('appendix-p225','appendix-p236'):
    u[i]['kind']='heading'
# These are deliberate typesetter irregularities, not silent emendations.
retained=json.loads((D/'li-fuchs-review-main7-9.json').read_bytes())['original_retained']
for i,phrase,n in retained: assert u[i][S].count(phrase)==1
assert [u[i]['source_locations'][0].get('pdf_page') for i in ('appendix-p244','appendix-p245')]==[341,342]
assert set(x['id'] for x in b['segments'] if x['translation_status']=='partial')=={'appendix-p109'}
exec(compile((D/'fuchs-other-qa-inc.py').read_bytes(),'fuchs-other-qa-inc.py','exec'))
# Optional reviewed ranges from other primary collaborators, by fixed string and order.
for cfg in sys.argv[1:]:
    if cfg.endswith('.json'): read_changes(cfg)
assert [x['id'] for x in b['references']][:-1]==[x['id'] for x in old['references']]
assert b['references'][-1]['id']=='plate-206-printed-page-link'
for k in ('sections','segments','notes','assets','figures'):
    assert [x['id'] for x in b[k]]==[x['id'] for x in old[k]]
ids=[x['id'] for k in ('sections','segments','notes','references','assets','figures') for x in b[k]]
assert len(ids)==len(set(ids))
errors=h.validate_document(b,h.WORK)
assert not errors,errors
data=yaml.dump(h.quote(b),Dumper=h.Dumper,allow_unicode=True,width=100000,sort_keys=False,line_break='\n').encode('utf-8')
p=D/'fuchs-qa-candidate.yaml'
p.write_bytes(data)
assert h.load_document(p)==b
(D/'fuchs-qa-change-log.json').write_text(json.dumps(dict(base=BASE,sha256=sha(data),changes=log,theatre_ids=sorted(theatre_ids)),ensure_ascii=False,indent=2),encoding='utf8')
print('VALID',sha(data),len(log),len({r[0] for r in log}),len(theatre_ids),len(b['segments']),len(b['notes']),len(b['figures']))
if '--write' in sys.argv:
    assert FILE.read_bytes()==raw
    x=D/'fuchs-qa-write.tmp'
    assert not x.exists()
    x.write_bytes(data)
    os.replace(x,FILE)
    assert FILE.read_bytes()==data

