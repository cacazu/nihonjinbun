from pathlib import Path
from datetime import date,timedelta
from hashlib import sha256
from PIL import Image
import yaml,json,sys,re
base=Path(__file__).resolve().parents[1]
root=base/'drafts'/'clark'; work=base/'clark-gregory'; pg=work/'source-plate-png'
p=next(root.glob('*.yaml')); b=p.read_bytes()
assert sha256(b).hexdigest()=='599f19ce8b7d6289835e2797addc9707b0d06cd760f8fa6c96ac7b3969298502'
data=yaml.safe_load(b)
seg={s['id']:s for s in data['segments']}
assets={a['id']:a for a in data['assets']}
fg={Path(assets[f['asset_id']]['path']).name:f for f in data['figures']}
ea='https://archive.org/details/cu31924027169030'
ia='https://archive.org/details/liarsoriginalcom1909jone'
hathi='https://catalog.hathitrust.org/Record/000322705'
arts='https://www.bunka.go.jp/seisaku/chosakuken/hokaisei/kantaiheiyo_chosakuken/1411890.html'
nd='https://kokkai.ndl.go.jp/simple/detail?minId=114505077X01319990611&spkNum=26'
mext='https://www.mext.go.jp/b_menu/shingi/bunka/gijiroku/021/07051627/011/001.htm'
uscirc='https://www.copyright.gov/circs/circ15a.pdf'
laws='https://laws.e-gov.go.jp/law/345AC0000000048'
newberry='https://archives.newberry.org/repositories/2/top_containers/31205'
poetry='https://www.poetryfoundation.org/poetrymagazine/issue/70366/october-1916'
unm='https://artmuseum.unm.edu/raymond-jonson-web-portal/chicago/'
judges='https://archives.libraries.london.ac.uk/resources/MS410.pdf'
nypl='https://old-digitalcollections.nypl.org/items/510d47e3-5e0a-a3d9-e040-e00a18064a99'
bibliog='https://upload.wikimedia.org/wikipedia/commons/5/51/The_development_of_scenic_art_and_stage_machinery%3B_a_list_of_references_in_the_New_York_public_library_%28IA_developmentofsce00newy%29.pdf'
index1914='https://usmodernist.org/AMAR/AMAR-1914-0311.pdf'
light_phot='https://www.cultura.gob.es/mtraje/en/visita/visita-virtual/mariano-fortuny.html'
deadline=date(2015,12,31)+timedelta(days=3794)
assert deadline==date(2026,5,21),deadline
photo_note='1920年ボストン刊の同一カットを原冊で確認。写真自体は米国の刊行後最長95年、日本の旧写真保護でも満了。ただし写真と写っている舞台装置・衣裳の著作権は別。写真に現れ、同じ米国刊で提供者の帰属とともに公表された当時の姿だけを収録。他の写真・劇の本文・図案の再利用許諾を意味せず、翻訳のCC0外。'
photo_c=[(tag,pgno,subplot,credit,alt,sources,subj) for tag,pgno,subplot,credit,alt,sources,subj in [
 ('ill01.png',8,None,'舞台装置：サム・ヒューム（作者提供）。撮影者の表示なし。','何枚もの垂れ幕が奥へ重なり、階段の先に椅子が置かれている。左に小さな人影が立つ。',['https://berkhistory.org/wp-content/uploads/2022/02/1999_winter_newsletter.pdf','https://www.aaa.si.edu/collections/center-creative-studies-records-5662/historical-note'],'サム・ヒューム（1962年没）自身が図版を提供したと当時の原刊に明記。舞台装置の1920年までの米国での公表を確認。'),
 ('ill02.png',27,None,'シカゴ・リトル・シアター。装置：レイモンド・ジョンソン。モーリス・ブラウン提供。撮影者の表示なし。','黒地に細長く描かれた樹木の間で、人物が両腕を大きく広げ、右の人物へ手を伸ばす。',[newberry,poetry,'https://americanart.si.edu/artist/raymond-jonson-2509'],'レイモンド・ジョンソン（米国、1982年没）の舞台装置をNewberryの資料目録が確認。1916年『Poetry』にも同上演の舞台写真4点が米国で公表され、本カットは少なくとも1920年刊で目視確認。画家の後年作品は対象外。'),
 ('ill03.png',39,None,'シカゴ・リトル・シアター。モーリス・ブラウン提供。撮影者の表示なし。','岩壁を思わせる暗い舞台。奥の明るい割れ目を背に、うなだれた人々が地面の人物を取り囲む。',[unm,'https://archives.newberry.org/repositories/2/archival_objects/60542'],'同劇場の舞台設計図はジョンソンの1914年作としてニューメキシコ大学美術館所蔵。Clarkは撮影地・撮影者・装置作者を明記しないので、描写そのもの以上に特定しない。実演の服装や背景を切り出して再配布しない。'),
 ('ill04.png',45,None,'ネイバーフッド・プレイハウス提供。撮影：ホワイト（原刊表記）。','描かれた木立と山を背に、椅子に座る人を囲んで六人ほどが舞台に散らばる。',[nypl],'NYPLに別会場・同題のWhite Studio撮影資料があるがClarkと同一カットとしない。採用画像は、印刷版でクレジットが明示されたClark口径の1920時点の同一写真。ショーの戯曲本文を写真として複製するものではない。'),
 ('ill05.png',73,None,'ワシントン・スクエア・プレイヤーズ提供。撮影者・装置作者の表示なし。','ひだを寄せた天井と壁の布で囲んだ客間。椅子や小卓、中央の扉が並ぶ。',['https://www.ibdb.com/broadway-production/whims-8218','https://archive.org/details/producinginlittl00stra'],'同劇団のニューヨークでの1915年上演の装置。別演目『Overtones』のリー・サイモンソン等への帰属を転用しない。'),
 ('ill06.png',101,None,'ウェスタン・リザーヴ女子大学の上演。アイダ・トリート提供。撮影者の表示なし。','舞台の全面に暗い幕を張り、白い衣の人物が、前にいる小柄な相手へ手を伸ばしている。',[],'原刊キャプションが簡素な垂れ幕によるホリゾント効果として示す。無地の幕・数段の階段と当時の演技衣裳を写す。'),
 ('ill07.png',105,'upper','タフツ大学の舞台。L・R・ルイス提供。撮影者の表示なし。','梁、梯子、上手側の保管場所が見える舞台裏。空いた床に窓から光が入る。',[],'舞台裏設備と作業空間の写真。装置等の独立作品を主題にしていない。'),
 ('ill07a.png',105,'lower','タフツ大学の舞台。L・R・ルイス提供。撮影者の表示なし。','舞台裏の反対側を見た写真。階段、梁、収納場所が写る。',[],'舞台裏設備と作業空間の写真。装置等の独立作品を主題にしていない。'),
 ('ill08.png',111,None,'タフツ大学の上演。L・R・ルイス提供。撮影者の表示なし。','壁が三方を囲む箱型装置。奥に出入口があり、椅子を置いた室内に人物が二人立つ。',[],'一般的な箱型セットの作例として刊行。背後の扉・壁面装飾は独立した現代作品として扱わない。'),
 ('ill09.png',123,'upper','イリノイ州立カレッジの上演。ロリン・H・タナー提供。撮影者の表示なし。','野外の石造風装置の前で、左を向いた人物が両腕を上げている。',[],'古代ギリシャ劇の米国上演を撮った舞台写真。元公開は上下2カット一組。'),
 ('ill09a.png',123,'lower','イリノイ州立カレッジの上演。ロリン・H・タナー提供。撮影者の表示なし。','屋外の装置と中央の祭壇。左右に白い衣裳の合唱隊が並ぶ。',[],'古代ギリシャ劇の米国上演を撮った舞台写真。元公開は上下2カット一組。'),
 ('ill10.png',141,'upper','ノースダコタ大学の舞台。フレデリック・H・コッホ提供。撮影者の表示なし。','客席の最前部の向こうに、中央の扉と左右のレリーフ状装飾が見える。舞台上に人がいる。',[],'ノースダコタ大学の舞台・当時の米国上演写真。レリーフ部分の独立再配布はしない。'),
 ('ill10a.png',141,'lower','ノースダコタ大学の舞台。フレデリック・H・コッホ提供。撮影者の表示なし。','中央の扉を前に、左の人物と右の二人が向かい合う。右手前に箱状の台がある。',[],'ノースダコタ大学の舞台・当時の米国上演写真。レリーフ部分の独立再配布はしない。'),
]]
pageby={'ill01.png':None,'ill02.png':'8','ill03.png':'18','ill04.png':'22','ill05.png':'48','ill06.png':'74','ill07.png':'76','ill07a.png':'76','ill08.png':'80','ill09.png':'90','ill09a.png':'90','ill10.png':'106','ill10a.png':'106'}
def write_asset(a,f,source,rights,alt=None):
 body=source.read_bytes(); h=sha256(body).hexdigest()
 with Image.open(source) as im:
  width,height=im.size;assert im.format=='PNG';im.verify()
 file=root/a['path']; file.parent.mkdir(parents=True,exist_ok=True)
 if file.exists():assert file.read_bytes()==body
 else:file.write_bytes(body)
 a.update(status='available',bytes=len(body),sha256=h,width=width,height=height,rights=rights)
 if alt is not None:f['alt_ja']=alt
 return h
