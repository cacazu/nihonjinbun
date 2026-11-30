from pathlib import Path
p=Path(__file__).with_name('fuchs_append.py')
s=p.read_text(encoding='utf-8')
old="}\nlast,prefix,ids,oldpage,endpage,nextid,description,gap=configs[batch]"
new="""'01q':('chapter-01-wolff-section-caption','01q',['chapter-01-p029','chapter-01-p030'],33,35,'chapter-01-p031',
'略標題紙、標題紙、目次、著者序文（原刊VII〜XII頁）全文、直後の図版の題字、第1章冒頭（原刊1〜35頁途中、舞台の暗示的装置と大オペラの装飾の批判まで）、原注1件とヴォルフ出典の図版の題字を初稿として収録。',
'第1章の原刊35頁途中（Daß die Schaubühne neuer Kultur, wie sie das Künstlertheater …）'),
}
last,prefix,ids,oldpage,endpage,nextid,description,gap=configs[batch]"""
assert s.count(old)==1 and "'01q':" not in s
s=s.replace(old,new)
compile(s,str(p),'exec')
p.write_text(s,encoding='utf-8',newline='\n')

