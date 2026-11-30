import json,re
from pathlib import Path
from urllib.parse import urljoin

TEMP=Path(r'[local-path]')
paths=[
    (TEMP/'dot-theater-de-20261121'/'clark-chapter-05.json',['chapter-05']),
    (TEMP/'dot-theater-de-20261121'/'clark-chapter-06.json',['chapter-06']),
    (TEMP/'clark-vii-viii.json',['chapter-07','chapter-08']),
    (TEMP/'clark-ix-x'/'clark-ch09-ix.json',['chapter-09']),
    (TEMP/'clark-ix-x'/'clark-ch10-x.json',['chapter-10']),
    (TEMP/'theater-clark-appendices-ja.json',['appendices','appendix-01','appendix-02']),
    (TEMP/'theater-clark-index-ja.json',['index']),
]
ROMANS={i+1:n for i,n in enumerate(['I','II','III','IV','V','VI','VII','VIII','IX','X'])}
PENDING_LABELS={}

def fill_diagram_labels(doc,root,sid,segment,rank):
    diagrams_dir=TEMP/'clark-body-diagrams'
    fallback=diagrams_dir/'labels-ja.txt'
    metadata=diagrams_dir/'metadata.json'
    ix_file=TEMP/'clark-ix-x'/'clark-ch09-diagram-labels.json'
    diagrams={}
    if metadata.exists():
        for row in json.loads(metadata.read_text(encoding='utf-8-sig')):
            diagrams[row['filename']]=row
    if fallback.exists():
        for line in fallback.read_text(encoding='utf-8-sig').splitlines():
            if '|' not in line:
                continue
            stem,line=line.split('|',1)
            filename=stem.strip()+'.png'
            if filename not in diagrams:
                continue
            labels=[]
            for part in line.split(';'):
                if '=' not in part:
                    continue
                orig,ja=map(str.strip,part.split('=',1))
                multiplicity=re.search(r'\*(\d+)$',ja)
                if multiplicity:
                    ja=ja[:multiplicity.start()]+'（'+multiplicity[1]+'箇所）'
                if orig.casefold() in ('right door','door r','door right'):
                    ja='舞台右の扉（俳優から見て）'
                if orig.casefold() in ('left door','door l','door left'):
                    ja='舞台左の扉（俳優から見て）'
                labels.append((orig,ja))
            diagrams[filename]['labels']=labels
    if ix_file.exists():
        for row in json.loads(ix_file.read_text(encoding='utf-8-sig')):
            filename=Path(row['asset_source']).name
            ent=diagrams.setdefault(filename,{'sha256':row['sha256'],'xpath':row['xpath'],'print_page':row['page']})
            ent['labels']=[(r['en'],r['ja']) for r in row['labels']]
    for a in doc['assets']:
        fn=Path(a['path']).name
        d=diagrams.get(fn)
        if not d:
            continue
        a['sha256']=d['sha256']
        if 'byte_count' in d:
            a.update(bytes=d['byte_count'],width=d['width_px'],height=d['height_px'])
        if fn in ('p46.png','p49a.png','p87.png'):
            a['rights']['note_ja']={
                'p46.png':'サミュエル・フレンチ社の戯曲『嘘つきたち』特別版から転載された図。独立した利用条件の確定待ち。',
                'p49a.png':'『嘘つきたち』の別掲舞台図。作図者とどの版に由来するかの確定待ち。',
                'p87.png':'出典は原刊の記載によると The Architectural Review。独立した利用条件の確定待ち。',
            }[fn]
        f=next(x for x in doc['figures'] if x['asset_id']==a['id'])
        if f.get('text_segment_ids') or not d.get('labels'):
            continue
        node=root.xpath(d['xpath'])[0]
        pos={'source_id':sid,'precision':'block','printed_page':str(d['print_page']),'xpath':d['xpath'],'asset_id':a['id']}
        anchor=next(s for s in doc['segments'] if s['id']==f['placement']['anchor_id'])
        sec=anchor['section_id']
        ids=[]
        for i,(en,ja) in enumerate(d['labels'],1):
            key=f['id']+f'-label-{i:02}'
            ids.append(key)
            doc['segments'].append(segment(key,sec,'figure_text',en,ja,pos,rank[node]))
        f['text_segment_ids']=ids

def norm(s):
    return re.sub(r'\s+', ' ', s).strip()
