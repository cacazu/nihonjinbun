from pathlib import Path
p=Path(__file__).with_name('freytag_append.py')
s=p.read_text(encoding='utf8')
line='def merge(previous,rows,sections,notes_for,anno,nextid,nextdesc,included,id_b):'
k="EXTEND['5-01c']={'chapter-05':('281','285')}\n"
assert k not in s and s.count(line)==1
s=s.replace(line,k+line)
tok="else:\n    raise RuntimeError('unrecognized batch')"
assert s.count(tok)==1 and "elif id=='5-01c'" not in s
block="""elif id=='5-01c':
    sec='chapter-05'
    save(id,('chapter-05-p018',[],[],{},'chapter-06-heading','第6章（原刊286～306頁）と巻末目次・奥付（原刊307～310頁）の完訳済み断片が本稿未統合。',pref+'、第1～5章全訳、原注23件・訳注5件（原刊1～285頁）の初稿収録。'))
"""
s=s.replace(tok,block+tok)
compile(s,str(p),'exec')
p.write_text(s,encoding='utf8',newline='\n')
