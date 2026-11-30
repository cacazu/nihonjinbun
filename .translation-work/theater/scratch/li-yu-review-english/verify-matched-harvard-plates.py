from pathlib import Path
from PIL import Image
import hashlib,json
p=Path('original-figures-archive-review/publication-candidates/li-harvard-publication-candidates.json')
d=json.loads(p.read_bytes())
d['visual_validation_ja']='すべて左右を見比べ、題のある図は題、ない図は画面構図、各面の順番・原刊の左右を照合した。色は公開されたカラー影印のまま。該当16図はCADALと構図・原刊図題同型、碑文額は別図として原稿の該当本文s0370と照合。HARとCADALは冊内配列の差がある（とくに山水窓と尺幅窓が同一見開きの別葉）。'
seen=set()
for a in d['assets']:
 raw=(p.parent/a['file']).read_bytes(); sz=Image.open(p.parent/a['file']).size
 assert hashlib.sha256(raw).hexdigest()==a['sha256'] and len(raw)==a['bytes'] and sz==(a['width'],a['height'])
 assert a['id'] not in seen; seen.add(a['id'])
 if a['id']=='li-fig-lattice':a['cadal_comparison']['visual_observation_ja']='縦材と横材が隣り合う格子模様、題字「縱橫格」。'
 if a['id']=='li-fig-white-plaque':a['figure_text_zh']='浮白軒';a['figure_text_ja']='浮白軒'
 if a['id']=='li-fig-fan-sliding':a['public_image_note_ja']='Harvard影印では右端の題字に一部かすれがあり、図の原題の転記はCADALの同図を併照。'
 if a['id']=='li-fig-stele-plaque':
  a['cadal_comparison']['status']='not_a_replacement'
  a['source_named_hand_zh']='龔鼎孳';a['source_named_hand_ja']='龔鼎孳（題字）'
  a['corroboration_url']='https://www.shidianguji.com/zh/book/HY0789/chapter/1kvm5chwkdhxn'
 else:a['cadal_comparison']['status']='design_and_title_matched'
p.write_bytes((json.dumps(d,ensure_ascii=False,indent=2)+'\n').encode())
print(hashlib.sha256(p.read_bytes()).hexdigest(),len(seen),sum(x['bytes'] for x in d['assets']))