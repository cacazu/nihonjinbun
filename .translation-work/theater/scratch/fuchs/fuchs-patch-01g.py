from pathlib import Path
p=Path(__file__).with_name('fuchs_append.py')
s=p.read_text(encoding='utf-8')
old="}\nlast,prefix,ids,oldpage,endpage,nextid,description,gap=configs[batch]"
new="""'01g':('chapter-01-separator-04','01g',['chapter-01-p011','chapter-01-p012'],15,17,'chapter-01-p013',
'略標題紙、標題紙、目次、著者序文（原刊VII〜XII頁）全文、直後の図版の題字、第1章冒頭（原刊1〜17頁途中、芸術家劇場と舞台装飾をめぐる論争まで）を初稿として収録。',
'第1章の原刊17頁途中（Der Erfolg des Künstlertheaters ist gegen die Literatur errungen worden …）'),
}
last,prefix,ids,oldpage,endpage,nextid,description,gap=configs[batch]"""
assert s.count(old)==1 and "'01g':" not in s
s=s.replace(old,new)
needle='    segs.append(sg)'
new2="""    emphases={
        'chapter-01-p011':[('Geschmack','趣味'),('Handeln','行動')],
        'chapter-01-p012':[('die ist die beste, von der man am wenigsten spricht','最も話題にのぼらないのが、いちばんよい')],
    }
    if id in emphases:
        sg['annotations']=[{'side':side,'kind':'emphasis','span':span(tx, pair[num])} for pair in emphases[id] for num,(side,tx) in enumerate([('source',de),('translation',ja)])]
"""
assert s.count(needle)==1
s=s.replace(needle,new2+needle)
compile(s,str(p),'exec')
p.write_text(s,encoding='utf-8',newline='\n')

