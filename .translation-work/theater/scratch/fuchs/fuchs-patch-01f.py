from pathlib import Path
p=Path(__file__).with_name('fuchs_append.py')
s=p.read_text(encoding='utf-8')
old="}\nlast,prefix,ids,oldpage,endpage,nextid,description,gap=configs[batch]"
new="""'01f':('chapter-01-p008','01f',['chapter-01-p009','chapter-01-p010','chapter-01-separator-04'],13,15,'chapter-01-p011',
'略標題紙、標題紙、目次、著者序文（原刊VII〜XII頁）全文、直後の図版の題字、第1章冒頭（原刊1〜15頁途中、新しい社会と未来の劇場の構想を論じる第四の区切りまで）を初稿として収録。',
'第1章の原刊15頁途中（Die bisher vorwiegend literarische „Geistes-Kultur“ Deutschlands …）'),
}
last,prefix,ids,oldpage,endpage,nextid,description,gap=configs[batch]"""
assert s.count(old)==1 and "'01f':" not in s
s=s.replace(old,new)
compile(s,str(p),'exec')
p.write_text(s,encoding='utf-8',newline='\n')

