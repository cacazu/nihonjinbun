
from pathlib import Path
from hashlib import sha256
import re,sys,json
w=Path(__file__).resolve().parent
rest=(w/'restore-baker-rights-review.py').read_text(encoding='utf8')
pre=rest[:rest.index('a8=[]')].replace("52ec3bc4b6f11e79480bb738dce48d17ad0c486d50af9d999792d14b26d67a0c","28af399690863794b1ac118fa4dad7dc5b66ee3a6d22a72f79be6d469bffd6fa")
exec(pre)
rt=(w/'apply-baker-original-language-reviews.py').read_text(encoding='utf8')
exec(rt[rt.index('def add_source('):rt.index('du,ds=')])
hfile='review-baker-c06-hauptmann-chains-rights.json'
x,xh=check_file(hfile,'e0df2ec0fabe849c372eb21ed5a658e125878d38a01d24a6130f938842be1ca8')
u=x['hauptmann'];c=x['chains'];au='hauptmann-einsame-menschen-1894-de'
add_source(au,'Einsame Menschen',u['original_edition'],u['physical_scan'],'de','原著者1946年没、1919年本に掲げる英訳と分け、本人のドイツ語本文に基づく。',h=u['death_authority'])
for z in u['units']:
 t=replace_lang(z['id'],z['source_de'],z['translation_ja'],'de',dict(source_id=au,precision='page',printed_page='81',url=u['physical_scan']),'ゲルハルト・ハウプトマン',u['new_edition_note_ja'])
 t['source_locations'].append(booksrc(164))
ednote(u['ids'][0],'dt-c06-hauptmann-de-editorial',u['new_edition_note_ja']+'原文の「八日間」は一週間ほどの意。')
d['provenance']['direct_originals_after_baker_citations']['Hauptmann']=dict(input_sha256=xh,units=5,source_id=au,variant=u['edition_note_ja'])
# The British play has a longer protected period. Stage the critical excerpt,
# not the whole scene, and keep the original index link at its final excerpt.
cid=c['ids']; first,last=cid[0],cid[-1]
assert len(cid)==24 and last=='dt-c06-chains-end-24'
q0=by[first];qn=by[last]
els=[by[i] for i in cid]
use_sunday=next(z for z in els if z['source_text'] and 'Sunday' in z['source_text'])
small=re.search(r'(?:it.s|it is) Sunday[.!]?',use_sunday['source_text'],re.I)
assert small
ex1=small.group()
ex2='Count your blessings'
assert ex2 in qn['source_text']
main='〔編注：エリザベス・ベイカー『鎖』第3幕末。ベイカー原刊224～225頁。ロンドン1911年刊63～64頁。比較に必要な短句を示す。チャーリーとリリーが帰った後、家族は重い空気を変えようとする。マギーの陽気な曲を母親が「今日は日曜ですよ」とたしなめ、シビルが代わって賛美歌「恵みを数えよ」を弾く。満ち足りない人たちの合唱が、次の段落でベイカーの言う皮肉を生む。収録したのは要旨であり、上演台本の訳ではない。〕'
q0['source_text']=ex1
q0['translation_ja']=main
q0['source_locations']+= [booksrc(224),dict(source_id='baker-elizabeth-chains-1911',precision='page',printed_page='63',printed_page_end='64',url=c['source_pages_63_64'][0])]
q0['translation_status']='partial';q0.pop('annotations',None);q0.pop('attributions',None)
q0['issues']=[dict(kind='source_untranscribed',status='resolved',message_ja='1911年の英国刊戯曲から、ベイカーの批評に要る短い発言のみ。英国と米国の同時初出を確認できず、本文全体は転載しない。比較の主従と出典を維持。')]
q0['attributions']=[dict(voice='quoted_person',name_ja='エリザベス・ベイカー',name_original='Elizabeth Baker',source_span=span(q0['source_text'],ex1),translation_span=span(q0['translation_ja'],'今日は日曜ですよ'),evidence_ja='ベイカー原刊224–225頁で採録した比較要点。')]
qn['source_text']=ex2+'[55]'
qn['translation_ja']='「恵みを数えよ」〔一同が歌う賛美歌の折り返しの短句。原劇とベイカー採録とで第1行に異同があり、全歌詞は掲げない。〕［55］'
qn['kind']='paragraph';qn['translation_status']='partial';qn.pop('attributions',None);qn.pop('annotations',None)
qn['issues']=[dict(kind='source_untranscribed',status='resolved',message_ja='賛美歌の名称に当たる短句のみ（ジョンソン・オートマン・ジュニア作詞、1897年）。英語歌詞の複数版を合成しない。')]
qn['source_locations'].append(booksrc(225))
for ref0 in ref_index[last]:
 if ref0.get('source_span'):ref0['source_span']=span(qn['source_text'],'[55]')
 if ref0.get('translation_span'):ref0['translation_span']=span(qn['translation_ja'],'［55］')
