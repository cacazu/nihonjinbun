from pathlib import Path
import re,json,hashlib,subprocess,os
from datetime import datetime,timedelta,timezone
import yaml
from PIL import Image
D=Path(__file__).resolve().parent
N=D.parents[3]
H=Path(__file__).resolve().parents[5]
P=H/'book-sources/translated-yaml'
slug='die-revolution-des-theaters'
work_id='fuchs-revolution-of-the-theatre'
rel='translations/fuchs/fuchs-revolution-of-the-theatre-de-ja.yaml'
git='a52cdee23c7d05244cc4815a6000c47da49a3491'
sha=lambda b:hashlib.sha256(b).hexdigest()
local_date=datetime.now(timezone(timedelta(hours=9))).date().isoformat()
base_url='https://archive.org/details/dierevolutiondes00fuchuoft'
srcbytes=subprocess.check_output(['git','-C',str(N),'show',f'{git}:{rel}'])
assert sha(srcbytes)=='37c377c555a8526d32d10f9adc2f40698822e5538c6963327b87973888d5f302'
B=yaml.safe_load(srcbytes)
summ='劇場は、文学を見せるだけの場所ではない。フックスは1908年のミュンヘン芸術家劇場の試みをもとに、俳優の身体と声、光、舞台と客席の関係から、演劇に固有の芸術を論じる。'
cov='1909年初版の前付と全9章、付録、原注、印刷奥付、舞台・客席・舞台機構を示す原刊図版17点を収録。付録の共著対話の五つの発言は、掲載に必要な権利が確認できないため原文・和訳ともに収録しない。'
sections=['half-title-section','title-page','contents','preface','frontispiece','colophon-section']
units=[u['id'] for u in B['segments'] if re.fullmatch('plate-[0-9]+-editorial',u['id'])]
assert set(sections)<={s['id'] for s in B['sections']} and units
title=B['metadata']['title_ja'];author=B['metadata']['contributors'][0]['name_ja']
assert (title,author)==('演劇の革命','ゲオルク・フックス')
row=dict(slug=slug,file=rel,title=title,author=author,author_aliases=['Georg Fuchs'],category='芸術・演劇',tone='theatre',summary=summ,coverage=cov,date=local_date,updated_date=local_date,translator='ChatGPT',translator_url='https://chatgpt.com/',
 source_reference_labels={'uoft-1909':'Internet Archive（1909年初版）','kunst-und-kuenstler-1908':'ハイデルベルク大学図書館（1908年誌面）'},
 public_bibliography=dict(edition='ミュンヘン、ゲオルク・ミュラー社、1909年初版。トロント大学ロバーツ図書館蔵（Internet Archive）。',
 source_rights=[dict(label='フックスの原文：パブリックドメイン（日本・ドイツ・米国）。第三者の批評は原刊の出典を示し、原刊図版は個別に帰属を記す。',url=base_url)]),
 translation_license='CC0 1.0',required_translation_license='CC0 1.0',speech_skip_sections=sections,speech_skip_units=units,commit=git,sha256=sha(srcbytes))
def decode(p): return json.loads(p.read_bytes())
def store(path, data):
    path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf8',newline='\n')