facts=[]
# Photos are named by physical scene group, not the filenames which PG swapped.
for name,leaf,subplot,credit,alt,sources,subj in photo_c:
 f=fg[name];a=assets[f['asset_id']]
 true_pg_name=Path(a['source_locations'][0]['url']).name
 pdfurl=f'{ea}/page/n{leaf-1}/mode/1up'
 notes=photo_note+' '+subj
 if name in {'ill01.png','ill02.png','ill03.png','ill04.png','ill05.png','ill06.png','ill09.png','ill09a.png','ill10.png','ill10a.png'}:
  notes+=' 刊本に公表された装置等の姿について、米国本国を前提とする短期保護と戦時加算を最大側で見ても1920年刊分は2026年5月までに満了。'
 if name=='ill06.png':
  a['source_locations'][0].pop('printed_page',None)
 newloc=dict(source_id='clark-1920-cornell',precision='page',pdf_page=leaf,url=pdfurl)
 a['source_locations'].append(newloc)
 h=write_asset(a,f,pg/true_pg_name,dict(status='public_domain',jurisdiction='JP, US（本書の掲載画面）',attribution=credit,evidence_url=pdfurl,note_ja=notes),alt)
 f['description_ja']=credit
 facts.append(dict(asset_id=a['id'],file=Path(a['path']).name,source_png=true_pg_name,sha256=h,original_facing_page=pageby[name],before_1923_evidence_url=pdfurl,pdf_1920_leaf=leaf,subplot=subplot,credit_ja=credit,additional_evidence=sources,what_is_depicted_and_rights=subj,old_photo_jp_legal_bases=[nd,mext],reproduced_subject_maximum_basis=[laws,arts,uscirc],photo_or_graphic='photo'))