def span(s,n):
    i=s.index(n)
    return dict(start=i,end=i+len(n),exact=n)
def lines(n):
    val=[]
    def gather(e):
        if e.text: val.append(e.text)
        for k in e:
            if k.tag=='br':
                val.append('\n')
            elif isinstance(k.tag,str):
                gather(k)
            if k.tail: val.append(k.tail)
    gather(n)
    return '\n'.join(x for x in (norm(t) for t in ''.join(val).split('\n')) if x)
def include(root, doc, sid, url, segment, loc, chapter):
    sections=doc['sections']
    segs=doc['segments']
    src_hash=doc['sources'][0]['sha256']
    doc.setdefault('provenance',{})['source_gutenberg_ebook']='39973'
    doc['provenance']['bibliography_urls']=['https://www.gutenberg.org/ebooks/39973','https://ci.nii.ac.jp/ncid/BA29352524']
    doc['sources'].extend([
        {'id':'clark-1921-scan','role':'comparison','title':'How to Produce Amateur Plays: A Practical Manual','languages':['en'],'url':'https://archive.org/details/howtoproduceamat0000barr','edition':'Little, Brown, and Company、1921年刷（著作権表示1917年）。','work_rights':{'status':'public_domain','jurisdiction':'JP, US','note_ja':'クラーク著の原著本文に限る。図版の利用条件は別途。'},'transcription_rights':{'status':'unknown'},'description_ja':'電子版と写真・索引の異同を確認した先行刷。1923年刷の紙面の代用としない。'},
        {'id':'sudermann-frank-1909','role':'comparison','title':'Roses: Four One-Act Plays','languages':['en'],'url':'https://archive.org/details/cu31924026265219','edition':'Charles Scribner’s Sons（ニューヨーク）、1909年。Grace Frank英訳。','work_rights':{'status':'public_domain','jurisdiction':'JP, US','evidence_url':'https://laws.e-gov.go.jp/law/345AC0000000048','note_ja':'第IX章引用に対応する1909年の米国刊（米著作権局D16965、初出年月確認。英国で確認できた版は1912年）。米国の刊行後95年と日本著作権法58条の短期保護、米国分の戦時加算を適用する場合でも2018年の延長前までに満了と判断。米国・日本以外および図版は未判定。'},'transcription_rights':{'status':'unknown'},'description_ja':'クラークが第IX章に引用した『遠くの姫君』のト書きを原刊140頁と照合。原著はヘルマン・ズーダーマンの Die ferne Prinzessin（Rosen、1907年所収）。'},
    ])
    source_root=root.getroottree()
    base=url.rsplit('/',1)[0]+'/'
    rank={node:i for i,node in enumerate(root.iter()) if isinstance(node.tag,str)}
    bykey={s['id']:s for s in segs}
    used=set(bykey)
    already={s['id'] for s in sections}
    seen_files=[]
    records=[]
    for path, authorities in paths:
        if path.exists():
            rows=json.loads(path.read_text(encoding='utf-8-sig'))
            assert isinstance(rows,list),(path,type(rows))
            records.extend((r,authorities) for r in rows)
            seen_files.append(path.name)
    body=root.xpath('/html/body')[0]
    boundary={}
    section=None
    subheading=None
    for top in body:
        if top.tag=='h2':
            t=norm(top.text_content())
            if t.startswith('CHAPTER '):
                roman=t.split()[-1]
                section='chapter-'+f'{next(k for k,n in ROMANS.items() if n==roman):02}'
            elif t=='APPENDICES':
                section='appendices'
            elif t=='APPENDIX I':
                section='appendix-01'
            elif t=='APPENDIX II':
                section='appendix-02'
            elif t=='INDEX':
                section='index'
            else:
                section=None
            if section:
                boundary[section]=top
    begins=sorted((rank[n],sec) for sec,n in boundary.items())
    def section_of(n):
        return next((sec for i,sec in reversed(begins) if i<=rank[n]),None)
    def bound(x):
        path=x['xpath']
        matches=root.xpath(path)
        assert len(matches)==1,(path,len(matches))
        return matches[0]
    cells={}
    rows=[]
    for row, authorities in records:
        if row.get('table'):
            cell=(row['table'],row['table_row'], row['table_col'])
            cells.setdefault(cell,[]).append((row,authorities))
        else:
            rows.append((row,authorities))
    for (table,y,x), unit_rows in cells.items():
        unit_rows.sort(key=lambda p:rank[bound(p[0])])
        first, authorities=unit_rows[0]
        latest,_=unit_rows[-1]
        paths_in_cell=[r['xpath'] for r,_ in unit_rows]
        cell_loc=source_root.getpath(bound(first).getparent())
        cell_ja='\n'.join(r['ja'] for r,_ in unit_rows)
        rows.append(({**first,'xpath':cell_loc,'page_end':latest.get('page_end'),'kind':'table_cell','ja':cell_ja,'aligned':paths_in_cell},authorities))
    supplied=sorted(((bound(row),row,authorities) for row,authorities in rows),key=lambda e:rank[e[0]])
    seen_locations=set()
    by_sec={}
    groups={}
    tables={}
    named_figs={}
    captions={}
    fig_pending=[]
    real_notes={}
    calls=[]
    extra_gaps=[]
    prev_by_ch={}
    names=[]
    idx={}
    for n,row,authorities in supplied:
        path=row['xpath']
        kind=row['kind']
        assert path not in seen_locations,path
        seen_locations.add(path)
        sec=section_of(n)
        assert sec in authorities, (sec,authorities,path)
        section_array=by_sec.setdefault(sec,[])
        page=str(row.get('page') or 'unknown')
        pend=str(row.get('page_end') or page)
        if page=='unknown':
            location={'source_id':sid,'precision':'block','xpath':path}
        else:
            location=loc(sid,page,path,pend,anchor=row.get('anchor') or row.get('note_anchor') or row.get('figure_anchor') or 'page'+page)
        if kind in ('figure','figure_asset','image'):
            image=row.get('image') or row.get('asset_source') or n.get('src') or n.xpath('.//img/@src')[0]
            local=Path(image).name
            donor=row.get('figure_group') or row.get('caption_for') or row.get('figure_anchor') or row.get('id') or 'figure-'+local
            original=local
            fix={'ill10.png':'ill09.png','ill10a.png':'ill09a.png','ill09.png':'ill10.png','ill09a.png':'ill10a.png'}
            corr=fix.get(original)
            pin_url=row.get('asset_url') or urljoin(base,image)
            credit='図版の権利と配布用画像の検証は未了。'
            description=row.get('label_issue')
            if corr:
                evidence=('https://archive.org/download/howtoproduceamat0000barr/page/n138.jpg' if original.startswith('ill10') else 'https://archive.org/download/howtoproduceamat0000barr/page/n120.jpg')
                pin_url=urljoin(base,'images/'+corr)
                description='1923年電子版では写真が説明と一致しない。1921年刷の写真と説明、および屋内・屋外の内容に照らして対応する画像を選んだ。1923年原本は未確認。比較資料：'+evidence+'。'
            aid='import-image-'+Path(original).stem
            fid='import-figure-'+Path(original).stem
            previous=prev_by_ch.get(sec)
            if not previous and segs:
                previous=segs[-1]['id']
            assets=doc['assets']
            figures=doc['figures']
            assets.append({'id':aid,'status':'planned','path':'assets/'+doc['work_id']+'/'+original,'media_type':'image/png','rights':{'status':'unknown','note_ja':credit},'source_locations':[{**location,'url':pin_url}]})
            f={'id':fid,'asset_id':aid,'caption_ja':None,'alt_ja':row.get('alt_ja'),'placement':{'anchor_type':'segment','anchor_id':previous,'position':'after'},'required':True}
            if description:
                f['description_ja']=description
            figures.append(f)
            named_figs.setdefault(donor,[]).append(f)
            if row.get('figure_labels'):
                labels=[]
                for ind,ll in enumerate(row['figure_labels'],1):
                    ln_id=fid+f'-text-{ind:02}'
                    segs.append(segment(ln_id,sec,'figure_text',ll.get('source_text') or ll['original'],ll.get('translation_ja') or ll['ja'],{**location,'asset_id':aid},rank[n]))
                    labels.append(ln_id)
                f['text_segment_ids']=labels
            if row.get('label_issue'):
                extra_gaps.append({'source_id':sid,'figure_ids':[fid],'description_ja':row['label_issue']})
            if row.get('label_evidence'):
                f['description_ja']=row['label_evidence'].replace('1917年初版原刊','1921年刷原刊')+' '+row.get('label_evidence_url','')
            continue
        if kind=='caption':
            kind='figure_text'
        if kind=='heading':
            if n.tag=='h2':
                key=sec+'-heading'
            elif n.tag=='h3' and sec+'-subheading' not in used:
                key=sec+'-subheading'
            else:
                key=row.get('id') or f'{sec}-heading-{rank[n]:04}'
        else:
            key=row.get('id')
        if not key:
            p_count=idx.get(sec,0)+1
            key=f'{sec}-s{p_count:03}'
            idx[sec]=p_count
        assert key not in used,key
        used.add(key)
        if key.endswith(('-heading','-subheading')) and kind=='heading':
            section_array.append(key)
        if kind=='table_cell':
            src='\n'.join(norm(bound({'xpath':p}).text_content()) for p in row['aligned'])
            tables.setdefault((sec,row['table']),[]).append({'segment_id':key,'row':int(row['table_row']),'column':int(row['table_col'])})
        elif kind in ('heading','verse') and ('\n' in (row.get('ja') or '') or kind=='verse'):
            if row.get('verse_child_xpath'):
                src='\n'.join(norm(bound({'xpath':i}).text_content()) for i in row['verse_child_xpath'])
            else:
                src=lines(n)
        else:
            src=norm(n.text_content())
        ja=row.get('ja') or row.get('translation_ja')
        if ja:
            ja=ja.replace('衣装','衣裳')
        if kind=='note_body':
            label=str(row.get('note_label') or row.get('note_id') or n.xpath('.//span[@class="label"]')[0].text_content().strip('[]'))
            label=re.search(r'\d+',label).group()
            marker='［'+label+'］'
            if not ja.startswith((marker,'['+label+']')):
                ja=marker+ja
            note_id='clark-note-'+label
            real_notes[label]=note_id
            doc['notes'].append({'id':note_id,'origin':row.get('note_origin','author'),'label':'['+label+']','form':'footnote','body':[{'segment_id':key}],'source_locations':[location]})
        structural=kind in ('heading','paragraph','verse','list_item','table_cell','index_entry','note_body','figure_text','separator','unclassified')
        assert structural,(kind,key)
        role=row.get('voice')
        quote=row.get('quoted_person') or row.get('name_original')
        if (row.get('quotation') or quote) and not role:
            role='quoted_person'
        seg=segment(key,sec,kind,src,ja or '',location,rank[n],role=role)
        if row.get('aligned'):
            seg['source_alignment']=[{'source_id':sid,'original_unit_id':'html-node-'+str(rank[bound({'xpath':p})]),'description_ja':p} for p in row['aligned']]
        if role and (quote or row.get('quotation')):
            seg['attributions'][0]['name_original']=quote or row['quotation']
        if row.get('omit_source') or row.get('status')=='pending':
            msg=row.get('blocked_reason',row.get('quotation','出典の権利未確認。'))+' '+row.get('quotation_evidence_url','')
            if row.get('omit_source') and 'attributions' in seg:
                seg['attributions']=[{'voice':'quoted_person','name_original':'Hermann Sudermann / Grace Frank'}]
            seg['source_text']=None
            seg['translation_ja']=None
            seg['translation_status']='pending'
            seg['issues']=[{'kind':'source_untranscribed','status':'open','message_ja':msg.strip()}]
            extra_gaps.append({'source_id':sid,'segment_ids':[key],'description_ja':msg.strip()})
        elif row.get('translation_status')=='partial':
            msg=row.get('issue_ja','原文の一部は安全上の理由で未収録。')
            seg['source_text']=None
            seg['translation_status']='partial'
            seg['issues']=[{'kind':'source_untranscribed','status':'open','message_ja':msg}]
            extra_gaps.append({'source_id':sid,'segment_ids':[key],'description_ja':msg})
        elif not ja and kind!='separator':
            raise ValueError((path,kind,key,'missing translation'))
        group=row.get('quote_group') or row.get('group')
        for marker in re.findall(r'\[(\d+)\]',str(seg['source_text'] or '')) if kind!='note_body' else []:
            if re.search(r'['+re.escape('［[')+']'+marker+r'['+re.escape('］]')+']',str(seg['translation_ja'] or '')):
                calls.append((key,marker))
        if group and isinstance(group,str) and not(row.get('omit_source') or row.get('status')=='pending') and kind in ('paragraph','verse'):
            group_key=group if re.match(r'^[\w.:-]+$',group) else f'{sec}-quote-dom-{rank[bound({"xpath":group})]:04}'
            groups.setdefault(group_key,[]).append(key)
        if kind=='figure_text':
            target=row.get('figure_group') or row.get('figure_anchor') or row.get('caption_for')
            if target:
                captions.setdefault(target,[]).append(key)
        bykey[key]=seg
        segs.append(seg)
        if row.get('issue_ja') and seg['translation_status']=='draft':
            seg['issues']=[{'kind':'unresolved_reference','status':'open','message_ja':row['issue_ja']}]
            extra_gaps.append({'source_id':sid,'segment_ids':[key],'description_ja':row['issue_ja']})
        if row.get('reader_note_ja'):
            doc['metadata'].setdefault('reader_notes_ja',[]).append(row['reader_note_ja'])
            doc['provenance'].setdefault('reader_note_sources',[]).append({'segment_id':key,'url':row.get('reader_note_source')})
        if kind not in ('note_body','figure_text'):
            prev_by_ch[sec]=key
    for target,keys in captions.items():
        fs=named_figs.get(target)
        if not fs:
            continue
        latest=fs[-1]
        latest['caption_segment_ids']=keys
        for f in fs:
            f['placement']={'anchor_type':'segment','anchor_id':keys[0],'position':'before'}
    for key,marker in calls:
        nt=real_notes.get(marker)
        if not nt:
            continue
        row=bykey[key]
        src='['+marker+']'
        translated='［'+marker+'］'
        if translated not in row['translation_ja']:
            translated=src
        doc['references'].append({'id':'note-ref-'+key+'-'+marker,'kind':'note','origin':'source','from':{'segment_id':key,'source_span':span(row['source_text'],src),'translation_span':span(row['translation_ja'],translated)},'to':{'type':'note','id':nt},'status':'verified'})
    for group, ids in groups.items():
        doc['groups'].append({'id':'import-'+group,'kind':'poem' if all(bykey[k]['kind']=='verse' for k in ids) else 'quotation','members':[{'segment_id':k} for k in ids],'separator':'\n'})
    for (sec,path),members in tables.items():
        doc['groups'].append({'id':f'{sec}-table-'+str(rank[bound({'xpath':path})]),'kind':'table','members':members,'separator':'\n'})
    for sec, heads in by_sec.items():
        sections.append(chapter(sec,heads))
    if not supplied:
        return
    unique_gaps={}
    for gap in extra_gaps:
        key=(gap['source_id'],gap['description_ja'],tuple(gap.get('figure_ids',[])))
        if key not in unique_gaps:
            unique_gaps[key]=gap
        else:
            unique_gaps[key].setdefault('segment_ids',[]).extend(gap.get('segment_ids',[]))
    doc['scope']['known_gaps']+=list(unique_gaps.values())
    fill_diagram_labels(doc,root,sid,segment,rank)
    segs.sort(key=lambda s: (rank[bound(s['source_locations'][0])],s['id']) if s['source_locations'] and 'xpath' in s['source_locations'][0] else (10**8,s['id']))
    for seg in segs:
        for location in seg['source_locations']:
            if 'xpath' in location:
                location['source_sequence']=rank[bound(location)]
    counted='、'.join({'appendices':'付録扉','appendix-01':'付録I','appendix-02':'付録II','index':'索引'}.get(sec,'第'+str(int(sec.rsplit('-',1)[1]))+'章' if sec.startswith('chapter-') else sec) for sec in by_sec)
    doc['scope']['included'].append({'source_id':sid,'description_ja':'追加保存済み：'+counted+'。収録は段落・原注・図版対応の判定済み部分。','section_ids':list(by_sec)})
    remain=[f'第{k}章' for k in range(5,11) if f'chapter-{k:02}' not in by_sec]
    if 'index' not in by_sec:
        remain.append('索引')
    if 'appendix-01' not in by_sec or 'appendix-02' not in by_sec:
        remain.append('付録')
    doc['scope']['known_gaps'][0]['description_ja']='第三者訳に由来する一部引用、図版画像・一部図中文字、参照確定と全文対照は未了。'+('未収録のまとまり：'+'、'.join(remain)+'。' if remain else '')
    print('Imported fragments:',', '.join(seen_files),'(',len(supplied),'records )')

