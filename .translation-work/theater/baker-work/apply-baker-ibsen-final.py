
from pathlib import Path
from hashlib import sha256
import re,sys,json
w=Path(__file__).resolve().parent
rest=(w/'restore-baker-rights-review.py').read_text(encoding='utf8')
pre=rest[:rest.index('a8=[]')].replace("52ec3bc4b6f11e79480bb738dce48d17ad0c486d50af9d999792d14b26d67a0c","a8a677a094628fa283f0bd5ec3d01d456da02723b0268c961028cfd5dee304a7")
exec(pre)
rt=(w/'apply-baker-original-language-reviews.py').read_text(encoding='utf8')
exec(rt[rt.index('def add_source('):rt.index('du,ds=')])
file='review-baker-ibsen-letters-c06-c07-original.json'
nw,hs=check_file(file,'17765bb04b618228be77f5d48e0003575b347544985bcfca4a7f8f46a7bf2ffb')
for v in nw['units']:
 c,i,la,ss,jj=v['chapter'],v['central_id'],v['note_label'],v['source_text_no'],v['ja_quote']
 root=f'ibsen-letter-{v["date"]}'
 add_source(root,f'Henrik Ibsen, letter to {v["recipient"]}, {v["date"]}','Nasjonalbiblioteket original text, Henrik Ibsens skrifter digital witness',v['source_url'],'no','原文はイプセン本人（1906年没）の歴史的書簡。ベイカー引用の英訳書、現代校訂注は別。',h=v['source_url'])
 ls=dict(source_id=root,precision='work',url=v['source_url'])
 qz=by[i]
 if c==6:
  t=qz['source_text']; j=qz['translation_ja']
  # The one cited English sentence at the end of Baker's otherwise independent paragraph.
  en0=t.rfind('"'); en1=t.rfind('"',0,en0)
  ja0=j.rfind('」');ja1=j.rfind('「',0,ja0)
  assert 0<=en1<en0 and 0<=ja1<ja0,(i,t.count('"'),j.count('「'))
  assert 'act' in t[en1+1:en0].lower() and '第1幕' in j[ja1+1:ja0]
  editspan(i,'source_text',t[en1+1:en0],ss)
  editspan(i,'translation_ja',j[ja1+1:ja0],jj)
  qz['source_languages']=['en','no'];qz['source_locations'] += [ls,booksrc(v['bpl_printed_quote_pages'][0])]
  qz['attributions']=[dict(voice='quoted_person',name_ja='ヘンリック・イプセン',name_original='Henrik Ibsen',source_span=span(qz['source_text'],ss),translation_span=span(qz['translation_ja'],jj),evidence_ja='第6章原刊183頁の書簡引用に当たる1875年10月23日ヘーゲル宛のノルウェー語原文。周囲はBaker本文。')]
  ednote(i,'dt-c06-ibsen-hegel-editorial','この段落末尾のイプセンの言葉は、ベイカーが指す1905年英語版ではなく、1875年10月23日ヘーゲル宛の原書簡から訳した。')
 else:
  replace_lang(i,ss,jj,'no',ls,'ヘンリック・イプセン','ベイカー第7章原刊259頁が引く書簡の、1891年1月23日プロゾール宛原語本文。英訳を再転載しない。')
  ednote(i,'dt-c07-ibsen-prozor-editorial','以下は1891年1月23日プロゾール宛の書簡の本人の原文から訳した。ベイカーの引用元である1905年英語版の文章は転載しない。')
d['provenance']['direct_originals_after_baker_citations']['Ibsen_Hegel_Przor']=dict(input_sha256=hs,segment_ids=[v['central_id'] for v in nw['units']],criterion=nw['context_ja'])
done={
 'hauptmann-lewisohn-volume-vi':('第6巻の英語序論はルーイス・ルイソーン（1882–1955）。米国刊刊行後95年以内の版でなく、旧法の50年と最大加算も2018年末延長前に満了。','https://id.loc.gov/authorities/names/n50049893'),
 'sudermann-alexander-morituri-1910':('ズーダーマン1928年没。米国1910刊の扉の英訳者表記は Archibald Alexander。記録に同姓同名年の候補があるため個人同定は断定せず、文献上の両候補とも日本旧法50年と最大戦時加算の期間を満了。米国公刊の保護期間も満了。','https://archive.org/details/moriturithreeone00sudeiala'),
 'sudermann-winslow-magda-1896':('ズーダーマン1928年没。英訳Grace Frank（刊行時Grace Isabel Colbron Winslowではなく、原刊Grace Isabel Winslowとして同定）、典拠1877–1957。1896年米国刊。訳者死亡年の50年に最大算入を加えても2018年の改正前に満了。','https://ead-pdfs.library.yale.edu/4465.pdf'),
 'ibsen-rosmersholm-archer-collected':('原作者イプセン1906年没、Charles Archer英訳（1861–1941）。同時代書誌がCharlesと版の関係を特定。英語刊も日本旧法50年＋最大戦時加算は延長前に満了。','https://id.loc.gov/authorities/names/n90686397')}
for i,(msg,u) in done.items():
 z=next(z for z in d['sources'] if z['id']==i)
 if i=='sudermann-winslow-magda-1896':
  msg='ズーダーマン1928年没。英訳者は刊行時のGrace Isabel Winslow。米国議会図書館典拠1877–1957、イェール大学所蔵本人史料も『Magda』を最初の刊行著作と記録。1896年米国刊、旧50年＋最大戦時加算を加えても2018年延長前に満了。'
 z['work_rights']=dict(status='public_domain',jurisdiction='日本・米国',note_ja=msg,evidence_url=u)
 if i=='sudermann-alexander-morituri-1910':
  z['edition']=z['edition'].replace('Archibald Browning Drysdale Alexander','Archibald Alexander').replace('アーチボルド・ブラウニング・ドライスデール・アレグザンダー','アーチボルド・アレグザンダー')
d['provenance']['rights_more_expired']={k:list(v) for k,v in done.items()}
print('new direct letters',hs,'span edits',len(changed),'mismatches',missing,flush=True)
assert not missing
end=rest[rest.index("assert len({z['id'] for z in d['segments']})"):].replace("baker-rights-restored-candidate.yaml","baker-original-ibsen-final-candidate.yaml")
exec(end)

