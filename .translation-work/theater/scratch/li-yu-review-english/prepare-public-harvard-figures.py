from pathlib import Path
from urllib.request import Request,urlopen
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
import hashlib,json,math
def h(b):return hashlib.sha256(b).hexdigest()
r=Path('original-figures-archive-review')
out=r/'publication-candidates';out.mkdir(exist_ok=True)
m=Path('../li-yu/li-figures-manifest.json')
M=json.loads(m.read_bytes())
spec={a[0]:a for a in M['current']+M['extra']}
spec['li-fig-stele-plaque']=['li-fig-stele-plaque',None,[],'s0370','碑文額','碑文のような扁額','飾り枠のある方形の板に「芥子園」を石碑のように白く刻んだ例。左に題記と方印。','芥子園','芥子園']
scans=json.loads(Path('../li-yu/harvard-full-manifest.json').read_bytes())['sequences'][0]['canvases']
boxes=[
('lattice',251,'right',(642,180,1173,940),'縦横の格子22区画・題字「縱橫格」。'),
('diagonal',252,'both',(36,168,1171,949),'右に題字。逆向きの斜桟二葉。同じ見開きを保持し、取合せや継ぎ目の新設なし。'),
('waves',254,'both',(33,165,1170,947),'右に題字。各葉で波線4段と梅花が交互に並ぶ。右→左両葉を元の見開きのまま保持。'),
('boat-one',260,'right',(641,150,1179,936),'扇面窓のある1隻が手前、上方に橋。図内題字なし。'),
('boat-two',260,'left',(42,162,576,940),'水上2隻、飛ぶ鳥、岸の建物。図内題字なし。'),
('fan-sliding',261,'left',(37,176,571,937),'扇形の左右可動板と図題を保持。'),
('fan-flowers',263,'right',(643,176,1167,937),'図題と上下二つの扇面に草花・岩。'),
('fan-birds',263,'left',(37,178,570,943),'上下の二扇面。鳥と止まり場、松。図題を含む。'),
('landscape-window',266,'left',(38,163,568,937),'上に吊り手二本、下辺は巻軸を含む。掛幅内の岩山・水辺の全景。'),
('scroll-window',266,'right',(635,157,1178,935),'柱に掛けた山水窓と手前の人物四人、作業台。'),
('plum-window',267,'left',(34,170,559,938),'図題「梅牕」、枝と花、それらを囲む画枠。'),
('banana-couplet',283,'left',(37,159,571,951),'芭蕉二葉、葉脈・本字・題・款・印を保持。'),
('bamboo-couplet',284,'left',(34,154,564,955),'竹節を連ねた二本の対聯、七字ずつと題字。'),
('stele-plaque',286,'right',(638,161,1164,949),'HARに実在する別図。CADAL p92の手卷額ではない。題字と「芥子園」、白字の款と方印を一葉に保持。'),
('album-plaque',287,'right',(631,165,1160,943),'一・房・山の三板の左に題記と二印がある。題字と四連構成を保持。'),
('white-plaque',288,'right',(633,174,1174,946),'白抜き「浮白軒」、小印、上部の「虛白匾」を保持。原刊の資料では横長の板なのでaltは『横長』を推奨。'),
('warm-chair',305,'right',(656,157,1177,928),'暖椅式の題と人物三人、暖椅・足元道具を保持。歴史図であり現在の安全な暖房法とはしない。')
]
credit='Harvard-Yenching Library, Harvard University, 『閒情偶寄』十六卷（1671年頃、序による推定）'
policy='https://library.harvard.edu/about/policies/policy-access-digital-reproductions-works-public-domain'
terms='https://library.harvard.edu/about/policies/privacy-terms-use-copyright-information#digitized-content-copyright--viewer-terms-of-use'
catalog='https://id.lib.harvard.edu/alma/990080074400203941/catalog'
mf='https://nrs.lib.harvard.edu/URN-3:FHCL:26853026:MANIFEST:2'
assert h(m.read_bytes())=='4aa3291c4393bc4c4a534258c4ef181a9bfe863f668457015a859f73ef0baa4b'
n=lambda i:f'https://commons.wikimedia.org/wiki/File:Harvard_drs_53913856_閒情偶寄_v.{i}.pdf'
def fetch(row):
 short,seq,side,b1200,proof=row; id='li-fig-'+short; s=spec[id]; c=scans[seq-1]
 v=4 if seq<=269 else 5; first=196 if v==4 else 270
 drs=c['@id'].split('drs:')[1]; prefix=f'https://ids.lib.harvard.edu/ids/iiif/{drs}'
 scale=c['width']/1200
 x1,y1=map(math.floor,(b1200[0]*scale,b1200[1]*scale))
 x2,y2=map(math.ceil,(b1200[2]*scale,b1200[3]*scale))
 box=[x1,y1,x2-x1,y2-y1]
 assert x2<c['width'] and y2<c['height']
 width=1900 if side=='both' else 1450
 u=f'{prefix}/{",".join(map(str,box))}/{width},/0/default.jpg'
 local=out/f'{id}.jpg'
 f=urlopen(Request(u,headers={'User-Agent':'Mozilla/5.0','Accept':'image/jpeg'}),timeout=20)
 b=f.read(); assert f.status==200 and b.startswith(b'\xff\xd8');local.write_bytes(b)
 with Image.open(local) as im:
  im.verify(); w,hh=im.size
  assert w==width
 a=dict(id=id,status='candidate',anchor_id=s[3],title_zh=s[4],title_ja=s[5],alt_ja=s[6],file=local.name,local_path=str(local.resolve()),recommended_repository_path='assets/xianqing-ouji-zh-ja/'+local.name,mime_type='image/jpeg',sha256=h(b),bytes=len(b),width=w,height=hh,
 source_url=u,source_full_image_url=prefix+'/full/full/0/default.jpg',source_full_image_sha256=h((r/f'harvard-full-{seq:03}.jpg').read_bytes()),source_catalog_url=catalog,source_iiif_manifest=mf,sequence=seq,canvas=c['@id'],source_pdf_page=seq-first+1,source_physical_volume=v,work_volume=8 if v==4 else 10 if seq==305 else 9,side=side,source_iiif_region_xywh=box,crop_ja=('同じ高精細見開きから図と題を含む範囲を公式IIIFで切り出した。二葉の配置は原本のまま、補綴・文字改変・合成なし。' if side=='both' else '図と原刊図題を含む片葉を公式IIIFで切り出した。描画・加筆・文字改変なし。'),cadal_comparison={'physical_volume':s[1],'pdf_pages':s[2],'visual_observation_ja':proof},rights={'status':'public_domain','mark_url':'https://creativecommons.org/publicdomain/mark/1.0/','policy_url':policy,'terms_url':terms,'commons_copy':n(v),'credit':credit,'note_ja':'清代木版刊（序年から1671年前後と推定）、公開IIIFの機械的複製。Harvard公有資料ポリシーと公開のCommons画像に従う。新訳のCC0の対象外。所蔵館の推奨・後援を示さない。'})
 if short=='white-plaque':a['alt_ja']='暗い地に「浮白軒」の白文字が浮かぶ横長の扁額。左端に印がある。'
 if len(s)>7:a['figure_text_zh']=s[7];a['figure_text_ja']=s[8]
 return a
with ThreadPoolExecutor(5) as ex:
 assets=list(ex.map(fetch,boxes))
p=out/'li-harvard-publication-candidates.json'
d=dict(asset_count=len(assets),assets=assets,cadal_manifest_sha256=h(m.read_bytes()),omitted_pending=[{'id':'li-fig-scroll-plaque','reason_ja':'Harvard同書では代わりではない別図。NLC翼聖堂本で同図を確認済、画像個別登録を別途準備。'},{'id':'li-fig-autumn-plaque','reason_ja':'Harvardに上段「小家樣」の組成差。CADAL版に対応する独立画像を確認中。'}])
p.write_bytes((json.dumps(d,ensure_ascii=False,indent=2)+'\n').encode())
print(p.resolve(),len(assets),sum(x['bytes'] for x in assets),h(p.read_bytes()))