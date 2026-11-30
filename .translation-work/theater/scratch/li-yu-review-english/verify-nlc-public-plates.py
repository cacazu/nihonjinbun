from pathlib import Path
from PIL import Image
import json,hashlib
r=Path('original-figures-archive-review');d=r/'publication-candidates'
h=lambda b:hashlib.sha256(b).hexdigest()
pdf=r/'nlc-early-v5.pdf'; raw=pdf.read_bytes()
assert h(raw)=='14558ad620d856dd9050aa1698818d75f4893cbee948d4d9387328b92a2e2885'
pdf_url='https://upload.wikimedia.org/wikipedia/commons/3/3e/NLC892-411999028376-148659_%E9%96%91%E6%83%85%E5%81%B6%E5%AF%84_%E7%AC%AC5%E5%86%8A.pdf'
c_url='https://commons.wikimedia.org/wiki/File:NLC892-411999028376-148659_閑情偶寄_第5冊.pdf'
ids=[
 ('li-fig-scroll-plaque',53,92,'s0372','手卷額','手巻きの書画のような扁額','巻き物に似せた錦縁の中に「天半朱霞」。左に款記と方印がある。','天半朱霞','空に浮かぶ赤い霞。',[1061,258,953,1472],'NLC右葉とCADAL p92で題・題字・錦縁・二つの軸・小款・印の配列が一致。Harvard早刊にないからと碑文額で代用しない。'),
 ('li-fig-stone-plaque',56,None,'s0378','石光匾','石のように見せた扁額','いくつもの岩に囲まれた暗い面に大きな白抜き文字がある。',None,None,[1053,292,953,1450],'NLC巻9本文「卽虛白一種」と同じ見開きの独立図。主底本の記述s0378と対応。本文と同一見開きの正規図で、図中題字の細読は未確定。'),
 ('li-fig-autumn-plaque',57,99,'s0380','秋葉匾','紅葉の扁額','横長の葉に葉脈と「來山閣」、左寄りに小さな款と印がある。','來山閣','来山閣。',[1041,275,970,1452],'NLC右葉とCADAL p99で「秋葉匾」、葉形と「來山閣」、小款・印、上段の余白が一致。Harvard同図の上段「小家樣」はNLC・CADALにはない。'),
]
assets=[]
for id,p,cp,anchor,zh,ja,alt,x,y,xywh,proof in ids:
 f=d/(id+'.jpg'); b=f.read_bytes(); assert b.startswith(b'\xff\xd8')
 with Image.open(f) as im: im.verify();w,v=im.size
 rec=dict(id=id,status='candidate',anchor_id=anchor,title_zh=zh,title_ja=ja,alt_ja=alt,file=f.name,local_path=str(f.resolve()),recommended_repository_path='assets/xianqing-ouji-zh-ja/'+f.name,mime_type='image/jpeg',sha256=h(b),bytes=len(b),width=w,height=v,
 source_url=pdf_url+f'#page={p}',source_catalog_url='https://read.nlc.cn/allSearch/searchDetail?fid=411999028376&indexName=data_892&searchType=all&showType=1',source_pdf_page=p,source_physical_volume=5,work_volume=9,side='right',source_pdf_sha256=h(raw),dpi=150,source_pdf_crop_xywh=xywh,crop_ja='PDFの右葉、原刊図題・画枠・図内文字を含む領域を忠実に画像化した。中国国家図書館のデジタル表示の透かしはそのまま。描き直し・画像修復なし。',
 cadal_comparison={'physical_volume':5 if cp else None,'pdf_pages':[cp] if cp else [],'visual_observation_ja':proof},
 rights={'status':'public_domain','mark_url':'https://creativecommons.org/publicdomain/mark/1.0/','rights_url':c_url+'#Licensing','commons_copy':c_url,'credit':'中国国家図書館所蔵『閑情偶寄』翼聖堂・清康熙年間刊、善本書号16866。Wikimedia Commons公開のファクシミリ。','note_ja':'Commonsの同ファイルは機械的影印としてPD-scan・原著PD・米国の古刊公有・PDM明記。透かしと帰属を保持し、日本語訳のCC0の対象としない。'})
 if x:rec.update(figure_text_zh=x,figure_text_ja=y)
 assets.append(rec)
p=d/'li-nlc-publication-candidates.json'
p.write_bytes((json.dumps(dict(asset_count=3,assets=assets),ensure_ascii=False,indent=2)+'\n').encode())
print(p.resolve(),h(p.read_bytes()),sum(x['bytes'] for x in assets),[(x['id'],x['width'],x['height']) for x in assets])