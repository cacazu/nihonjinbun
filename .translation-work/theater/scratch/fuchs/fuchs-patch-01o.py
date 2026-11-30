from pathlib import Path
p=Path(__file__).with_name('fuchs_append.py')
s=p.read_text(encoding='utf-8')
old="}\nlast,prefix,ids,oldpage,endpage,nextid,description,gap=configs[batch]"
new="""'01o':('chapter-01-p022','01o',['chapter-01-p023','chapter-01-p024','chapter-01-p025','chapter-01-p026','chapter-01-p027','chapter-01-separator-08'],29,31,'chapter-01-p028',
'略標題紙、標題紙、目次、著者序文（原刊VII〜XII頁）全文、直後の図版の題字、第1章冒頭（原刊1〜31頁途中、宗教劇・宮廷劇と既存の劇場の関係を論じる第八の区切りまで）を初稿として収録。',
'第1章の原刊31頁途中（Wir sind ganz genau darüber unterrichtet …）'),
}
last,prefix,ids,oldpage,endpage,nextid,description,gap=configs[batch]"""
assert s.count(old)==1 and "'01o':" not in s
s=s.replace(old,new)
compile(s,str(p),'exec')
p.write_text(s,encoding='utf-8',newline='\n')

