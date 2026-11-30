from pathlib import Path
from hashlib import sha256
import json,sys,re,unicodedata,copy
import yaml
from lxml import html,etree
base=Path(__file__).resolve().parents[1]
root=base/'drafts'/'clark'
work=base/'clark-gregory'
p=next(root.glob('*.yaml'))
before=sha256(p.read_bytes()).hexdigest()
assert before=='585acb6030cf98032a1b36fe46d8503f7b7016a9ada8a01c4120c6ab6475d8ec'
doc=yaml.safe_load(p.read_bytes())
smap={s['id']:s for s in doc['segments']}
last='chapter-05-quote-p046'
pt=lambda n:f'chapter-05-quote-p{n:03d}'
rawhtml=(work/'clark.html').read_bytes()
assert sha256(rawhtml).hexdigest()==doc['sources'][0]['sha256']
tx=html.fromstring(rawhtml.decode('latin-1'))
phrases=json.loads((work/'pailleron-quote-ja-unpublished.json').read_text(encoding='utf-8'))
assert phrases['publish'] is False
collation=json.loads((work/'pailleron-clark-quote-collation.json').read_text(encoding='utf-8'))
orig14='https://archive.org/details/cu31924027367733'
law='https://laws.e-gov.go.jp/law/345AC0000000048'
publisher1907='https://fr.wikisource.org/wiki/Le_monde_o%C3%B9_l%E2%80%99on_s%E2%80%99ennuie'
sourceid='pailleron-clark-baukhage-1914'
cite_label='引用：エドゥアール・パイユロン『退屈の技法』。バレット・H・クラーク／ヒルマー・バウケイジによる1914年英訳系統をクラークが本書1923年版第5章53～57頁で用いた抜粋。'
exception='CC0 1.0はクラーク本文の日本語訳・独自の訳注に適用し、第5章のパイユロン引用（原文とその日本語訳）および原典図版は対象外です。'
translator_note='第5章の抜粋は、クラークが具体的な指示の多い台本と少ない台本を比べ、俳優の位置と動きの決め方を解説するための例です。引用はその解説・図とともに掲載し、単独での再利用はこの版のCC0の対象外です。'
docs=[
 dict(id='pailleron-french-1883',role='comparison',title='Le Monde où l’on s’ennuie',languages=['fr'],url=publisher1907,edition='Calmann Lévy（パリ）、1883年。',work_rights=dict(status='public_domain',jurisdiction='JP, US',note_ja='エドゥアール・パイユロン（1899年没）によるフランス語原劇。使用する英訳とは別。'),transcription_rights=dict(status='unknown'),description_ja='原劇の比較用。第1幕冒頭・第2幕第1場。クラークの引用の英語や訳文を原劇で置換していない。'),
 dict(id=sourceid,role='comparison',title='The Art of Being Bored: A Comedy in Three Acts',languages=['en'],url=orig14,edition='Samuel French（New York and London）、1914年。英訳 Barrett H. Clark and Hilmar Baukhage。',work_rights=dict(status='unknown',jurisdiction='JP（保護状態未同定）',evidence_url=law,attribution='Édouard Pailleron; English translation by Barrett H. Clark and Hilmar Baukhage',note_ja='著作権表示1914、英訳者2名。米国では1914年刊の保護期間満了。英米両地の版元を併記し英国発行日と日本の短期保護の起点は未確定。クラークの比較・解説に限り、明確に区切った出所付きの引用（日本著作権法32条1項、47条の6第1項第2号、48条）として扱い、包括的なパブリックドメインやCC0を表示しない。'),transcription_rights=dict(status='unknown'),description_ja='現物の題紙と奥付、台詞・ト書きを照合。訳すのはクラークの1923年版に現れる引用のみ、1914年本全体は転載しない。'),
 dict(id='pailleron-clark-1920',role='comparison',title='The Art of Being Bored: A Comedy in Three Acts',languages=['en'],url='https://www.gutenberg.org/ebooks/53334',edition='Samuel French（ニューヨーク）、1920年英訳名義 Barrett H. Clark。',work_rights=dict(status='unknown',jurisdiction='JP（保護状態未同定）',note_ja='米国刊、この版の題紙はクラーク単独。重なる箇所の1914年共訳由来表現まで、この事実のみでクラーク単独作とは扱わない。'),transcription_rights=dict(status='unknown'),description_ja='1914年共訳との差異を照合。クラークが手引きで実際に使った文言を採用。')]
