from pathlib import Path
p=Path(__file__).with_name('fuchs_append.py')
s=p.read_text(encoding='utf8')
a=s.index("    if id=='chapter-02-p006':\n        pairs=")
b=s.index("    segs.append(sg)",a)
s=s[:a]+"""    if id in ('chapter-02-p006','chapter-02-p007'):
        def sub(tx,whole,part):
            i=tx.index(whole)+whole.index(part)
            return {'start':i,'end':i+len(part),'exact':part}
        if id=='chapter-02-p006':
            ds=[('ein Mensch zu dem „Kunstwerk“ in Wechselbeziehung',None),('„Erlebnis“','Erlebnis'),('sondern ist Bewegung','Bewegung')]
            ts=[('人が『芸術作品』と互いに働きかけ合い',None),('『体験』','体験'),('主体でもなく、動き','動き')]
        else:
            ds=[('Erlebnis vor','Erlebnis'),('auf der Bühne vorgeht','auf'),('künstlerische Realität','künstlerische'),('der Zuschauer ist','Zuschauer'),('anders erlebt','anders'),('Bewegungsform erlebt wird','erlebt'),('alles bei','alles'),('schlechthin alles','alles'),('wichtigsten auszulesen','wichtigsten'),('beides nötig','beides')]
            ts=[('舞台の前での体験','体験'),('舞台の上で起こること','上'),('芸術上の現実','芸術上の'),('観客のなかである','観客'),('違ったふうにそれを体験する','違ったふうに'),('形として体験される瞬間','体験される'),('すべて、文字どおり','すべて'),('文字どおりすべて','すべて'),('最も重要なもの',None),('どちらも必要','どちらも')]
        sg['annotations']=[{'side':side,'kind':'emphasis','span':sub(tx,whole,part or whole)} for side,tx,groups in [('source',de,ds),('translation',ja,ts)] for whole,part in groups]
"""+s[b:]
compile(s,str(p),'exec')
p.write_text(s,encoding='utf8',newline='\n')