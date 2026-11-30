from pathlib import Path
p=Path(__file__).with_name('fuchs_append.py')
s=p.read_text(encoding='utf-8')
old="import pathlib,sys,yaml,json,subprocess,hashlib"
assert s.count(old)==1
s=s.replace(old,old+',xml.etree.ElementTree as ET')
pos="def loc(p,z):"
ins="""_scan=ET.parse(pathlib.Path(r'[local-path]')/'fuchs-scandata.xml')
PAGE_LEAF={int(x.findtext('pageNumber')):int(x.attrib['leafNum']) for x in _scan.findall('.//page') if (x.findtext('pageNumber') or '').isdigit()}
def plate_leaf(leaf):
    return {'source_id':'uoft-1909','precision':'page','pdf_page':leaf,'url':f'https://archive.org/details/dierevolutiondes00fuchuoft/page/n{leaf}/mode/1up'}
"""
assert s.count(pos)==1
s=s.replace(pos,ins+pos)
assert s.count('{p+18}')==1
s=s.replace('{p+18}','{PAGE_LEAF[p]}')
old="}\nlast,prefix,ids,oldpage,endpage,nextid,description,gap=configs[batch]"
new="""'01p':('chapter-01-separator-08','01p',['chapter-01-p028','chapter-01-note-text-01','chapter-01-wolff-section-caption'],31,33,'chapter-01-p029',
'略標題紙、標題紙、目次、著者序文（原刊VII〜XII頁）全文、直後の図版の題字、第1章冒頭（原刊1〜33頁途中、ゲーテの舞台改革と巡業劇団の書割舞台まで）、原注1件とヴォルフ出典の図版の題字を初稿として収録。',
'第1章の原刊33頁途中（An eine illusorische Vortäuschung der Wirklichkeit …）'),
}
last,prefix,ids,oldpage,endpage,nextid,description,gap=configs[batch]"""
assert s.count(old)==1 and "'01p':" not in s
s=s.replace(old,new)
needle="    segs.append(sg)"
add="""    if id=='chapter-01-p028':
        sg['attributions']=[]
        quotes=[
          ('„Schiller hatte den guten Gedanken, ein eigenes Haus für die Tragödie zu bauen“','「シラーには、悲劇のために専用の劇場を建てるという、よい考えがあった」','1909年版がゲーテの発言として引用。原典内の箇所は未照合。'),
          ('„Denn nicht allein, was auf dem Theater, sondern auch was vonseiten der bildenden Kunst geleistet worden, wäre wieder zu beleben und zu benützen“','「なぜなら、舞台で成し遂げられたことばかりでなく、造形芸術の側で成し遂げられたことも、よみがえらせ、生かすべきなのだから」','1909年版は1815年5月のゲーテ「『プロセルピナ』について」を出典とする。'),
          ('„zu diesem Endzwecke verbinden wollten, in dem die Talente des Landschaftsmalers und Architekten vereinigt angesprochen werden.“','「この最終目的のために協力していただきたい。そこでは風景画家と建築家の才能が一つになって求められるのである。」','同じくゲーテ「『プロセルピナ』について」からの引用。'),
        ]
        for a,b,ev in quotes:
            sg['attributions'].append({'voice':'quoted_person','name_ja':'ヨハン・ヴォルフガング・フォン・ゲーテ','name_original':'Johann Wolfgang von Goethe','source_span':span(de,a),'translation_span':span(ja,b),'evidence_ja':ev})
    if id=='chapter-01-wolff-section-caption':
        sg['source_locations']=[plate_leaf(51)]
"""
assert s.count(needle)==1
s=s.replace(needle,add+needle)
o="out=s[:a+1]+dump('scope',sc)+ss+s[c+1:e+1]+dump('segments',segs).split('\\n',1)[1]+s[e+1:]\nnew=yaml.safe_load(out)\nfor k in old.keys()-{'scope','sections','segments'}: assert old[k]==new[k],k"
n="""extra=set()
tail=s[e+1:]
part=''
if batch=='01p':
    ps,se,cp=segs
    note={'id':'chapter-01-note-01','origin':'author','label':'*)','form':'footnote','source_locations':se['source_locations'],'body':[{'segment_id':se['id']}]}
    ref={'id':'chapter-01-note-ref-01','kind':'note','origin':'source','from':{'segment_id':ps['id'],'source_span':span(ps['source_text'],'*)'),'translation_span':span(ps['translation_ja'],'［*］')},'to':{'type':'note','id':note['id']},'status':'verified'}
    asset={'id':'asset-wolff-lauchstaedt-section','status':'planned','path':'assets/fuchs-revolution-of-the-theatre/wolff-lauchstaedt-section.jpg','media_type':'image/jpeg','rights':{'status':'unknown','note_ja':'1909年版原刊32–33頁の間の無頁番号の図版。G. ヴォルフの1908年刊本からの転載と題字が示す。図自体の作者・権利は未確定。'},'source_locations':cp['source_locations']}
    figure={'id':'figure-wolff-lauchstaedt-section','asset_id':asset['id'],'caption_ja':None,'caption_segment_ids':[cp['id']],'alt_ja':'ゲーテ劇場の長手方向の断面。客席の床の傾きと、舞台前後の建物の高さが見える。','placement':{'anchor_type':'segment','anchor_id':cp['id'],'position':'before'},'required':True,'description_ja':'無頁番号の図版は原刊32頁と33頁の間に挿入される。連続する本文段落は分割せず、正本では当該本文の後ろに図版・題字単位を置く。'}
    part=dump('notes',old.get('notes',[])+[note])+dump('references',old.get('references',[])+[ref])
    tail=dump('assets',old['assets']+[asset])+dump('figures',old['figures']+[figure])+s[s.index('workflow:\\n',e+1):]
    sc['known_gaps'].append({'source_id':'uoft-1909','description_ja':'原刊32–33頁間のG. ヴォルフ出典の断面図は題字のみ収録。図の画像は個別の権利・帰属調査を経てから配置する。','figure_ids':[figure['id']]})
    extra={'assets','figures','notes','references'}
out=s[:a+1]+dump('scope',sc)+ss+s[c+1:e+1]+dump('segments',segs).split('\\n',1)[1]+part+tail
new=yaml.safe_load(out)
for k in old.keys()-{'scope','sections','segments'}-extra: assert old[k]==new[k],k"""
assert s.count(o)==1
s=s.replace(o,n)
compile(s,str(p),'exec')
p.write_text(s,encoding='utf-8',newline='\n')