assert not {v['id'] for v in docs}&{v['id'] for v in doc['sources']}
doc['sources'].extend(docs)
def words(txt):
 f=unicodedata.normalize('NFKD',txt.lower())
 return len(re.findall('[a-z]+|[0-9]+',''.join(c for c in f if not unicodedata.combining(c))))
purpose={
10:'第1幕の客間のト書き。53頁の配置図で、指定された家具と曖昧な椅子・ソファの位置を分けて示す。',
11:'第2幕の指定「第1幕と同じ」と、聴衆の半円配置。54頁の着席配置図に対応する。',
12:'講義の途中を示し、着席中と最初に立つ者との時間差を次の台詞との対比で示す。',
13:'二人の小声、講義の終了と一部の聴衆の起立。顔の向き・小声で話す小集団をクラークが解説する。',
14:'つぶやき、咳、セラン夫人の割り込み。夫人が腰を上げ、周囲もささやき始めるという例に対応する。',
15:'サン＝レオーの返事とアリエゴ夫人の発言。誰が次に立ち上がり、追随するのかを示す。',
16:'全員の起立まで。56頁の小集団と、不自然に混み過ぎない不均等な配置の解説に対応する。',
17:'ベルラックが移動し、ロジェが公爵夫人に小声で話す場面。移動が起きる候補の時点をクラークが説明する。',
18:'サン＝レオーが卓に近づくと全員が再着席する結び。57頁の位置が入れ替わった着席図に対応する。'
}
bq={}
qout=[]
for n,(tr,co) in enumerate(zip(phrases['units'],collation),20):
 sid=pt(n); assert sid==tr['id']==co['segment_id']
 s=smap[sid]; loc=s['source_locations'][0]
 assert s['source_text'] is None and s['translation_ja'] is None and s['translation_status']=='pending'
 xp=loc['xpath']; q=int(re.search(r'blockquote\[(\d+)\]',xp)[1])
 e=copy.deepcopy(tx.xpath(xp)[0])
 for el in e.xpath('.//*[contains(concat(" ", normalize-space(@class), " "), " pagenum ")]'):
  el.drop_tree()
 src=' '.join(e.text_content().split())
 assert co['words']==words(src),(sid,co['words'],words(src),src)
 page=loc['printed_page']
 s.update(source_text=src,translation_ja=tr['ja'],translation_status='draft',source_kind='quotation')
 s['attributions']=[dict(voice='quoted_person',name_ja='エドゥアール・パイユロン（英訳：バレット・H・クラーク／ヒルマー・バウケイジ）',name_original='Édouard Pailleron (English: Barrett H. Clark and Hilmar Baukhage)',evidence_ja=cite_label)]
 s.pop('issues')
 bq.setdefault(q,[]).append(sid)
 qout.append(dict(id=sid,words=co['words'],page=page,group=q))
assert len(phrases['units'])==len(collation)==len(qout)==27
assert list(bq)==list(range(10,19))
assert sum(q['words'] for q in qout)==354
for q,ids in bq.items():
 doc['groups'].append(dict(id=f'chapter-05-pailleron-quote-{q-9:02d}',kind='quotation',members=[dict(segment_id=i) for i in ids],separator='\n',description_ja=cite_label+' '+purpose[q]))
# The first label follows the original quotation; anchor before that label (not inside the quotation block).
fg=next(f for f in doc['figures'] if f['id']=='import-figure-p54')
first_label=fg['text_segment_ids'][0]
assert first_label=='import-figure-p54-text-01'
fg['placement']=dict(anchor_type='segment',anchor_id=first_label,position='before')
tt='『退屈の技法』'
for s in doc['segments']:
 if isinstance(s['translation_ja'],str) and '『退屈する技術』' in s['translation_ja']:
  s['translation_ja']=s['translation_ja'].replace('『退屈する技術』',tt)
