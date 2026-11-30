from pathlib import Path
p=Path(__file__).with_name('fuchs_append.py')
s=p.read_text(encoding='utf-8')
old="}\nlast,prefix,ids,oldpage,endpage,nextid,description,gap=configs[batch]"
new="""'01e':('chapter-01-p006','01e',['chapter-01-p007','chapter-01-p008'],11,13,'chapter-01-p009',
'略標題紙、標題紙、目次、著者序文（原刊VII〜XII頁）全文、直後の図版の題字、第1章冒頭（原刊1〜13頁途中、陶酔・演劇の効果と社会文化の関係まで）を初稿として収録。',
'第1章の原刊13頁途中（Wir sind ein aus langer Betäubung erwachendes Geschlecht.）'),
}
last,prefix,ids,oldpage,endpage,nextid,description,gap=configs[batch]"""
assert s.count(old)==1 and "'01e':" not in s
s=s.replace(old,new)
compile(s,str(p),'exec')
p.write_text(s,encoding='utf-8',newline='\n')

