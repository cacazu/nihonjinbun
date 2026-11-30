from pathlib import Path
p=Path(__file__).with_name('fuchs_append.py')
s=p.read_text(encoding='utf-8')
old="}\nlast,prefix,ids,oldpage,endpage,nextid,description,gap=configs[batch]"
new="""'01i':('chapter-01-p013','01i',['chapter-01-p014','chapter-01-p015'],20,22,'chapter-01-p016',
'略標題紙、標題紙、目次、著者序文（原刊VII〜XII頁）全文、直後の図版の題字、第1章冒頭（原刊1〜22頁途中、芸術家劇場の新しい観客層まで）を初稿として収録。',
'第1章の原刊22頁途中（Nicht weil die konventionellen Theater den Anforderungen …）'),
}
last,prefix,ids,oldpage,endpage,nextid,description,gap=configs[batch]"""
assert s.count(old)==1 and "'01i':" not in s
s=s.replace(old,new)
needle="        'chapter-01-p012':["
insert="""        'chapter-01-p014':[('aller Gesellschaftskreise','あらゆる社会集団'),('aller Berufe','あらゆる職業'),('aller Kategorien','どの分野でも')],
        'chapter-01-p015':[('jeden Standes','どの身分にも'),('jeder Berufsart','どの職種にも'),('endlich „unser“ Theater','ようやく「私たちの」劇場')],
"""
s=s.replace(needle,insert+needle)
needle='    segs.append(sg)'
new2="""    if id=='chapter-01-p015':
        remarks=[
            ('nun haben wir endlich „unser“ Theater!','ようやく「私たちの」劇場ができた！','著者が芸術家劇場で会った観客たちの言葉として引く。'),
            ('„Wenn man im Künstlertheater war, kann man solche Dekorationen überhaupt nicht mehr sehen.“','「芸術家劇場へ行ったことがあると、あんな舞台装飾にはもうまったく堪えられない」','ホテル支配人が宿泊客の言葉として著者に伝えたもの。'),
            ('„Sie soll der Teufel holen! Sie haben uns bloß das Publikum verwöhnt!“','「ちくしょう！　あなたはうちの観客をぜいたくにしただけじゃないか！」','同席したドイツの大劇場の責任者の言葉。底本に名前はない。'),
        ]
        sg['attributions']=[{'voice':'quoted_person','source_span':span(de,left),'translation_span':span(ja,right),'evidence_ja':ev} for left,right,ev in remarks]
"""
assert s.count(needle)==1
s=s.replace(needle,new2+needle)
compile(s,str(p),'exec')
p.write_text(s,encoding='utf-8',newline='\n')