assert len(facts)==13 and len({x['sha256'] for x in facts})==13
f=fg['p005.png'];a=assets[f['asset_id']]
h=write_asset(a,f,pg/'p005.png',dict(status='public_domain',jurisdiction='JP, US',attribution='Barrett H. Clark; Little, Brown, and Company（1923年ボストン刊の標題紙）',evidence_url=hathi,note_ja='刊本の標題紙の活字組みと刊行時の版元の印。印は少なくとも1920年の先行ボストン刊にも同一のものが印刷済み。1923年版の標題紙としてのみ掲示し、現在の発行者や推薦と混同しない。'), '上から英語書名、著者名、新版・改訂版、版元の印、ボストンと1923年の刊記がある標題紙。')
a['source_locations'].append(dict(source_id='clark-1920-cornell',precision='page',pdf_page=9,url=f'{ea}/page/n8/mode/1up'))
f['caption_ja']='1923年改訂版の標題紙'
facts.append(dict(asset_id=a['id'],file='p005.png',sha256=h,original_facing_page=None,before_1923_evidence_url=f'{ea}/page/n8/mode/1up',pdf_1920_leaf=9,what_is_depicted_and_rights='版元印のみ1920年刷と同じ。刊年版記は1923年版を使用。',photo_or_graphic='title_page'))
raw=Path(r'[local-path]')
refs={v['filename']:v for v in json.loads((raw/'inventory-reviewed-42.json').read_text(encoding='utf-8'))}
resolved={
 'p46.png':('『嘘つきたち』第4幕の配置図。', 'Jones, The Liars, Samuel French (1909), Act IV: plate facing printed p. 129; as redrawn in Clark, p. 46.', f'{ia}/page/n137/mode/1up', '1909年サミュエル・フレンチ特別版の第4幕冒頭129頁の向かいの無番号挿図に現物があり、同版では図の作者・撮影者には個別の実名なし。ジョーンズは本の劇本文著作者（1929年没）。原図の無名刊行が明確で、別人の表示・実名公表や登録で期間を伸ばす根拠は見つからない。旧法の無名発行起算でも、仮に死後起算を同書の記名著者に適用しても日米の期間は満了。クラーク版は場位置の必要最小限な描き直しで、原図とは区別。',dict(source_id='jones-liars-1909',precision='page',pdf_page=138,url=f'{ia}/page/n137/mode/1up')),
 'p49a.png':('『嘘つきたち』第3幕の客間の配置図。', 'Jones, The Liars, Samuel French (1909), Act III: plate facing printed p. 85; as redrawn in Clark, p. 49.', f'{ia}/page/n91/mode/1up', '1909年サミュエル・フレンチ特別版の第3幕冒頭85頁の向かいの無番号挿図に現物があり、同版では図の作者・撮影者には個別の実名なし。ジョーンズは劇本文著作者（1929年没）。旧法の無名発行起算と記名著者の死後起算のいずれでも日米の期間満了。Clarkでは「Curtain」等の表記があるため、先行版の図版と混同しない。',dict(source_id='jones-liars-1909',precision='page',pdf_page=92,url=f'{ia}/page/n91/mode/1up')),
 'p90.png':('『月の昇るころ』の舞台上の胸壁、樽、照明と幕を示す略図。', 'Barrett H. Clark, How to Produce Amateur Plays, p. 90; Irish Players production of Lady Gregory’s The Rising of the Moon.', f'{ea}/page/n121/mode/1up','クラークはアイリッシュ・プレイヤーズの上演配置を読者に「rough」と明記して要約する。引用・借用の表記がなく、図は胸壁、樽、照明、衝立、幕の文字・影で事実と配置を単純化したもので、舞台の創作装画をそのまま描いたものではない。1920年先行刷と1923年電子版に同図。クラークの解説図として示すが、実際の作画者は断定しない。',dict(source_id='clark-1920-cornell',precision='page',printed_page='90',pdf_page=122,url=f'{ea}/page/n121/mode/1up')),
 'p101.png':('『遠くの姫君』の上演に使える簡略な配置図。テーブル、望遠鏡、植え込み、出入口の間隔を示す。', 'Barrett H. Clark, How to Produce Amateur Plays, p. 101; alternative setting for Hermann Sudermann’s The Far-away Princess.', f'{ea}/page/n134/mode/1up','ニューヨーク1909年版『Roses』のグレース・フランク英訳にある舞台指示との比較。原著者が求める写実装置と別の一般的な簡略配置をクラークが説明する図で、外部資料の転載明記・署名や固有の劇場名なし。具体的な形・物の位置の記録として使用し、グレース・フランクの作図と断定しない。1920年先行刷と1923年電子版に同図。',dict(source_id='clark-1920-cornell',precision='page',printed_page='101',pdf_page=135,url=f'{ea}/page/n134/mode/1up')),
}
for name,row in resolved.items():
 alt,credit,evidence,notes,loc=row
 f=fg[name];a=assets[f['asset_id']]
 h=write_asset(a,f,raw/name,dict(status='public_domain',jurisdiction='JP, US',attribution=credit,evidence_url=evidence,note_ja=notes),alt)
 assert h==refs[name]['sha256']
 a['source_locations'].append(loc)
 f['description_ja']=notes