drop=set(cid[1:-1])
assert not any(v['to'].get('id') in drop or v['from']['segment_id'] in drop for v in d['references'])
d['segments']=[z for z in d['segments'] if z['id'] not in drop]
for g in d['groups']:g['members']=[z for z in g['members'] if z['segment_id'] not in drop]
d['scope']['known_gaps'].append(dict(source_id=sid,segment_ids=[first,last],description_ja='エリザベス・ベイカー『鎖』第3幕。同著者は1962年没、英国初刊1911年として処理。ベイカーの論旨に必要な短句と出典・解説は収め、戯曲全訳・歌詞全段は掲げない。'))
# The two English stage lines relevant to the comparison, not the entire
# acting edition. The opening/closing events and the references remain.
mids=[f'dt-c06-madame-sans-gene-{n:02}' for n in range(1,12)]
m0,m6,m10,m11=[by[i] for i in (mids[0],mids[5],mids[9],mids[10])]
use1="It's the Tuileries and the King they're after."
use2="I shan't forget this 10th of August in a hurry."
assert use1 in m6['source_text'] and use2 in m10['source_text']
for v in (m0,m6,m10,m11):
 v.pop('attributions',None);v.pop('annotations',None)
 v['issues']=[dict(kind='source_untranscribed',status='resolved',message_ja='サルドゥとモロー『マダム・サン＝ジェーヌ』序幕第1場の旧英語舞台版。比較に必要な該当表現の短い引用のみ。英語舞台版の訳者はメルツァーの可能性が高いが同一刷の明示はない。')]
 v['translation_status']='partial';v['source_locations'].append(booksrc(163))
m0['source_text']=None
m0['translation_ja']='〔編注：サルドゥ、モロー『マダム・サン＝ジェーヌ』序幕第1場。開幕に角笛と砲声が響き、街の人々が通りまで戦いが来ないかと語り合う。ベイカー原刊163頁。台詞が事件の場所と日付を知らせる以下の短句を採録。〕'
m6['source_text']=use1;m6['translation_ja']='ジェニー「目当てはテュイルリー宮殿と国王よ。」'
m10['source_text']=use2;m10['translation_ja']='ジュリー「この八月十日のことは、そう簡単には忘れないでしょうね。」'
for v in (m6,m10):
 author_spans(v,'ヴィクトリアン・サルドゥ、エミール・モロー；サミュエル・フレンチ社の英語上演版','1919年ベイカー原刊163頁、比較に必要な短句。英語版はC・H・メルツァーと推定。')
m11['source_text']=None
m11['translation_ja']='〔編注：負傷兵が運び込まれ、人々が薬屋の方へ集まる。舞台上に現れる戦闘の影響が、台詞の説明を具体的にする。〕［4］'
for r in ref_index[m11['id']]:
 if r.get('source_span'):r.pop('source_span')
 if r.get('translation_span'):r['translation_span']=span(m11['translation_ja'],'［4］')
