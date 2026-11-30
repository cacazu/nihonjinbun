from pathlib import Path
from io import BytesIO
import hashlib,subprocess,sys,yaml
from PIL import Image
d=Path(__file__).resolve().parent
repo=d.parents[3]
root=repo/'theater/drafts/freytag'
p=root/'freytag-technique-of-drama-de-ja.yaml'
validator=(Path(__file__).resolve().parents[5] / 'book-sources/translated-yaml/scripts/translation_yaml.py')
raw=p.read_bytes()
s=raw.decode('utf8')
old=yaml.safe_load(s)
assert old['assets'][0]['id']=='pyramid-first-edition' and old['assets'][0]['status']=='planned'
b=(d/'freytag-pyramid-first-edition.jpg').read_bytes()
sha=hashlib.sha256(b).hexdigest()
assert sha=='47478174db52ea9a64ec733bf76f9f8b5696f921859644b10c336e63fae35f29'
with Image.open(BytesIO(b)) as im:
    assert im.size==(220,220) and im.format=='JPEG'
    im.verify()
add="""    bytes: %d
    sha256: "%s"
    width: 220
    height: 220
    processing:
      - kind: "crop"
        description_ja: "書き込みを含まない原刊100頁の図をe-rara IIIFから原寸で切り出し。線と a–e の文字を収録。"
        crop:
          unit: "pixel"
          x: 285
          y: 1402
          width: 220
          height: 220
        coordinate_image_width: 1448
        coordinate_image_height: 2353
""" % (len(b),sha)
pre,rest=s.split('assets:\n',1)
ast,post=rest.split('figures:\n',1)
assert ast.count('status:')==2
ast=ast.replace('status: "planned"','status: "available"').replace('e-raraでPublic Domain Mark。図の範囲を公式IIIFから確認したが、公開用の正規画像は未配置。','e-raraでPublic Domain Mark。所蔵機関の参照表記（著者・刊行地・所蔵請求記号・永続識別子）と原刊頁を記録。忠実な原寸切り出し。')
assert pre.count('原刊100頁の五部構成図は図中文字と位置を初稿に収録。公開用の図版アセットは未配置。')==1
pre=pre.replace('    - source_id: "erara-1863"\n      description_ja: "原刊100頁の五部構成図は図中文字と位置を初稿に収録。公開用の図版アセットは未配置。"\n      figure_ids:\n        - "freytag-pyramid"\n','')
updated=pre+'assets:\n'+ast+add+'figures:\n'+post
new=yaml.safe_load(updated)
assert all(new[k]==old[k] for k in old if k not in ('scope','assets'))
assert len(new['scope']['known_gaps'])==len(old['scope']['known_gaps'])-1
dst=root/old['assets'][0]['path']
assert dst.resolve().is_relative_to(root.resolve()) and not dst.exists()
dst.parent.mkdir(parents=True,exist_ok=True)
dst.write_bytes(b)
tmp=d/'freytag-validate-pyramid.yaml'
tmp.write_text(updated,encoding='utf8',newline='\n')
subprocess.run([sys.executable,str(validator),'--root',str(root),str(tmp)],check=True)
assert p.read_bytes()==raw
p.write_bytes(tmp.read_bytes())
print(sha,hashlib.sha256(p.read_bytes()).hexdigest(),len(new['segments']))
