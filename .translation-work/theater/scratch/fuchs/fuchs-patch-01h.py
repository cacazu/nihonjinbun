from pathlib import Path
p=Path(__file__).with_name('fuchs_append.py')
s=p.read_text(encoding='utf-8')
old="}\nlast,prefix,ids,oldpage,endpage,nextid,description,gap=configs[batch]"
new="""'01h':('chapter-01-p012','01h',['chapter-01-p013'],17,20,'chapter-01-p014',
'略標題紙、標題紙、目次、著者序文（原刊VII〜XII頁）全文、直後の図版の題字、第1章冒頭（原刊1〜20頁途中、芸術家劇場と従来の舞台装置の比較まで）を初稿として収録。',
'第1章の原刊20頁途中（Doch eben das Vorhandensein eines anspruchsvolleren … Geschmacksbedarfs …）'),
}
last,prefix,ids,oldpage,endpage,nextid,description,gap=configs[batch]"""
assert s.count(old)==1 and "'01h':" not in s
s=s.replace(old,new)
needle="        'chapter-01-p012':["
insert="""        'chapter-01-p013':[('gegen die Literatur','文学の反対を押し切って'),('technische Präzisionsarbeit','技術上の精密な仕事'),('praktischen Lebensbedürfnisse','生活の実際上の必要'),('künstlerische Präzisionsarbeit','芸術上の精密な仕事'),('seelischen Verlangen','心の求め'),('entsprechend präziser','それに見合って精密な'),('so anspruchsvoll, daß','要求が高くなり'),('jedesmal versagt','毎度うまく働かない'),('im Prinzip falsch','原理からして設計が誤っている')],
"""
assert s.count(needle)==1
s=s.replace(needle,insert+needle)
compile(s,str(p),'exec')
p.write_text(s,encoding='utf-8',newline='\n')

