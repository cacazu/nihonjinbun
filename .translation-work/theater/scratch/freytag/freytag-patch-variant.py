from pathlib import Path
p=Path(__file__).with_name('freytag_append.py')
s=p.read_text(encoding='utf-8')
needle='    original_sections=previous.index('
patch="""    if id_b=='2-02c':
        call='chapter-02-section-02-p010'
        textid='chapter-02-section-02-variant-text-01'
        noteid='chapter-02-section-02-variant-01'
        s0=positions[call]
        location=[get_loc(104,104)]
        t='初版の原刊104頁は「ist nicht überwindlich」（乗り越えられない）と印刷する。後続の文意と、後版の電子版で照合できる「ist nicht unüberwindlich」（Project Gutenberg 第50616号、同節）に従って訳した。原文欄は初版のまま。'
        segs.insert(1,{'id':textid,'section_id':s0['section_id'],'kind':'note_body','origin':'translator','source_text':None,'source_languages':[],'source_locations':location,'translation_ja':Literal(t),'translation_status':'draft'})
        notes.append({'id':noteid,'origin':'translator','label':'訳注','form':'footnote','source_locations':location,'body':[{'segment_id':textid}]})
        refs.append({'id':'chapter-02-section-02-variant-ref-01','kind':'note','origin':'translator','from':{'segment_id':call,'source_span':make_span(s0['source_text'],'ist nicht überwindlich'),'translation_span':make_span(s0['translation_ja'],'乗り越えられないわけではない')},'to':{'type':'note','id':noteid},'status':'verified'})
"""
assert s.count(needle)==1 and 'chapter-02-section-02-variant-text-01' not in s
s=s.replace(needle,patch+needle)
compile(s,str(p),'exec')
p.write_text(s,encoding='utf-8',newline='\n')

