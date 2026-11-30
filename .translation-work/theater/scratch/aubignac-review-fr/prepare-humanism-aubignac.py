from pathlib import Path
from datetime import datetime,timezone,timedelta
from io import BytesIO
from PIL import Image
import argparse, hashlib,json, re, subprocess,sys,yaml

scratch=Path(__file__).resolve().parent
g=scratch.parents[4]
N=Path(__file__).resolve().parents[4]; H=Path(__file__).resolve().parents[5]
P=H/'book-sources'/'translated-yaml'
slug='la-pratique-du-theatre'
rel='translations/theatre/aubignac-pratique-du-theatre-1657-fr-ja.yaml'
commit='8ece45f8a7414af618bbef8b3898a52dcd836faa'
blob='dfc75cd75a5746bbde941f5a988f5ab220a9e7ee'
today=datetime.now(timezone(timedelta(hours=9))).date().isoformat()
sha=lambda b:hashlib.sha256(b).hexdigest()
raw=subprocess.check_output(['git','-C',str(N),'show',f'{commit}:{rel}'])
assert sha(raw)=='d01f99f65133e0ecb925c14be3ab8ed041b27c38195089c0bf9637a5cf3e9a8d'
assert subprocess.check_output(['git','-C',str(N),'rev-parse',f'{commit}:{rel}'],text=True).strip()==blob
assert subprocess.run(['git','-C',str(N),'merge-base','--is-ancestor',commit,'origin/main'],capture_output=True).returncode==0
w=yaml.safe_load(raw)
units={x['id']:x for x in w['segments']}
by_id={x['id']:x for x in w['sections']}
assert all(i in by_id for i in ('front','priv','book1','book1-ch1','source-toc','toc-1-head','toc-2-head','toc-3-head','toc-4-head'))
assert units['aubignac-0010']['section_id']=='book1-ch1' and units['aubignac-0010']['translation_ja']=='第一章'
assert units['aubignac-0011']['translation_ja'].startswith('本書の序を兼ねて。')
assert (len(units),len(w['notes']),len(w['references']))==(909,219,258)
labels={'book1':'第一巻','book2':'第二巻','book3':'第三巻','book4':'第四巻','book1-ch1':'第一章　本書の序を兼ねて'}
for sid,section in by_id.items():
 if sid=='book1-ch1' or not re.fullmatch(r'book1-ch[2-8]',sid): continue
 head=section['heading_segment_ids'][0]
 n=int(head.rsplit('-',1)[1]); subtitle=units[f'aubignac-{n+1:04d}']
 assert subtitle['section_id']==sid and len(subtitle['translation_ja'])<115
 labels[sid]=units[head]['translation_ja']+'　'+subtitle['translation_ja'].rstrip('。')
title=w['metadata']['title_ja']; author=w['metadata']['contributors'][0]['name_ja']
edition='パリ、アントワーヌ・ド・ソマヴィル、1657年初版。Acting Archivesの公開本を底本とし、欠葉・被覆は同年のリヨン市立図書館蔵本で補った。'
coverage='1657年初版の標題紙、出版特許状、本文全4巻36章、欄外原注、巻末3論考、原刊目次を収録。『アイアス』論の一箇所では具体的な手順のみ省き、該当箇所に注記した。'
row=dict(slug=slug,file=rel,title=title,author=author,author_aliases=['François Hédelin, abbé d’Aubignac','Abbé d’Aubignac','François Hédelin','ドービニャック'],
 category='芸術・演劇',tone='theatre',
 summary='舞台の上で、何がもっともらしく見えるのか。17世紀フランスの劇作論が、時間・場所・行為の統一、俳優の出入り、台詞、舞台装置を、古代の悲劇やコルネイユの実例から考える。',
 coverage=coverage,date=today,updated_date=today,translator='ChatGPT',translator_url='https://chatgpt.com/',
 source_reference_labels={'print':'Acting Archives（1657年初版）','lyon-1657':'リヨン市立図書館蔵（1657年初版の別個体）','amsterdam-1715':'Internet Archive（1715年再刊）','lyon-1683':'リヨン市立図書館蔵（1683年刊の比較資料）'},
 public_bibliography=dict(edition=edition,source_rights=[dict(label='原著本文：パブリックドメイン（日本・フランス・米国）',url=w['sources'][0]['work_rights']['evidence_url'])]),
 translation_license='CC0 1.0',required_translation_license='CC0 1.0',
 speech_skip_sections=['front','priv','source-toc','toc-1-head','toc-2-head','toc-3-head','toc-4-head'],speech_skip_units=['aubignac-0009'],
 section_labels=labels,
 reader_notice=[coverage+' 巻末の原刊目次から各章・論考の冒頭へ移動できます。'],
 commit=commit,sha256=sha(raw))
