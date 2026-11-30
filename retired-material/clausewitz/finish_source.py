from pathlib import Path
import yaml,json,re,sys
sys.path.insert(0,str(Path('clausewitz').resolve()))
import extract_appendix_review as ex
p=Path('translations/clausewitz/vom-kriege-de-ja.yaml');d=yaml.load(p.read_text(encoding='utf-8'),Loader=yaml.CSafeLoader);ss={x['id']:x for x in d['segments']}
ss['b01-s0238']['translation_ja']=ss['b01-s0238']['translation_ja'].replace('敵が実際にその決着へ訴えるとき','武力による決着が実際に相手へ求められるとき')
ss['b01-s0223']['translation_ja']=ss['b01-s0223']['translation_ja'].replace('何百もの例','百もの例')
for x in d['segments']:
 if x['id'].startswith('b01') and int(x['id'].split('s')[-1])<=239:x['translation_status']='reviewed'
d['provenance']['independent_review']['reviewed_ranges'].append({'first_segment_id':'b01-s0177','last_segment_id':'b01-s0239','result_ja':'第2章63単位を原文全文と独立対照。主客の反転と百の数量表現を修正。'})
# Restore the note omitted by the electronic transcription, without replacing its original body.
j=json.loads(Path('clausewitz/missing-note-b08.json').read_text(encoding='utf-8'));ref=next(x for x in d['references'] if x['id']=='ba-kri8-callout-04');parent=ss[ref['from']['segment_id']];uid='b08-note04-restored'
loc={'source_id':'dta-1834-volume3','precision':'block','printed_page':j['printed_page'],'anchor':j['facs'],'xpath':j['xpath']}
seg={'id':uid,'section_id':parent['section_id'],'kind':'note_body','origin':'source','source_text':j['source_text'],'source_languages':['de'],'source_locations':[loc],'translation_ja':None,'translation_status':'pending','attributions':[{'voice':'author','contributor_id':'clausewitz'}]}
i=next(i for i,x in enumerate(d['segments']) if x['id']==parent['id']);d['segments'].insert(i+1,seg)
nid='b08-restored-author-note04';d['notes'].append({'id':nid,'origin':'author','label':j['label_in_first_edition'],'body':[{'segment_id':uid}],'form':'footnote','source_locations':[loc],'description_ja':'Bibliotheca Augustanaの第8篇****)に対応。初版100頁の原注本文を別出典から補い、初版のラベル*)を保持する。'})
marker=j['label_in_bibliotheca_augustana'];k=parent['source_text'].index(marker);ref.update(to={'type':'note','id':nid},status='verified',description_ja='電子翻刻の****)から、欠落していた初版*)の原注へ対応付けた。');ref.pop('unresolved_label',None);ref['from']['source_span']={'start':k,'end':k+len(marker),'exact':marker}
d['scope']['included'].append({'source_id':'dta-1834-volume3','description_ja':'電子翻刻に本文のない、第8篇第3章A、初版100頁の原注。','segment_ids':[uid]})
# Add the third volume's title leaves and Marie's preface from the same fixed TEI snapshot.
front=ex.root.find(ex.NS+'text/'+ex.NS+'front');newsecs=[];newsegs=[]
def make(n,uid,section,kind,translation=None,voice='editor'):
 txt=ex.normalize(ex.text_of(n));pos=ex.pages[n];end=ex.ends[n]
 return {'id':uid,'section_id':section,'kind':kind,'origin':'source','source_text':txt,'source_languages':['de'],'source_locations':[{'source_id':'dta-1834-volume3','precision':'block','printed_page':pos['printed_page'],'printed_page_end':end['printed_page'],'anchor':pos['facs'],'xpath':ex.paths[n]}],'translation_ja':translation,'translation_status':'draft' if translation else 'pending','attributions':[{'voice':voice,'contributor_id':'marie' if voice=='editor' else 'clausewitz'}]}
newsecs.append({'id':'front-third-volume','parent_id':None,'kind':'editorial_group','origin':'editorial','label_ja':'第3分冊前付','heading_segment_ids':[]})
titletrans=['戦争論。カール・フォン・クラウゼヴィッツ将軍の遺著。第3分冊。ベルリン、フェルディナント・デュムラー刊。一八三四年。','カール・フォン・クラウゼヴィッツ将軍の、戦争と戦争遂行に関する遺著集。第3巻。ベルリン、フェルディナント・デュムラー刊。一八三四年。','戦争論。カール・フォン・クラウゼヴィッツ将軍の遺著。第3分冊。ベルリン、フェルディナント・デュムラー刊。一八三四年。']
for num,n in enumerate(front.findall(ex.NS+'titlePage'),1):
 sid=f'front-third-title-{num}';uid=f'front-04-title-{num}';newsecs.append({'id':sid,'parent_id':'front-third-volume','kind':'section','origin':'source','heading_segment_ids':[uid]});newsegs.append(make(n,uid,sid,'heading',titletrans[num-1],'editor'))
