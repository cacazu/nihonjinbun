from pathlib import Path
p=Path(__file__).with_name('fuchs_append.py')
s=p.read_text(encoding='utf-8')
old="}\nlast,prefix,ids,oldpage,endpage,nextid,description,gap=configs[batch]"
new="""'01l':('chapter-01-p018','01l',['chapter-01-p019','chapter-01-separator-06'],25,26,'chapter-01-p020',
'略標題紙、標題紙、目次、著者序文（原刊VII〜XII頁）全文、直後の図版の題字、第1章冒頭（原刊1〜26頁途中、個々の俳優と上演全体の違いを論じる第六の区切りまで）を初稿として収録。',
'第1章の原刊26頁途中（Es war das Unglück aller „Theaterreformer“ bisher …）'),
}
last,prefix,ids,oldpage,endpage,nextid,description,gap=configs[batch]"""
assert s.count(old)==1 and "'01l':" not in s
s=s.replace(old,new)
compile(s,str(p),'exec')
p.write_text(s,encoding='utf-8',newline='\n')