f=fg['p87.png'];head=assets[f['asset_id']]
head['rights'].update(attribution='The Architectural Review（媒体・発行地の最有力候補：ボストン版、1913年11月。J.E.O. Pridmore掲載記事。作図者未確認）。Clark p.87.',note_ja='同名誌区別：同時代のNYPL書誌#2085と1914年刊The American Architect索引が1913年11月ボストン版のPridmore論考を確認、NYPLはFortunyの反射絹幕の図を特記。記事紙面が未確保のため同一図と断定せず、日本での利用条件は保留。',evidence_url=bibliog)
f['description_ja']='1920・1921年先行刷の同図に出典「The Architectural Review」。1913年11月ボストン版掲載記事が最有力だが、原掲載の現物照合までは画像を配布しない。'
# Restore placement of the plates explicitly displaced by Project Gutenberg.
def move_segments(ids,before,sec,page):
 moving=[seg[x] for x in ids]
 for item in moving:
  item['section_id']=sec
  old=item['source_locations'][0]
  if old.get('printed_page')!=page:
   old.pop('printed_page',None)
  item['source_locations'].append(dict(source_id='clark-1920-cornell',precision='page',printed_page=page,pdf_page={'74':101,'76':105,'90':123,'106':141}[page],url=f'{ea}/page/n{ {"74":100,"76":104,"90":122,"106":140}[page] }/mode/1up'))
  data['segments'].remove(item)
 idx=data['segments'].index(seg[before]); data['segments'][idx:idx]=moving
