from pathlib import Path
p=Path(__file__).with_name('fuchs_append.py')
s=p.read_text(encoding='utf-8')
old="}\nlast,prefix,ids,oldpage,endpage,nextid,description,gap=configs[batch]"
new="""'01m':('chapter-01-separator-06','01m',['chapter-01-p020','chapter-01-p021','chapter-01-separator-07'],26,28,'chapter-01-p022',
'略標題紙、標題紙、目次、著者序文（原刊VII〜XII頁）全文、直後の図版の題字、第1章冒頭（原刊1〜28頁末、従来の劇場改革と文化施設としての限界を論じる第七の区切りまで）を初稿として収録。',
'第1章の原刊29頁冒頭（Noch einmal: Was wollen wir, wenn wir ins Theater gehen?）'),
}
last,prefix,ids,oldpage,endpage,nextid,description,gap=configs[batch]"""
assert s.count(old)==1 and "'01m':" not in s
s=s.replace(old,new)
compile(s,str(p),'exec')
p.write_text(s,encoding='utf-8',newline='\n')

