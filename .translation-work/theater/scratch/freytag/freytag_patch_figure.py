from pathlib import Path
p=Path(__file__).with_name('freytag_append.py')
s=p.read_text(encoding='utf-8')
sx="""PYRAMID={'asset':{'id':'pyramid-first-edition','status':'planned','path':'assets/freytag-technique-of-drama/pyramid-first-edition.jpg','media_type':'image/jpeg','rights':{'status':'public_domain','evidence_url':'https://doi.org/10.3931/e-rara-101698','attribution':'Zentralbibliothek Zürich, CFM K 65, p. 100 / e-rara','note_ja':'フライタークが1863年初版に載せた図。e-raraでPublic Domain Mark。図の範囲を公式IIIFから確認したが、公開用の正規画像は未配置。'},'source_locations':[{**get_loc(100,100),'url':'https://www.e-rara.ch/i3f/v20/28071102/285,1402,220,220/full/0/default.jpg'}]},'figure':{'id':'freytag-pyramid','asset_id':'pyramid-first-edition','caption_ja':None,'text_segment_ids':['chapter-02-section-02-pyramid-labels'],'alt_ja':'線は左下aから左斜面bを経て頂点cまで上がり、右斜面dを経て右下eまで下がる。aは導入、bは上昇、cは頂点、dは下降または転換、eは破局。','placement':{'anchor_type':'segment','anchor_id':'chapter-02-section-02-p002','position':'before'},'required':True,'description_ja':'著者の五部構成図。原版右下の e は印刷がかすれているため、同頁の本文の列挙でも確認した。'},'gap':{'source_id':'erara-1863','description_ja':'原刊100頁の五部構成図は図中文字と位置を初稿に収録。公開用の図版アセットは未配置。','figure_ids':['freytag-pyramid']}}
"""
v='def merge(previous,rows,sections,notes_for,anno,nextid,nextdesc,included,id_b):'
assert v in s and 'PYRAMID=' not in s
s=s.replace(v,sx+v)
v2="    newsc['known_gaps'][0]['description_ja']=nextdesc+f' 次の固定IDは {nextid}。'"
s=s.replace(v2,v2+"\n    if id_b=='2-02a':newsc['known_gaps'].append(PYRAMID['gap'])")
v3='    s+=w'
li="""    for key,idx in [('assets','asset'),('figures','figure')]:
        arr=old.get(key,[])+([PYRAMID[idx]] if id_b=='2-02a' else [])
        if arr:s+=key+':\\n'+part(key,arr)
"""
assert v3 in s
s=s.replace(v3,li+v3)
compile(s,str(p),'exec')
p.write_text(s,encoding='utf-8',newline='\n')