omit=set(mids)-{v['id'] for v in (m0,m6,m10,m11)}
assert not any(z['to'].get('id') in omit or z['from']['segment_id'] in omit for z in d['references'])
d['segments']=[z for z in d['segments'] if z['id'] not in omit]
for g in d['groups']: g['members']=[v for v in g['members'] if v['segment_id'] not in omit]
d['scope']['known_gaps'].append(dict(source_id=sid,segment_ids=[v['id'] for v in (m0,m6,m10,m11)],description_ja='サルドゥ・モロー『マダム・サン＝ジェーヌ』。ベイカーの論じる時代を示す旧英訳の短句だけ引用し、英語上演版独自の前後は編者要約。仏語原劇へ無言で置き換えない。'))
d['provenance']['stage_quotation_rights']=dict(workflow='源泉の異なる原語・英語・上演書きを区別し、各比較に必要な最小範囲のみ。訳文へのCC0はこの第三者引用に及ばない。',
    Chains=dict(public_source=c['source_pages_63_64'],authority=c['death_authority'],note_id=c['note_id'],scope=c['rights_ja'],old_units=24,new_segments=[first,last],recorded_hymn_variant=c['edition_diff_ja']),
    Madame_Sans_Gene=dict(source='Samuel French, New York, prologue scene 1; 1919 Baker p163',French_1907='https://sbc.org.pl/Content/151299/PDF/151299.pdf#page=2',notice='英語上演版はCharles Henry Meltzerと推定。原作Sardou/Émile Moreauの原刊形とは単純に同一視しない。',old_units=11,new_segments=[v['id'] for v in (m0,m6,m10,m11)]))
for id_,source,note in [
 ('neilson-cambridge-shakespeare-1906','https://catalog.folger.edu/record/191888','米国ボストン1906年刊。校訂者William Allan Neilson（1869–1946）の寄与も、日本の旧法50年＋最大戦時加算で2018年延長前に満了。シェイクスピアの原劇とは区別。'),
 ('ibsen-workshop-1911','https://books.google.com/books/about/From_Ibsen_s_Workshop.html?id=FsziAAAAMAAJ','1911年NY刊のChater英訳（1866–1951）およびWilliam Archer（1856–1924）の編集。保護期間は日本旧50年＋最大戦時加算でも両者2018年改正前に満了。著者イプセン1906没と区別。')]:
 z=next(z for z in d['sources'] if z['id']==id_);z['work_rights']=dict(status='public_domain',jurisdiction='日本・米国',evidence_url=source,note_ja=note)
d['scope']['known_gaps']=[v for v in d['scope']['known_gaps'] if not v['description_ja'].startswith('当時に許諾を得た他者作品の引用')]
d['scope']['known_gaps'] += [dict(source_id=sid,segment_ids=['dt-c08a-02-002'],description_ja='武者小路実篤『二つの心』英訳冒頭36件は権利上、原文・再訳を収めない。原刊場面の独立した説明・注1・出所を示す。本文著者の解説は全訳。')]
# Deduplicate the older provisional notification while retaining the specific scope.
d['scope']['known_gaps']=[v for v in d['scope']['known_gaps'] if not (v.get('segment_ids')==['dt-c08a-02-002'] and v['description_ja'].startswith('第8章引用例。'))]
d['provenance']['rights_note_ja']='原刊1919年・旧著作物・既訳・原図を個別に扱う。当時の許諾を本訳への許諾としない。別言語原著からの独立新訳、明瞭な引用区切りと出所、限定非転載を該当箇所に表示。後世の寄与と画像に翻訳へのCC0を及ぼさない。'
print('Rights closeout cases: 5 German, Chains 24 to 2, Madame 11 to 4',len(changed),missing,flush=True)
assert len({z['id'] for z in d['segments']})==len(d['segments'])
end=rest[rest.index("sys.path.insert(0,r'C:"):].replace('validate_document(d,p.parent)',"validate_document(d,w/'release-assets')").replace("baker-rights-restored-candidate.yaml","baker-fully-assembled-candidate.yaml")
exec(end)

