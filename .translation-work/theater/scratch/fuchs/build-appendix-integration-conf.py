from pathlib import Path
import hashlib,json
D=Path(__file__).resolve().parent
manifest=D/'appendix-ready-by-page.json'
assert hashlib.sha256(manifest.read_bytes()).hexdigest()=='61fc80ebbfb11275c649e453f808b8e0adb29111e1029d66ec172cafc37b32e6'
files=json.loads(manifest.read_bytes())
assert len(files)==11 and sum(a[3] for a in files)==246
for f,s,t,n,h in files:
    p=D/f
    r=json.loads(p.read_bytes())
    assert len(r)==n and (r[0][0],r[-1][0])==(s,t) and hashlib.sha256(p.read_bytes()).hexdigest()==h
u=lambda n:f'appendix-p{n:03d}'
at={}
def att(a,b,item):
    for n in range(a,b+1):at.setdefault(u(n),[]).append(item)
att(19,48,dict(voice='quoted_person',name_ja='ロベール・ブリュッセル',name_original='Robert Brussel',evidence_ja='原刊242頁末尾に署名。『フィガロ』1908年8月20日第233号。フランス国立美術史研究所典拠 https://agorha.inha.fr/ark:/54721/c5638a69-5a53-4882-82cf-d86c67da3d8b （1940年没）。'))
att(49,50,dict(voice='unknown',evidence_ja='『L’Art et les artistes』（1908年7月）の転載に筆者署名なし。フックスの意見とは区別。'))
att(51,55,dict(voice='quoted_person',name_ja='ウィリアム・リッター',name_original='William Ritter',evidence_ja='原刊244頁末尾に署名。スイス国立図書館文学文書館典拠 https://www.helveticarchives.ch/detail.aspx?ID=165122 （1955年没）。'))
att(56,62,dict(voice='quoted_person',name_ja='ルネ・プレヴォ',name_original='René Prévôt',evidence_ja='原刊246頁末尾に署名。『Express』第144号、6月23日。バイエルン州立図書館の文学ポータル https://www.literaturportal-bayern.de/magazin/literarische-texte/dichter-und-kuenstler-aus-aller-welt-in-muenchen/rene-prevot-ueber-muenchen-ii （1955年没）。'))
att(109,109,dict(voice='editor',name_ja='ゲオルク・フックス',name_original='Georg Fuchs',evidence_ja='フックス自身が付録で引いた雑誌と対話の書誌。会話の本文は掲載しない。'))
att(110,110,dict(voice='quoted_person',name_ja='ヨハン・ヴォルフガング・フォン・ゲーテ',name_original='Johann Wolfgang von Goethe',evidence_ja='『ファウスト』第一部「書斎」からの引用。1909年版の引用形を保持。'))
att(111,111,dict(voice='quoted_person',name_ja='ヨハン・ヴォルフガング・フォン・ゲーテ',name_original='Johann Wolfgang von Goethe',evidence_ja='『ファウスト』第一部「劇場の前狂言」の一句を改めて引いた引用。1909年版の引用形を保持。'))
exec(compile((D/'appendix-critics-li.py').read_bytes(),'appendix-critics-li.py','exec'))
conf=dict(base_sha256='ec42ac163c16f250a4a704cfc5c960638f72c4575d60f7319b257e2a528d3846',
    files={f:h for f,s,t,n,h in files},language_overrides={u(n):(['fr','de'] if n in (51,62) else ['fr']) for n in range(19,63)} | {u(189):['de','en']},
    attributions=at,
    gaps=[dict(id=u(109),description_ja='原刊256–258頁に再録された『Kunst und Künstler』の共著対話の五つの発言は、著作権保護期間と公開許諾の範囲を考慮して原文・和訳とも掲載しない。出典、見出し、ゲーテからの二つの引用と署名は掲載する。')],
    translator_notes=[
      [u(33),'ロベール・ブリュッセルの記事の題名は原刊どおり『お気に召すまま』。直後の筋・登場人物（セバスチャン、ヴァイオラ、トービーら）は『十二夜』に対応する。フックス自身が本文217頁で挙げる題も『十二夜』。','［訳注］',[239,240]],
      [u(109),'原刊256～258頁所載のマルターシュタイクとヴィルヘルム・フォン・ショルツの共著対話は、公開許諾を確認できない五つの発言の原文・和訳を掲載しない。誌名・見出し、ゲーテからの二つの引用および署名は収録。掲載元の1908年誌面を参照。','［訳注］',[256,258]],
    ],
    comparison_sources=[dict(id='kunst-und-kuenstler-1908',role='comparison',title='Kunst und Künstler, August 1908',languages=['de'],url='https://digi.ub.uni-heidelberg.de/diglit/kk1908/0465',edition='Berlin, 1908', work_rights=dict(status='unknown',note_ja='対話発言の本文を収録しない。出典照合用。'),transcription_rights=dict(status='unknown',note_ja='ハイデルベルク大学図書館の影印へリンクするのみ。'))],
    external_refs=[[u(109)+'-translator-note-body','掲載元の1908年誌面','kunst-und-kuenstler-1908','https://digi.ub.uni-heidelberg.de/diglit/kk1908/0465']],
    scope_ja='1909年版の略標題・標題・献辞・序・目次、第1～9章（原刊1～227頁）、付録（228～290頁と無ノンブルの末葉）、独立した印刷奥付を原刊影印と照合した日本語対訳。本文収録図版17点を掲載し、写真・図面ごとの帰属を示す。付録の新聞・雑誌評は筆者をフックスと区別し、公開許諾の確認できない共著対話の発言五つだけは別記のとおり非掲載。',
    source_work_note_ja='日本・ドイツ・米国で保護期間が満了したフックス（1949年没）の1909年原著本文に適用。付録に再録される他の著者・新聞・雑誌の権利をフックスまたは翻訳者の権利と同一視しない。再録誌面の著者、典拠、非掲載範囲は、帰属・訳注・収録範囲に表示する。図版は各データに個別に記す。',
    source_transcription_note_ja='原文はRobarts Library旧蔵本の1909年原版画像を、底本OCRを補助として対照し転記した。図版の出所・作者・原版位置・権利根拠は画像資料ごとに示す。付録に再録された第三者の原文や原図を、対訳に付したCC0の対象とはしない。')
(D/'fuchs-appendix-integration.json').write_text(json.dumps(conf,ensure_ascii=False,indent=2),encoding='utf8')

