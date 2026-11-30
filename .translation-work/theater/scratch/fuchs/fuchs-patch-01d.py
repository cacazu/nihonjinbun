from pathlib import Path
p=Path(__file__).with_name('fuchs_append.py')
s=p.read_text(encoding='utf-8')
old="}\nlast,prefix,ids,oldpage,endpage,nextid,description,gap=configs[batch]"
new="""'01d':('chapter-01-p004','01d',['chapter-01-p005','chapter-01-separator-03','chapter-01-p006'],8,11,'chapter-01-p007',
'略標題紙、標題紙、目次、著者序文（原刊VII〜XII頁）全文、直後の図版の題字、第1章冒頭（原刊1〜11頁途中、観客と舞台を分けた従来の理論への批判まで）を初稿として収録。',
'第1章の原刊11頁途中（Uns ist der Orgiasmus, der erhobene Rauschzustand …）'),
}
last,prefix,ids,oldpage,endpage,nextid,description,gap=configs[batch]"""
assert s.count(old)==1 and "'01d':" not in s
s=s.replace(old,new)
compile(s,str(p),'exec')
p.write_text(s,encoding='utf-8',newline='\n')