move_segments(['chapter-05-figure-text-01','chapter-05-figure-text-02'],'chapter-06-p006','chapter-06','74')
move_segments(['chapter-06-figure-text-01','chapter-06-figure-text-02'],'chapter-07-p002','chapter-07','76')
move_segments(['chapter-10-s011','chapter-10-s012'],'chapter-09-heading','chapter-08','90')
move_segments(['chapter-09-s041','chapter-09-s042'],'chapter-09-s037','chapter-09','106')
# The caption, including its provision credit, follows the complete illustration.
caps={'ill01.png':['frontispiece-caption'],'ill02.png':['plate-8-p01','plate-8-p02','plate-8-p03'],'ill03.png':['plate-18-p01','plate-18-p02'],'ill04.png':['plate-22-p01','plate-22-p02'],'ill05.png':['plate-48-p01','plate-48-p02'],'ill06.png':['chapter-05-figure-text-01','chapter-05-figure-text-02'],'ill07a.png':['chapter-06-figure-text-01','chapter-06-figure-text-02'],'ill08.png':['chapter-07-caption-01','chapter-07-caption-02'],'ill09a.png':['chapter-10-s011','chapter-10-s012'],'ill10a.png':['chapter-09-s041','chapter-09-s042']}
assert all(x in seg for ids in caps.values() for x in ids)
for name,ids in caps.items():
 fg[name]['caption_segment_ids']=ids
 for identity in ids: seg[identity]['kind']='figure_text'
for first,title in [('ill07.png','タフツ大学の舞台（上）'),('ill09.png','『エレクトラ』上演（上）'),('ill10.png','ノースダコタ大学の舞台（上）')]:
 fg[first]['caption_ja']=title
# Preserve whole original plate sequence, including the paired panels.
fig_order={'ill07.png':'ill07a.png','ill09.png':'ill09a.png','ill10.png':'ill10a.png'}
for a1,a2 in fig_order.items():
 assert data['figures'].index(fg[a1])+1==data['figures'].index(fg[a2])
 doc_after={x['id']:i for i,x in enumerate(data['segments'])}
