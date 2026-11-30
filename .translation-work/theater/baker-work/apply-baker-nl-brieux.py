
from pathlib import Path
from hashlib import sha256
import re,sys,json
w=Path(__file__).resolve().parent
rest=(w/'restore-baker-rights-review.py').read_text(encoding='utf8')
pre=rest[:rest.index('a8=[]')].replace("52ec3bc4b6f11e79480bb738dce48d17ad0c486d50af9d999792d14b26d67a0c","b57a5cdb08746dc45e50fe97637c39a4ea358d83f7cde02a23873203eaf56bbd")
exec(pre)
rt=(w/'apply-baker-original-language-reviews.py').read_text(encoding='utf8')
exec(rt[rt.index('def add_source('):rt.index('du,ds=')])
h,hs=check_file('baker-c06-heijermans-original-nl-ja.json','4d41ae2bbdacc5b14533e3914eb98a13eac0f45de2eb3c7902e44f806b6b54c5')
hi=h['source_id']
add_source(hi,'Op Hoop van Zegen',h['edition'],h['source_url'],'nl','ヘイエルマンス1924年没。1901年のオランダ語刊本の対象箇所。1912年のHiggins英訳を再掲載しない。',h=h['source_url'])
for z in h['rows']:
 v=replace_lang(z['id'],z['source_text'],z['translation_ja'],'nl',dict(source_id=hi,precision='page',printed_page='108',url=h['source_url']),'ヘルマン・ヘイエルマンス',h['editor_note_ja'])
ednote(h['rows'][0]['id'],'dt-c06-heijermans-nl-editorial',h['editor_note_ja'])
d['provenance']['direct_originals_after_baker_citations']['Heijermans']=dict(new_source_id=hi,units=len(h['rows']),input_sha256=hs,old_english_bibliography=h['higgins_evidence'])
b,bs=check_file('baker-brieux-1923-fr-alternative.json')
bi='brieux-berceau-1923-fr'
add_source(bi,b['source_title'],b['source_edition'],b['source_url'],'fr','ブリュー1932年没の戯曲。1899年初刊の著者本文を1923年全集版で照合。ベイカーの引用英訳とは別。',h=b['first_edition_url'])
for z in b['items']:
 v=replace_lang(z['id'],z['source_text'],z['translation_ja'],'fr',dict(source_id=bi,precision='page',printed_page=str(z['page']),url=z['source_url']),'ウジェーヌ・ブリュー',b['editorial_note_ja'])
 assert z['source_language']=='fr'
ednote(b['items'][0]['id'],'dt-c07-brieux-fr-editorial',b['editorial_note_ja'])
d['provenance']['direct_originals_after_baker_citations']['Brieux']=dict(new_source_id=bi,units=len(b['items']),input_sha256=bs,baker_pages=b['baker_pages'])
assert len(h['rows'])==4 and len(b['items'])==27
for id_,sid0,note in (
 ('heijermans-higgins-good-hope-1912','dt-c06-note-47-text','本版英訳の本文は別権利のため対象外。原注に記載の翻訳版を比較出典としてのみ収録。'),
 ('ibsen-laurvik-morison-letters-1905','dt-c06-note-21-text','全五箇所の本文引用はイプセンの本人の原文から独立に訳した。本資料はベイカーが参照先として示した版。'),
 ('brieux-berceau-stock-1899','dt-c07-note-54-text','ベイカー所載英語の著作権は仏語原著と別。本版は仏語から独立に訳し、ベイカー原注と区別。')):
 s0=next(x for x in d['sources'] if x['id']==id_); s0['work_rights']['note_ja']+=note
assert not missing
print('Added author originals NL4/FR27',hs,bs,flush=True)
end=rest[rest.index("assert len({z['id'] for z in d['segments']})"):].replace("baker-rights-restored-candidate.yaml","baker-nl-brieux-candidate.yaml")
exec(end)