preface=next(n for n in front.findall(ex.NS+'div') if n.get('type')!='contents');sid='front-third-preface';newsecs.append({'id':sid,'parent_id':'front-third-volume','kind':'editorial_group','origin':'editorial','label_ja':'第3分冊編者序文（原刊に表題なし）','heading_segment_ids':[]})
trans=[
'私はすでに一度、この著作の読者の皆様にお話しすることをあえて試みました。その大胆さは、私の知る限り、寛大に受け止めていただけたようです。そこで、この第3分冊にも短い言葉を添えるお許しを願わなければなりません。まず何より、刊行が遅れた事情を説明し、おわびするためです。',
'この分冊には『戦争論』の第7篇と第8篇を収めています。残念ながら、どちらも未完成で、粗い草稿と準備原稿しか残っていませんでした。しかし、この未完成の姿でも、少なくとも著者が進もうとしていた道を示しており、興味あるものですから、読者の皆様から取り上げてしまうことは望みませんでした。ただし、注意深い点検が必要でした。それを快く引き受けてくださったオーエッツェル少佐が、公務のために長く作業を妨げられたので、この第3巻より先に、完全に仕上がっていた第4巻を刊行するのが、いっそう適切に思われました。第4巻は一七九六年の戦役、したがって戦争の歴史を扱う本来の部分の始まりを収めており、著作のこの部門にも、できるだけ早く触れたいとの希望が、すでに各方面から寄せられていたからです。',
'この第3巻を第5巻と同時に刊行できることを願っていましたが、それもかないませんでした。こうして、本来の順序を二度にわたって乱すこととなり、読者の皆様のご寛容をお願いしなければなりません。',
'『戦争論』の未完の二篇には、さらに、いくつかの論文を付け加えました。厳密には本書に属しませんが、非常に深い関係があるため、歓迎していただけるものと思っています。',
'これらの論文の最初のものは、著者が一八一〇、一一、一二年に、皇太子殿下へ教育を行う栄誉を得たことから生まれました。第一に、皇太子の養育を担当するガウディ将軍へ著者が提出した計画案、第二に、この教育を締めくくるための全体の概要を収めています。第1巻の序文ですでに述べたとおり、この仕事には、いわば『戦争論』全体の萌芽が含まれています。その点だけでも、多くの読者にとって特別な関心を引くでしょう。皇太子殿下は、この論文の印刷をお許しくださいました。そのご厚恩に対し、この場を借り、改めて心からの恭順の感謝を捧げます。',
'ベルリン、一八三三年十二月五日。',
'マリー・フォン・クラウゼヴィッツ。'
]
for num,n in enumerate(preface.findall(ex.NS+'p'),1):newsegs.append(make(n,f'front-04-preface-{num:02d}',sid,'paragraph',trans[num-1]))
i=next(i for i,x in enumerate(d['sections']) if x['id']=='book-07');d['sections'][i:i]=newsecs
i=next(i for i,x in enumerate(d['segments']) if x['id']=='b07-s0001');d['segments'][i:i]=newsegs
d['scope']['included'].append({'source_id':'dta-1834-volume3','description_ja':'第3分冊の標題3葉と編者序文。','section_ids':[x['id'] for x in newsecs]})
# Preserve the letters of the main-text diagram, whose arrangement remains in the original image.
fig=d['figures'][0];aid=fig['placement']['anchor_id'];anchor=ss[aid];uid='book06-ch24-figure-labels';new={'id':uid,'section_id':anchor['section_id'],'kind':'figure_text','origin':'source','source_text':'a b c d e','source_languages':['de'],'source_locations':[{'source_id':'ba-kri6','precision':'block','url':'https://www.tha.de/~harsch/germanica/Chronologie/19Jh/Clausewitz/cla_k624.jpg','anchor':'24'}],'translation_ja':'a b c d e','translation_status':'reviewed','source_kind':'図中文字を字母順に転記。線と位置関係は原画像を参照。'};i=next(i for i,x in enumerate(d['segments']) if x['id']==aid);d['segments'].insert(i+1,new);fig['text_segment_ids']=[uid];fig['description_ja']='原文の図を保持。字母a,b,c,d,eを画像から転記。初版画像との照合は未実施。'
d['provenance']['progress']={'translated_through':'b01-s0239','next_segment_id':'b01-s0240','phase':'逐次翻訳中。前付と第1篇第1・2章の部分独立レビュー済み。全篇完稿後の全文対照は未着手。'}
d['scope']['known_gaps']=[{'description_ja':'全篇の逐次翻訳中。第1篇第3章以後と付録に未訳がある。pending/nullは翻訳途中を意味し、原典欠損ではない。'},{'source_id':'dta-1834-volume3','description_ja':'付録の電子翻刻にsic/corrの異同8件と末尾J.の疑義がある。原文欄は保持し、翻訳時に確認する。'},{'description_ja':'第1・2分冊の標題・原刊目次等の前付照合、全篇の本文内参照の対応、主本文図の初版照合は未完了。第3分冊の原刊目次も未収録。'}]
class D(yaml.CSafeDumper):
 def ignore_aliases(self,x):return True
def st(d,v):return d.represent_scalar('tag:yaml.org,2002:str',v,style='|' if '\n' in v else '"')
D.add_representer(str,st);p.write_bytes(yaml.dump(d,Dumper=D,allow_unicode=True,sort_keys=False,width=100000).encode());print('segments',len(d['segments']),'pending',sum(x['translation_status']=='pending' for x in d['segments']))