data['figures'].sort(key=lambda f:doc_after[f['placement']['anchor_id']])
pd=lambda note:dict(status='public_domain',jurisdiction='JP, US',note_ja=note)
undef=dict(status='unknown')
data['sources'].extend([
 dict(id='clark-1920-cornell',role='comparison',title='How to produce amateur plays; a practical manual',languages=['en'],url=ea,edition='Little, Brown, and Company（ボストン）、1920年刷。コーネル大学図書館所蔵。',work_rights=pd('当時のクラーク本文と舞台写真の資料。外部からの引用は別個に判断。'),transcription_rights=undef,description_ja='扉に1920、刊記1917と印刷。原刊装置写真13カットと図版の前後関係を1923年の電子版と全件照合。'),
 dict(id='clark-1923-hathi',role='comparison',title='How to produce amateur plays; a practical manual',languages=['en'],url=hathi,edition='Little, Brown, and Company（ボストン）、1923年改訂版。',work_rights=pd('クラーク本人の本文の範囲。'),transcription_rights=undef,description_ja='HathiTrust API 000322705、LC 23001124、3所蔵のFull view記載を確認。現環境で同版画像の読取は未確認のため、同版書誌の確認に限る。'),
 dict(id='jones-liars-1909',role='comparison',title='The Liars: An Original Comedy in Four Acts',languages=['en'],url=ia,edition='Samuel French（New York and London）、1909年特別版。',work_rights=pd('戯曲ヘンリー・アーサー・ジョーンズ（1929没）の原文。第3・第4幕の挿図は1909刊紙面の挿図に個別作画名の表示なし、期間計算とクラークの引用元は図版情報で別記。'),transcription_rights=undef,description_ja='第3幕85頁、第4幕129頁の向かいに無番号の原図。クラークによる描き直しと比較。'),
 dict(id='carter-drama-league-1915',role='comparison',title='Plays for Amateurs: A Selected List of Plays for the Use of Schools, Colleges, and Dramatic Clubs',languages=['en'], url='https://archive.org/details/playsforamateur00clapgoog',edition='Drama League of America（シカゴ）、1915年。3～4頁にAllen J. Carterの論考。',work_rights=pd('同論考は1915年シカゴ刊。現物の署名 Allen J. Carter を採り、異綴りとの同一性を権利判断の前提にしない。米国原発表の期間上限と日本の短期保護・戦時加算を考慮しても満了。'),transcription_rights=undef,description_ja='クラークの付録Iと照合した出所。付録本文は歴史資料で現行法解説ではない。'),
])
dcon=data['metadata']['contributors']
dcon.append(dict(id='allen-j-carter',name_ja='アレン・J・カーター',name_original='Allen J. Carter',roles=['contributor']))
dcon.append(dict(id='grace-griswold',name_ja='グレイス・グリズウォルド',name_original='Grace Griswold',roles=['contributor']))
for s in data['segments']:
 for a in s.get('attributions',[]):
  if a.get('name_original')=='Allen J. Carter':
   a.update(contributor_id='allen-j-carter',name_ja='アレン・J・カーター',evidence_ja='Drama League of America（シカゴ）、1915年、原冊3～4頁に署名あり。クラークの引用小論。')
   s['source_locations'].append(dict(source_id='carter-drama-league-1915',precision='page',printed_page='3',printed_page_end='4',url='https://archive.org/details/playsforamateur00clapgoog'))
  if a.get('name_original')=='Grace Griswold':
   a.update(contributor_id='grace-griswold',name_ja='グレイス・グリズウォルド',evidence_ja='付録II扉に論考題・著者明記。クラークによる抜粋の範囲。')
