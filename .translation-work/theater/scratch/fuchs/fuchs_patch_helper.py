from pathlib import Path
p=Path(__file__).with_name("fuchs_append.py")
s=p.read_text(encoding="utf8")
d="}\nlast,prefix,ids,oldpage,endpage,nextid,description,gap=configs[batch]"
assert s.count(d)==1 and "'03e':" not in s
s=s.replace(d,"'03e':('chapter-03-p014','03e',['chapter-03-p015','chapter-03-p016'],76,78,'chapter-03-p017','略標題紙・標題紙・献辞・序・目次、第1、2章全文および第3章原刊78頁末までの紙面照合済み初稿。原注5件、訳注1件、画像3点。','第3章の原刊79頁冒頭'),\n"+d)

a="    segs.append(sg)"
assert s.count(a)==1
s=s.replace(a,"""    if id=='chapter-03-p016':
        ds=[('„Die griechische Kunst ist nicht denkbar ohne die griechische Gymnastik“','「ギリシアの体育なしに、ギリシアの芸術は考えられない」'),('„Auch in unserem Volke fehlt es nicht','「私たちの民衆にも、真に民衆に固有の')]
        qq=[]
        for i,(dq,jq) in enumerate(ds):
            if i:
                c=de.index(dq); dq=de[c:de.index('emporführen kann.“',c)+len('emporführen kann.“')]
                c=ja.index(jq); jq=ja[c:ja.index('達しうるかがわかる。」',c)+len('達しうるかがわかる。」')]
            qq.append({'voice':'quoted_person','name_ja':'アドルフ・フルトヴェングラー','name_original':'Adolf Furtwängler','source_span':span(de,dq),'translation_span':span(ja,jq),'evidence_ja':'1909年版のフックスがフルトヴェングラーとして引用。考古学者アドルフ・フルトヴェングラー（1853–1907）の同主題の著作 Die Bedeutung der Gymnastik in der griechischen Kunst（1905年）は当時のミュンヘン大学の著作記録 https://epub.ub.uni-muenchen.de/13629/1/lmu_chronik_1905_06.pdf にある。原掲載頁は未照合。'})
        sg['attributions']=qq
    segs.append(sg)""")
compile(s,str(p),"exec")
p.write_text(s,encoding="utf8",newline="\n")
