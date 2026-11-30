from pathlib import Path
from PIL import Image
from io import BytesIO
import json,hashlib
d=Path(__file__).resolve().parent
target=d.parents[1]/'drafts/fuchs'
name='assets/fuchs-revolution-of-the-theatre/littmann-theatre-section-1904.jpg'
f=target/name
assert f.parent.is_dir() and not f.exists()
src=Image.open(d/'fuchs-plate-littmann-77-native.jpg').convert('RGB')
assert src.size==(1887,3145)
x,y,z,u=175,155,1195,3005
out=src.crop((x,y,z,u)).transpose(Image.Transpose.ROTATE_270)
buf=BytesIO()
out.save(buf,format='JPEG',quality=95,subsampling=0,optimize=True)
bb=buf.getvalue()
f.write_bytes(bb)
a={'id':'asset-littmann-theatre-section-1904','path':name,'status':'available','media_type':'image/jpeg','sha256':hashlib.sha256(bb).hexdigest(),'bytes':len(bb),'width':out.width,'height':out.height,'rights':{'status':'public_domain','jurisdiction':'JP / DE / US','attribution':'マックス・リットマン「劇場の断面図」（1904年構想）。Georg Fuchs, Die Revolution des Theaters, 1909年、原刊56–57頁間。トロント大学所蔵本のInternet Archiveスキャン。','evidence_url':'https://www.deutsche-biographie.de/sfz51960.html','note_ja':'原刊の署名 Prof. M. Littmann により建築家マックス・リットマン（1862–1931）を特定。図に1904年の構想と明記され、ドイツでの1909年公刊を底本で確認。ドイツおよび日本では作者没後の保護期間が満了し、アメリカでも1909年に出た版は満了。忠実なスキャンから図の範囲だけを裁ち出して回転。'},'source_locations':[{'source_id':'uoft-1909','precision':'page','url':'https://iiif.archive.org/iiif/dierevolutiondes00fuchuoft%2477/full/full/0/default.jpg'}],'processing':[{'kind':'crop','description_ja':'図全体を裁ち出し、紙面の活字題字と署名は別途翻刻・翻訳した。','crop':{'unit':'pixel','x':x,'y':y,'width':z-x,'height':u-y},'coordinate_image_width':src.width,'coordinate_image_height':src.height},{'kind':'rotate','description_ja':'本来の横向きで読めるよう、時計回りに90度回転した。'}]}
(d/'fuchs-littmann-asset.json').write_text(json.dumps(a,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(a['path'],a['width'],a['height'],a['sha256'])