noteid='chapter-05-pailleron-source-note'
nb=noteid+'-text'
lead=smap['chapter-05-p009']
ex='The Art of Being Bored'
def span(t,s):
 k=t.index(s)
 return dict(start=k,end=k+len(s),exact=s)
doc['notes'].append(dict(id=noteid,origin='translator',form='footnote',label='引用出典',body=[dict(segment_id=nb)],source_locations=[dict(source_id=sourceid,precision='work',url=orig14)]))
doc['references'].append(dict(id=noteid+'-ref',kind='note',origin='translator',status='verified',**{'from':dict(segment_id=lead['id'],source_span=span(lead['source_text'],ex),translation_span=span(lead['translation_ja'],tt))},to=dict(type='note',id=noteid)))
idx=doc['segments'].index(smap['chapter-05-p019'])
doc['segments'].insert(idx,dict(id=nb,section_id='chapter-05',kind='note_body',origin='translator',source_text=None,source_languages=[],source_locations=[],translation_ja=cite_label+translator_note,translation_status='draft'))
doc['metadata']['translation_rights']['note_ja']=exception
doc['metadata']['reader_notes_ja'].append(exception)
doc['scope']['known_gaps']=[g for g in doc['scope']['known_gaps'] if not (g.get('segment_ids') and g['segment_ids'][0]==pt(20))]
doc['scope']['known_gaps'][0]['description_ja']='一部図版の利用条件、図版・頁参照の最終確定、完稿後の全文対照は未了。'
doc['scope']['included'][1]['description_ja']='第5～10章、付録扉、付録I・IIと索引。第5章のパイユロン引用9箇所は、原版の解説・配置図を交えた範囲で、引用として保った。'
doc['provenance']['pailleron_quote_review']=dict(status='draft_local_only',pages='53–57',blocks=9,segments=27,words=354,context='引用のみを抽出して別冊・素材配布しない。第1幕68語、第2幕286語。2026-11-21 の原典実物・原刊PGLAF HTML・1914/1920英訳・先行刷との比較。Git公開前に本文の区分・書誌のCC0例外・原典リンクの可視性と親レビューを要する。',law_url=law,edition_url=orig14)
class Dumper(yaml.SafeDumper):
 def ignore_aliases(self,d):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
def scalar(dr,s):return dr.represent_scalar('tag:yaml.org,2002:str', s,style='|' if '\n' in s and not any(l.endswith(' ') for l in s.splitlines()) else '"')
Dumper.add_representer(str,scalar)
rb=yaml.dump(doc,Dumper=Dumper,allow_unicode=True,sort_keys=False,width=168).encode('utf-8')
assert yaml.safe_load(rb)==doc
sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')))
from translation_yaml import validate_document
err=validate_document(doc,root)
if err: raise ValueError('\n'.join(err))
assert sha256(p.read_bytes()).hexdigest()==before
temp=p.with_suffix('.yaml.new');temp.write_bytes(rb);temp.replace(p)
audit={'publication_review_required':True,'quote_nodes':qout,'closed_boundaries':[dict(block=q,purpose=v,word_count=sum(x['words'] for x in qout if x['group']==q),anchored_units=bq[q]) for q,v in purpose.items()],'source_credits_ja':cite_label,'cc0_exception_display_ja':exception,'public_html_contract':['9 blockquotes with no Clark commentary/authorial diagrams nested as quoted material','The shared bibliography license helper only renders the ID, not Rights.note_ja: duplicate the exception in title reader notice, after the public bibliography or other publicly testable license disclosure near the license.','No separately distributed extracts, and link 1914 source edition.'],'basis_ja':'日本：第32条第1項の必要・従属範囲で、出所を48条により表示。47条の6第1項第2号による翻訳。米国：1914年公開済み。英国版の初出日を確認しておらず、日本のパブリックドメイン表示は避ける。'}
(work/'pailleron-quote-integration-audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print('quotations',len(bq),'segments',len(qout),'tokens',sum(q['words'] for q in qout),'SHA256',sha256(p.read_bytes()).hexdigest())
