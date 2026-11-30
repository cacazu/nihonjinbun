from pathlib import Path
p=Path(__file__).with_name('fuchs_append.py')
s=p.read_text(encoding='utf-8')
old="}\nlast,prefix,ids,oldpage,endpage,nextid,description,gap=configs[batch]"
new="""'01k':('chapter-01-p017','01k',['chapter-01-p018'],24,25,'chapter-01-p019',
'略標題紙、標題紙、目次、著者序文（原刊VII〜XII頁）全文、直後の図版の題字、第1章冒頭（原刊1〜25頁途中、最初の観劇経験とゲーテの引用まで）を初稿として収録。',
'第1章の原刊25頁途中（Die Geschichte, vornehmlich in der antiken Welt …）'),
}
last,prefix,ids,oldpage,endpage,nextid,description,gap=configs[batch]"""
assert s.count(old)==1 and "'01k':" not in s
s=s.replace(old,new)
needle='    segs.append(sg)'
new2="""    if id=='chapter-01-p018':
        a=de[de.index('„Ein großer dramatischer Dichter'):de.index('“ Daß er unbedingt')+1]
        b=ja[ja.index('「偉大な劇作家は、創作力'):ja.index('。」ゲーテが全面的')+2]
        sg['attributions']=[{'voice':'quoted_person','name_ja':'ヨハン・ヴォルフガング・フォン・ゲーテ','name_original':'Johann Wolfgang von Goethe','source_span':span(de,a),'translation_span':span(ja,b),'evidence_ja':'エッカーマン『ゲーテとの対話』1827年4月1日の所載箇所を照合。フックスの版では一部省略・句読点異同があり、引用はフックスの原刊の範囲・表記のまま。比較先：https://projekt-gutenberg.org/authors/johann-peter-eckermann/books/johann-peter-eckermann-gespraeche-mit-goethe/chapter/265/'}]
"""
assert s.count(needle)==1
s=s.replace(needle,new2+needle)
compile(s,str(p),'exec')
p.write_text(s,encoding='utf-8',newline='\n')

