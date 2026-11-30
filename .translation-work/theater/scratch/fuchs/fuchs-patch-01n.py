from pathlib import Path
p=Path(__file__).with_name('fuchs_append.py')
s=p.read_text(encoding='utf-8')
old="}\nlast,prefix,ids,oldpage,endpage,nextid,description,gap=configs[batch]"
new="""'01n':('chapter-01-separator-07','01n',['chapter-01-p022'],28,29,'chapter-01-p023',
'略標題紙、標題紙、目次、著者序文（原刊VII〜XII頁）全文、直後の図版の題字、第1章冒頭（原刊1〜29頁途中、演劇と季節ごとの祭儀の由来まで）を初稿として収録。',
'第1章の原刊29頁途中（Die christliche Kirche drängte diese Lustbarkeiten …）'),
}
last,prefix,ids,oldpage,endpage,nextid,description,gap=configs[batch]"""
assert s.count(old)==1 and "'01n':" not in s
s=s.replace(old,new)
needle='    segs.append(sg)'
new2="""    if id=='chapter-01-p022':
        a=de[de.index('„Da ist Poesie'):de.index('“ In der Tat')+1]
        b=ja[ja.index('「そこには詩があり'):ja.index('。」実際、舞台')+2]
        sg['attributions']=[{'voice':'quoted_person','name_ja':'ヨハン・ヴォルフガング・フォン・ゲーテ','name_original':'Johann Wolfgang von Goethe','source_span':span(de,a),'translation_span':span(ja,b),'evidence_ja':'エッカーマン『ゲーテとの対話』1825年3月22日の所載箇所を照合。全体を引かず留めた原刊フックスの範囲・語形（anderen など）のまま。比較先：https://projekt-gutenberg.org/authors/johann-peter-eckermann/books/johann-peter-eckermann-gespraeche-mit-goethe/chapter/249/'}]
"""
assert s.count(needle)==1
s=s.replace(needle,new2+needle)
compile(s,str(p),'exec')
p.write_text(s,encoding='utf-8',newline='\n')