notes=data['metadata']['reader_notes_ja']
notes.append('付録Iはアレン・J・カーター（1915年、米国ドラマ・リーグ刊）、付録IIはグレイス・グリズウォルド（1927年没）の論考からの抜粋です。クラークによる紹介・注は別に示します。')
notes.append('舞台写真13カットは1920年の先行ボストン刊で確認しました。図版の掲載順は比較した先行刊の紙面と1923年版の図版一覧に照らして整え、元の写真提供・撮影のクレジットを残しています。')
hold=[f['id']]
for gap in data['scope']['known_gaps']:
 if gap.get('figure_ids'):
  gap['figure_ids']=['import-figure-p87'];gap['description_ja']='照明図（87頁、Architectural Reviewから転載）は、原出典の最有力候補を特定したが紙面・作画者未確認のため画像の再配布を保留。原刊の位置と判読した図中文字は保持。'
data['provenance']['photo_plate_collation']=dict(print_1920_url=ea,hathi_1923_api='https://catalog.hathitrust.org/api/volumes/brief/recordnumber/000322705.json',authority_links=[nd,mext,arts,uscirc],plates=10,photo_crops=13,title_pages=1,comparison='モノクロ資料の内容・構図・被写体を全13切り出しで照合。1920年冊子の同じ写真の紙面位置を記録。転置の図版2組と紙面箇所を修正。実際の配布画像は固定PGの1923年底本画像を用い、他のコレクション写真を転用しない。')
data['provenance']['diagram_collation']['available']=41
data['provenance']['diagram_collation']['held']=1
data['provenance']['appendix_contributors']=dict(carter='https://archive.org/details/playsforamateur00clapgoog',griswold_obit='https://www.seekingmyroots.com/members/files/G002656.pdf',notes='Carterは原署名の綴りを維持。Griswoldの原記事初出誌は未同定、現1923年底本の抜粋範囲が標準。')
class Dumper(yaml.SafeDumper):
 def ignore_aliases(self,d):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
def scalar(dr,s):return dr.represent_scalar('tag:yaml.org,2002:str', s,style='|' if '\n' in s and not any(l.endswith(' ') for l in s.splitlines()) else '"')
Dumper.add_representer(str,scalar)
rv=yaml.dump(data,Dumper=Dumper,allow_unicode=True,sort_keys=False,width=168).encode('utf-8')
assert yaml.safe_load(rv)==data
sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')))
from translation_yaml import validate_document
errors=validate_document(data,root)
if errors:raise ValueError('\n'.join(errors))
counts={k:sum(a['status']==k for a in data['assets']) for k in ['available','planned']}
assert counts==dict(available=55,planned=1),counts
assert sha256(p.read_bytes()).hexdigest()==sha256(b).hexdigest()
tp=p.with_suffix('.yaml.new');tp.write_bytes(rv);tp.replace(p)
out=work/'clark-photo-plate-rights-and-diagram-audit.json'
out.write_text(json.dumps(dict(photo_plates=facts,resolved_diagrams={n:{'attribution':v[1],'url':v[2],'note_ja':v[3]} for n,v in resolved.items()},p87_hold=dict(candidate='J.E.O. Pridmore, The mechanical development of the modern German stage, Boston Architectural Review v.2 [old v.19], Nov.1913 pp.263–268',bibliographic=[bibliog,index1914,'https://ci.nii.ac.jp/ncid/AA00545313'],authors_death='https://northdusablelsd.org/Archive/pdf/2022-10-30-IDOT-FINAL-record-copy-HPI/NLSD%20Section%20106%20Final%20HPI%20Report.pdf',alternative_not_the_same='https://patents.google.com/patent/US698924A/en',original_issue_visual_comparison=False),status=counts,hathi_api=data['provenance']['photo_plate_collation']['hathi_1923_api'],notes='写真館の権利表示は写真館の独立媒体に関するもので、1920年の米国刊行原冊の写真と取り違えず、他装置・他媒体への権利表示に一般化しない。古い資料の人物は当時の公開舞台写真として掲載。'),ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print('assets',counts,'captions',sum(len(v) for v in caps.values()),'segments',len(data['segments']),'sha256',sha256(p.read_bytes()).hexdigest())

