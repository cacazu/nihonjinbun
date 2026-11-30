from pathlib import Path
p=Path(__file__).with_name('fuchs_append.py'); s=p.read_text(encoding='utf-8')
before="a,b,c,e=(s.index('\\n'+w+':\\n') for w in ('scope','sections','segments','assets'))"
after="a,b,c,asset_start=(s.index('\\n'+w+':\\n') for w in ('scope','sections','segments','assets'))\ne=s.index('\\nnotes:\\n') if '\\nnotes:\\n' in s else asset_start"
assert s.count(before)==1
s=s.replace(before,after)
compile(s,str(p),'exec')
p.write_text(s,encoding='utf-8',newline='\n')

