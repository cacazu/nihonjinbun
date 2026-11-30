from pathlib import Path
import copy, hashlib, importlib.util, json, os, re, sys, xml.etree.ElementTree as ET
import yaml

D = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('fuchs1910', D/'continue-1909.py')
h = importlib.util.module_from_spec(spec)
spec.loader.exec_module(h)
sha = lambda b: hashlib.sha256(b).hexdigest()
MAP_SHA = '1affbe88421ef3eca692cb19e3609a492590e3a8b1aa718b28386dc663a89729'
PLATE_SHA = '367f218c3a067733eccac646d146bc44b7ce05b8b4f75dbb5ff231b423a0b0f0'
BOOK_SHA = 'ec42ac163c16f250a4a704cfc5c960638f72c4575d60f7319b257e2a528d3846'
assert sha(h.MAN.read_bytes()) == MAP_SHA
leaf_by_page = {int(t.findtext('pageNumber')):int(t.attrib['leafNum']) for t in ET.parse(h.MAN).findall('.//page') if (t.findtext('pageNumber') or '').isdigit()}
assert [leaf_by_page[i] for i in (228,232,233,290)] == [276,280,283,340]
def locs(p, q):
    assert 228 <= p <= q <= 292
    a = []
    if p <= 290:
        n = min(q,290)
        x = dict(source_id=h.SOURCE, precision='page', printed_page=str(p), pdf_page=leaf_by_page[p], url=f'{h.URL}/page/n{leaf_by_page[p]}/mode/1up')
        if p<n:
            x.update(printed_page_end=str(n),pdf_page_end=leaf_by_page[n])
        a.append(x)
    for n in range(max(291,p),q+1):
        leaf={291:341,292:342}[n]
        a.append(dict(source_id=h.SOURCE, precision='page', pdf_page=leaf, url=f'{h.URL}/page/n{leaf}/mode/1up'))
    return a

def pos(i):
    if i=='appendix-heading': return 0
    if m:=re.fullmatch(r'appendix-p(\d{3,4})',i): return int(m[1])
    if i in ('colophon','colophon-p001','appendix-colophon','printer-colophon'): return 10000
    raise ValueError(f'unknown appendix identifier {i}')

def source_idset(b):
    ids = [x['id'] for group in ('sections','segments','notes','references','assets','figures') for x in b[group]]
    assert len(ids) == len(set(ids))
    return set(ids)

def get_rows(conf=None):
    if conf is None:
        files=sorted(D.glob('fuchs-batch-appendix-*.json'))
    else:
        files=[D/p for p in conf['files']]
        assert len(files)==len(set(files)) and all(p.is_relative_to(D) for p in files)
        assert all(sha(p.read_bytes())==conf['files'][p.name] for p in files)
    batches=sorted([(p,json.loads(p.read_bytes())) for p in files],key=lambda t:pos(t[1][0][0]))
    rows=[r for _, b in batches for r in b]
    ns=[pos(r[0]) for r in rows]
    assert ns[:1]==[0] and ns==sorted(set(ns)), ns
    assert [n for n in ns if n<10000]==list(range(len(ns)-(10000 in ns)))
    covered={i for _,_,p,q,*_ in rows for i in range(p,q+1)}
    assert set(range(228,max(covered)+1)) == covered
    footer=rows[-1] if rows[-1][2] == 292 else None
    assert all(len(r)==6 and r[4].strip() and r[5].strip() for r in rows)
    return batches,rows,covered,footer