orig=(scratch/'aubignac-cover-generated.png').read_bytes(); assert sha(orig)=='a0fd6fbb2f8c3b11bb46bb758232f93ab7c659ecf34598759bc5b766c8834279'
im=Image.open(BytesIO(orig)); im.load(); assert im.size==(1024,1536) and im.format=='PNG'
buf=BytesIO(); im.convert('RGB').save(buf,'WEBP',quality=91,method=6); webp=buf.getvalue()
with Image.open(BytesIO(webp)) as finalimg: finalimg.load(); assert finalimg.size==im.size and not any(k in finalimg.info for k in ('exif','icc_profile','xmp'))
source_path=f'book-sources/covers/sources/{slug}-original-cover.png'
coverpath=f'books/{slug}/cover.webp'
prompt=(scratch/'cover-prompt.txt').read_text(encoding='utf8').strip()
assert prompt.startswith('Use case: historical-scene.')
cover=dict(slug=slug,path=coverpath,sha256=sha(webp),width=1024,height=1536,
 alt_ja='『演劇実践論』の表紙。絵に描かれた宮殿を背景に、十七世紀の舞台と観客を銅版画風に描く。',
 kind='generated_original',credit='日本人文',rights='CC0 1.0。無償で商用利用・改変・再配布が可能。クレジット表記不要。',
 source_file=source_path,source_url='',source_sha256=sha(orig),source_width=1024,source_height=1536,
 source_type='built_in_imagegen_tool_output',generated_date=today,prompt=prompt,
 derivation='生成PNGの全域を同じ寸法・縦横比のまま、WebP quality=91, method=6で配信用に符号化。切り抜き、反転、改字なし。',
 display_notes_ja=['本書の日本語版のために制作した装画です。初版の装丁ではありません。'],
 display_rights_ja='CC0 1.0',
 verification=dict(source_bytes='saved_from_authorized_tool_output',source_hash='matched',decoded_asset='verified',pixel_review='verified'))
category=dict(slug=slug,title=title,category='芸術・演劇',reason='劇作の題材と三一致、舞台と観客、台詞・役者、舞台装置を具体的な上演例とともに論じる作劇書。')
site_spec_line='| 演劇実践論 | 1657年初版の標題紙・出版特許状、本編全4巻36章、欄外原注、巻末3論考と原刊目次を収録。『アイアス』論の一箇所では具体的な手順だけを省き、該当箇所に訳注を置く。原刊目次39件は対応する章・論考の冒頭へ結ぶ。読み上げは（book1-ch1／aubignac-0010）「第一章」から「本書の序を兼ねて。」（aubignac-0011）、次いで「国を建て、民を導くために、」（aubignac-0012）へ続く。標題紙・出版特許状・本文扉・原刊目次は表示を保ち、発話には含めない。 |'

def serialize(d): return (json.dumps(d,ensure_ascii=False,indent=2)+'\n').encode()
def stage_blob(path,b):
 assert not path.exists(),path
 path.parent.mkdir(parents=True,exist_ok=True)
 with path.open('xb') as f:f.write(b)
args=argparse.ArgumentParser(); args.add_argument('--apply',action='store_true'); config=args.parse_args()
outfiles=[(P/'reader-manifest.json','works',row),(H/'book-sources'/'category-review.json','books',category),(H/'book-sources'/'covers'/'manifest.json','covers',cover)]
inputs=[]
for path,key,add in outfiles:
 b=path.read_bytes(); doc=json.loads(b); assert not any(t['slug']==slug for t in doc[key]),path
 doc[key].append(add); inputs.append((path,b,serialize(doc)))
spec=H/'SITE_SPECIFICATION.md'; spec_bytes=spec.read_bytes(); sep=b'\r\n' if b'\r\n' in spec_bytes else b'\n'
assert site_spec_line.encode() not in spec_bytes
start=spec_bytes.index('| 演劇の革命 |'.encode())+1
at=spec_bytes.index(sep,start)+len(sep)
inputs.append((spec,spec_bytes,spec_bytes[:at]+site_spec_line.encode()+sep+spec_bytes[at:]))
print(slug,commit,sha(raw),'cover',len(orig),sha(orig),len(webp),sha(webp),'labels',labels)
if config.apply:
 for p,b,_ in inputs: assert p.read_bytes()==b
 stage_blob(H/source_path,orig); stage_blob(H/'docs'/coverpath,webp)
 for p,b,new in inputs:
  assert p.read_bytes()==b; p.write_bytes(new)
else:
 stage_blob(scratch/'cover.webp',webp)
 stage_blob(scratch/'humanism-composition-plan.json',serialize({'reader':row,'cover':cover,'category':category,'site_spec':site_spec_line}))