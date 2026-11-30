from pathlib import Path
p=Path(__file__).with_name('freytag_append.py')
s=p.read_text(encoding='utf-8')
o="    for call,textid,label,ja_label in notes_for:\n        pseg=positions[call]\n        nseg=positions[textid]\n"
n="""    for note_spec in notes_for:
        call,textid,label,ja_label,*occurrence=note_spec
        pseg=positions[call]
        nseg=positions[textid]
        def occurrence_span(value, token):
            matches=[m.start() for m in re.finditer(re.escape(token), value)]
            index=occurrence[0] if occurrence else 0
            hit=matches[index]
            return {'start':hit,'end':hit+len(token),'exact':token}
"""
assert s.count(o)==1
s=s.replace(o,n)
q="'source_span':make_span(pseg['source_text'],label),'translation_span':make_span(pseg['translation_ja'],ja_label)"
assert s.count(q)==1
s=s.replace(q,"'source_span':occurrence_span(pseg['source_text'],label),'translation_span':occurrence_span(pseg['translation_ja'],ja_label)")
compile(s,str(p),'exec')
p.write_text(s,encoding='utf-8',newline='\n')

