from pathlib import Path
p=Path(__file__).with_name('fuchs_append.py')
s=p.read_text(encoding='utf-8')
old="}\nlast,prefix,ids,oldpage,endpage,nextid,description,gap=configs[batch]"
new="""'01j':('chapter-01-p015','01j',['chapter-01-p016','chapter-01-separator-05','chapter-01-p017'],22,24,'chapter-01-p018',
'略標題紙、標題紙、目次、著者序文（原刊VII〜XII頁）全文、直後の図版の題字、第1章冒頭（原刊1〜24頁途中、近代の思想家・造形作家が従来の劇場を避けた理由まで）を初稿として収録。',
'第1章の原刊24頁途中（Das Bewußtsein dieses Kontrastes beherrschte …）'),
}
last,prefix,ids,oldpage,endpage,nextid,description,gap=configs[batch]"""
assert s.count(old)==1 and "'01j':" not in s
s=s.replace(old,new)
compile(s,str(p),'exec')
p.write_text(s,encoding='utf-8',newline='\n')

