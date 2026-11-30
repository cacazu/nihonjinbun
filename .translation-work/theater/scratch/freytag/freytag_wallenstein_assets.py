from pathlib import Path
from PIL import Image
from io import BytesIO
import hashlib,json
d=Path(__file__).resolve().parent
root=d.parents[1]/'drafts/freytag'
s=Image.open(d/'freytag-p177-native.jpg').convert('RGB')
assert s.size==(1448,2353)
coord=[(97,788,330,993),(104,1201,444,1403),(86,1546,645,2003)]
alts=[
'山形の線が左端 a から b を通って頂点 c に昇り、d を通って右端 e に下る。一般的な筋の五つの局面。',
'a・b を通って頂点 c へ上る線は、d まで緩い下りとなったあと、e へ急落する。恋人たちの筋を除いた場合のヴァレンシュタイン。',
'左を A、右を B とする図。『ピッコローミニ』の点線と『ヴァレンシュタインの死』の実線が交わる。二つの始動の契機 a¹・a²、二つの頂点 c¹・c²、二つの破局 e¹・e² を示す。'
]
assets=[]
figures=[]
for i,(x,y,r,b) in enumerate(coord,1):
    asset_id=f'wallenstein-diagram-{i}'
    fig_id=f'freytag-wallenstein-{i}'
    path=f'assets/freytag-technique-of-drama/{asset_id}.jpg'
    f=root/path
    assert not f.exists() and f.parent.is_dir()
    img=s.crop((x,y,r,b))
    buf=BytesIO()
    img.save(buf,format='JPEG',quality=97,subsampling=0,optimize=True)
    bb=buf.getvalue()
    f.write_bytes(bb)
    a={'id':asset_id,'status':'available','path':path,'media_type':'image/jpeg','sha256':hashlib.sha256(bb).hexdigest(),'bytes':len(bb),'width':img.width,'height':img.height,'rights':{'status':'public_domain','license_id':'PDM-1.0','license_url':'https://creativecommons.org/publicdomain/mark/1.0/','evidence_url':'https://www.e-rara.ch/zuz/content/titleinfo/28070988','attribution':f'Gustav Freytag, Die Technik des Dramas. Leipzig: S. Hirzel, 1863, p. 177, diagram {i}. Zentralbibliothek Zürich, CFM K 65 / e-rara, https://doi.org/10.3931/e-rara-101698','note_ja':'原著者が1863年初版原注に掲げた図。e-raraの紙面デジタル複製を使用（PDMの個別表示、共通案内 https://www.e-rara.ch/wiki/termsOfUse ）。正確な出典を記載。商用も利用可。'},'source_locations':[{'source_id':'erara-1863','precision':'page','url':'https://www.e-rara.ch/zuz/content/zoom/28071179','printed_page':'177'}],'processing':[{'kind':'crop','description_ja':f'1863年版177頁の原注の構成図{i}を裁ち出した。傍らの説明本文は翻刻・翻訳に収めた。','crop':{'unit':'pixel','x':x,'y':y,'width':r-x,'height':b-y},'coordinate_image_width':s.width,'coordinate_image_height':s.height}]}
    assets.append(a)
    figures.append({'id':fig_id,'asset_id':asset_id,'caption_ja':None,'text_segment_ids':[f'chapter-02-section-05-wallenstein-fig-{i}-labels'],'alt_ja':alts[i-1],'placement':{'anchor_type':'segment','anchor_id':f'chapter-02-section-05-note-text-0{i}','position':'after'},'required':True,'description_ja':f'原刊177頁の著者原注に配置された構成図{i}。'})
    print(asset_id,img.size,a['sha256'])
(d/'freytag-wallenstein-figures.json').write_text(json.dumps({'assets':assets,'figures':figures},ensure_ascii=False,indent=2)+'\n',encoding='utf8')