def compose(conf,write):
    raw=h.FILE.read_bytes()
    assert sha(raw)==BOOK_SHA==conf['base_sha256']
    _,rows,covered,footer=get_rows(conf)
    assert footer and all(292 not in range(r[2],r[3]+1) for r in rows[:-1])
    assert rows[0][1]=='heading' and rows[0][2:4]==[228,228]
    assert rows[-2][3]==291
    assert 'Müller' in footer[4] and 'München' in footer[4]
    b=h.load_document(h.FILE)
    assert b['segments'][-1]['id']=='chapter-09-end-rule' and len(b['figures'])==16
    old=copy.deepcopy(b)
    byid={x['id']:x for x in b['segments']}
    b['sections'] += [
      dict(id='appendix', parent_id=None, kind='part', origin='source', heading_segment_ids=['appendix-heading'], source_locations=locs(228,291)),
      dict(id='colophon-section', parent_id=None, kind='folio', origin='source', label_ja='奥付', heading_segment_ids=[], source_locations=locs(292,292))]
    b['scope']['included'][0]['section_ids'] += ['appendix','colophon-section']
    lang=conf.get('language_overrides',{})
    attrib=conf.get('attributions',{})
    flags={x['id']:x for x in conf.get('gaps',[])}
    append_set={r[0] for r in rows}
    assert all(s in append_set for m in (lang,attrib,flags) for s in m)
    for i,k,p,q,s,t in rows:
        section='colophon-section' if p==292 else 'appendix'
        if i=='appendix-p244': k='separator'
        x=dict(id=i, section_id=section, kind=k, origin='source', source_text=s, source_languages=lang.get(i,['de']),
               source_locations=locs(p,q), translation_ja=t, translation_status='partial' if i in flags else 'draft')
        if i in flags:
            x['issues']=[dict(kind='source_untranscribed',status='open',message_ja=flags[i]['description_ja'])]
        safe_attributions=[]
        for a in attrib.get(i,[]):
            item=copy.deepcopy(a)
            for span_key,text in (('source_span',s),('translation_span',t)):
                if span_key in item and isinstance(item[span_key],str):
                    item[span_key]=h.span(text,item[span_key])
            safe_attributions.append(item)
        if safe_attributions: x['attributions']=safe_attributions
        byid[i]=x
        b['segments'].append(x)
    for i,text in conf.get('emphasis',[]):
        x=byid[i]
        x.setdefault('annotations',[]).append(dict(side='source',kind='emphasis',span=h.span(x['source_text'],text)))
    for i,text,mark,source_title in conf.get('translator_notes',[]):
        x=byid[i]
        note_id=i+'-translator-note'
        note_body=note_id+'-body'
        note_source=locs(*source_title) if isinstance(source_title,list) else x['source_locations']
        t=dict(id=note_body,section_id='appendix',kind='note_body',origin='translator',
               source_text=None,source_languages=[],source_locations=note_source,translation_ja=text,translation_status='draft')
        b['segments'].insert(b['segments'].index(x)+1,t)
        b['notes'].append(dict(id=note_id,origin='translator',label=mark,form='footnote',source_locations=note_source,body=[dict(segment_id=note_body)]))
        if mark not in x['translation_ja']:
            x['translation_ja'] += mark
        h.addref(b,note_id+'-link','note',x,None,mark,note_id,'note','translator')
    for entry in conf.get('comparison_sources',[]): b['sources'].append(entry)
    for i,label,source_i,url in conf.get('external_refs',[]):
        target=dict(source_id=source_i,precision='page',url=url)
        reference=dict(id=i+'-ext-link',kind='cross_reference',origin='translator',status='verified',to=dict(type='source_location',location=target))
        reference['from']=dict(segment_id=i,translation_span=h.span(next(k['translation_ja'] for k in b['segments'] if k['id']==i),label))
        b['references'].append(reference)
    plates_path=next(D.glob('parent-plates-*.json'))
    assert sha(plates_path.read_bytes())==PLATE_SHA
    plate=next(x for x in json.loads(plates_path.read_bytes()) if x['leaf']==281)
    im=copy.deepcopy(plate['asset'])
    payload=(h.WORK/im['path']).resolve()
    assert payload.is_relative_to(h.WORK) and payload.stat().st_size==im['bytes']
    assert sha(payload.read_bytes())==im['sha256']
    idat=conf.get('plate_after','appendix-p005')
    at=b['segments'].index(byid[idat])+1
    c=copy.deepcopy(plate['caption_segment'])
    c['section_id']='appendix'
    assert c['source_locations'][0]['pdf_page']==281
    x=dict(id='plate-281-editorial',section_id='appendix',kind='paragraph',origin='translator',
           source_text=None,source_languages=[],source_locations=c['source_locations'],
           translation_ja='〔図版注〕'+plate['editorial_note_ja'],translation_status='draft')
    b['segments'][at:at]=[c,x]
    b['figures'].append(copy.deepcopy(plate['figure']))
    b['assets'].append(im)
    for n, dst in enumerate(['preface']+[f'chapter-{i:02}' for i in range(1,10)]+['appendix'], 1):
        i=f'contents-entry-{n:02}'
        x=byid[i]
        st=x['source_text'].rsplit(' ',1)[0]
        jt=x['translation_ja'].rsplit('　',1)[0]
        target=next(z for z in b['sections'] if z['id']==dst)['heading_segment_ids'][0]
        h.addref(b,i+'-link','cross_reference',x,st,jt,target,'segment','source')
    b['scope']['included'][0]['description_ja']=conf['scope_ja']
    b['scope']['known_gaps']=[dict(source_id=h.SOURCE,description_ja=q['description_ja'],segment_ids=[i]) for i,q in flags.items()]
    if 'en' not in b['sources'][0]['languages']: b['sources'][0]['languages'].append('en')
    if 'source_work_note_ja' in conf:
        b['sources'][0]['work_rights']['note_ja']=conf['source_work_note_ja']
    if 'source_transcription_note_ja' in conf:
        b['sources'][0]['transcription_rights']['note_ja']=conf['source_transcription_note_ja']
    orig_ids=source_idset(old)
    ids=source_idset(b)
    assert orig_ids.issubset(ids)
    assert [q for q in b['segments'] if q['id'] in orig_ids]==old['segments']
    assert b['figures'][:-1]==old['figures'] and b['sections'][:-2]==old['sections']
    assert len(b['figures'])==17 and len(b['assets'])==17
    out=yaml.dump(h.quote(b),Dumper=h.Dumper,allow_unicode=True,width=100000,sort_keys=False,line_break='\n').encode('utf8')
    cand=D/'fuchs-all-appendix-candidate.yaml'
    cand.write_bytes(out)
    assert h.load_document(cand)==b
    errors=h.validate_document(b,h.WORK)
    assert not errors, errors
    print('VALID',sha(out),len(b['segments']),len(b['notes']),len(b['figures']),len(ids),b['segments'][-1]['id'])
    if write:
        assert h.FILE.read_bytes()==raw
        tmp=D/'fuchs-all-appendix-write.tmp'
        assert not tmp.exists()
        tmp.write_bytes(out)
        os.replace(tmp,h.FILE)
        assert h.FILE.read_bytes()==out

if __name__=='__main__':
    if sys.argv[1:] == ['--inspect']:
        batches,rows,covered,footer=get_rows()
        for p,rs in batches:
            print(p.name,sha(p.read_bytes()),len(rs),rs[0][0],rs[-1][0])
        print('STRUCTURE ONLY',len(rows),min(covered),max(covered),'colophon:',bool(footer))
    else:
        assert len(sys.argv)>=2 and sys.argv[1].endswith('.json')
        compose(json.loads((D/sys.argv[1]).read_bytes()),'--write' in sys.argv[2:])