R=P/'reader-manifest.json'; manifests=decode(R)
assert not any(z['slug']==slug or z.get('file')==rel for z in manifests['works'])
manifests['works'].append(row)
C=H/'book-sources/category-review.json'
cats=decode(C)
assert not any(z['slug']==slug for z in cats['books'])
cats['books'].append(dict(slug=slug,title=title,category='芸術・演劇',reason='俳優の身体と律動、舞台・照明・客席、戯曲と演出、劇場経営を、ミュンヘン芸術家劇場の実作と原刊図版をもとに論じる。'))
A=P/'figure-assets.json'; asset_cfg=decode(A)
assert slug not in asset_cfg['works']
asset_cfg['works'][slug]=[]
coverspath=H/'book-sources/covers/manifest.json'; covers=decode(coverspath)
assert not any(c['slug']==slug for c in covers['covers'])
coverbytes=(D/'cover-fuchs-1909.png').read_bytes()
assert sha(coverbytes)=='b89ed0690952d74a282815b7bc851567820aa663bfd9ae83be51a64eda431ed0'
rights='https://www.mext.go.jp/b_menu/shingi/bunka/gijiroku/021/07051627/011/001.htm'
dst=H/'docs/books'/slug
assert not dst.exists()
cover_source='book-sources/covers/sources/die-revolution-des-theaters-fuchs-1909-n273.jpg'
cover_figure='asset-littmann-munich-view-toward-stage'
ass={a['id']:a for a in B['assets']}; src=ass[cover_figure]
sbytes=subprocess.check_output(['git','-C',str(N),'show',f'{git}:{src["path"]}'])
assert sha(sbytes)==src['sha256']
assert not (H/cover_source).exists()
cover= dict(slug=slug,path=f'books/{slug}/cover-fuchs-1909.png',sha256=sha(coverbytes),width=1200,height=1800,
 alt_ja='ゲオルク・フックス『演劇の革命』。濃い青地に、1909年原刊のミュンヘン芸術家劇場の舞台を客席から見た写真を配した表紙。',
 kind='historical_artwork',credit='Georg Fuchs, Die Revolution des Theaters. München: Georg Müller, 1909, unnumbered plate between pp. 226 and 227. University of Toronto Libraries / Internet Archive. Architecture: Max Littmann. Photographer uncredited.',
 display_credit_ja='ミュンヘン芸術家劇場（設計マックス・リットマン、撮影者表示なし）。1909年初版226–227頁間の図版。トロント大学ロバーツ図書館蔵。',
 rights='1909年に掲載された原刊写真：日本・米国でパブリックドメイン。日本語版表紙の組版：CC0 1.0。',
 display_rights_ja='原刊写真：パブリックドメイン（日本・米国）。組版：CC0 1.0。',
 source_url=base_url+'/page/n273/mode/1up',object_url=base_url,original_image_url=src['source_locations'][0]['url'],rights_source_url=rights,
 source_file=cover_source,source_sha256=sha(sbytes),source_width=src['width'],source_height=src['height'],source_collection='University of Toronto Libraries / Internet Archive',
 derivation='原刊226–227頁間の写真・題字を含む図版全域を同比率で中央に配し、外側に書名、著者名および原刊年を組版した。',
 display_notes_ja=['1909年初版の図版を使った日本語版の表紙です。初版の装丁そのものではありません。'],
 verification=dict(source_hash='matched',decoded_asset='verified',pixel_review='verified'))
covers['covers'].append(cover)
planned=[]
for f in B['figures']:
    a=ass[f['asset_id']]
    raw=subprocess.check_output(['git','-C',str(N),'show',f'{git}:{a["path"]}'])
    assert sha(raw)==a['sha256'] and len(raw)==a['bytes']
    name='source-'+Path(a['path']).name
    u={p['id']:p for p in B['segments']}
    cap=f.get('caption_ja') or '／'.join(u[i]['translation_ja'] for i in f.get('caption_segment_ids',[]))
    alt=f['alt_ja']
    assert cap.strip() and alt.strip()
    loc=next(x['url'] for x in a['source_locations'] if x.get('url'))
    rights_part=a['rights']
    credit=rights_part.get('attribution','').strip()
    # 版面と読み手に必要な帰属だけ。条件の説明・工程は非公開設定に保持。
    status=rights_part['status']
    assert status in ('public_domain','licensed'),(a['id'],status)
    ref=dict(id=f['id'],canonical_figure_id=f['id'],path='figures/'+name,sha256=a['sha256'],width=a['width'],height=a['height'],caption_ja=cap,alt_ja=alt,source_url=loc,credit=credit,source_sha256=a['sha256'],rights_source_url=rights_part.get('evidence_url') or rights_part.get('license_url') or base_url,derivation='確定原稿と同じ原刊画像を、寸法・色・縦横比を変えず配信。')
    if rights_part['status']=='licensed': ref['credit']+=' '+rights_part['license_id']
    asset_cfg['works'][slug].append(ref)
    out=dst/'figures'/name
    assert not out.exists()
    planned.append((out,raw))
assert len({str(p) for p,_ in planned})==17
for out,raw in planned:
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_bytes(raw)
(dst/'cover-fuchs-1909.png').write_bytes(coverbytes)
(H/cover_source).write_bytes(sbytes)
for p,d in [(R,manifests),(C,cats),(A,asset_cfg),(coverspath,covers)]:store(p,d)
spec=H/'SITE_SPECIFICATION.md'
content=spec.read_bytes()
linesep='\r\n' if b'\r\n' in content else '\n'
line='| 演劇の革命 | 1909年初版の前付・全9章、原注、付録と印刷奥付、原刊図版17点を収録。付録の共著対話5発言は権利上の理由により原文・訳文ともに収録せず、原刊誌面へのリンクを設ける。読み上げは「I. 文化の問題としての演劇」（chapter-01／chapter-01-heading）から始まり、「なぜ劇場なのか。」（chapter-01-p001）へ続く。前付・図版注・印刷奥付は表示を保ち、読み上げから除く。原刊目次11項目を各対応先に結ぶ。 |'
assert line.encode() not in content
idx=content.index('| 戯曲の技法 |'.encode())+1
at=content.index(linesep.encode(),idx)+len(linesep)
spec.write_bytes(content[:at]+(line+linesep).encode()+content[at:])
print(slug,len(asset_cfg['works'][slug]),len(units),local_date,sha(coverbytes))

