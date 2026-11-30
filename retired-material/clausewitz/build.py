from pathlib import Path
import sys,json,re,hashlib,yaml
sys.path.insert(0,'scripts')
from bs4 import BeautifulSoup
p=Path('clausewitz'); out=Path('translations/clausewitz/vom-kriege-de-ja.yaml')
base='https://www.tha.de/~harsch/germanica/Chronologie/19Jh/Clausewitz/'
files=['cla_krih.html','cla_krin.html','cla_kriv.html']+[f'cla_kri{i}.html' for i in range(1,9)]
d={'schema_version':'2.0','work_id':'clausewitz-vom-kriege-1832-1834-de-ja','metadata':{'title_ja':'戦争論','title_original':'Vom Kriege','original_languages':['de'],'target_language':'ja','contributors':[{'id':'clausewitz','name_ja':'カール・フォン・クラウゼヴィッツ','name_original':'Carl von Clausewitz','roles':['author']},{'id':'marie','name_ja':'マリー・フォン・クラウゼヴィッツ','name_original':'Marie von Clausewitz','roles':['editor']},{'id':'translator','name_ja':'心霊研究家ポロミン','name_original':None,'roles':['translator'],'url':'https://x.com/cacazu_right'}],'translation_rights':{'status':'licensed','license_id':'CC0-1.0','license_url':'https://creativecommons.org/publicdomain/zero/1.0/','note_ja':'本作業で新規作成する日本語訳に適用。原著と電子翻刻の利用条件とは区別する。'},'genres':['軍事理論'],'reader_notes_ja':['1832–1834年刊行の前付・全8篇・付録を翻訳対象とする逐次翻訳原稿。未訳はpending/nullで保持し、全篇の完訳・全文レビュー完了とは表示しない。']},'sources':[],'scope':{'included':[],'excluded':[],'known_gaps':[{'description_ja':'全篇の逐次翻訳中。未訳単位はtranslation_status: pending。第3分冊付録は初版資料から取得・対応づけ中。原典の欠損を意味しない。'}]},'sections':[],'segments':[],'workflow':{'stage':'translating','full_review':{'status':'not_started'}},'provenance':{'specification_commit':'d860d27','source_acquired_at':'2026-11-10','source_normalization_ja':'HTMLのナビゲーション・電子版目次・装飾線・空白段落を除き、実体参照を復号。連続空白とHTML組版上の改行を単一空白に整理し、端の空白を除去。綴り・句読点・ソフトハイフンは変更しない。h3を段落、h4を見出しとして保持。各巻HTMLで反復するサイト書名・分冊名は一度だけ収録する。','independent_review':{'status':'not_started'},'progress':{'translated_through':None,'next_segment_id':None}}}
front={'cla_krih.html':('front-editor-preface','編者序文'),'cla_krin.html':('front-notice','著者の覚書'),'cla_kriv.html':('front-author-preface','著者序文')}
seq_no=0
for fn in files:
 sid='ba-'+fn.removesuffix('.html').removeprefix('cla_')
 d['sources'].append({'id':sid,'role':'primary','title':'Vom Kriege — '+fn,'languages':['de'],'url':base+fn,'edition':'1832–1834年初版に基づくBibliotheca Augustana電子翻刻（Ulrich Harsch, 2005）。原刊画像そのものではない。','work_rights':{'status':'public_domain','note_ja':'著者1831年没、編者1879年没の19世紀原著。現代翻刻の付加的編集とは区別する。'},'transcription_rights':{'status':'unknown','attribution':'Bibliotheca Augustana / Ulrich Harsch, 2005','evidence_url':base+'cla_quel.html','note_ja':'参照した出典ページに明示的な翻刻再利用ライセンスは見つからない。'},'sha256':hashlib.sha256((p/fn).read_bytes()).hexdigest()})
 soup=BeautifulSoup((p/fn).read_bytes(),'html.parser'); root=soup.select_one('.contentus'); blocks=['h1','h2','h3','h4','h5','p']; isfront=fn in front
 if isfront:
  section=front[fn][0]; d['sections'].append({'id':section,'parent_id':None,'kind':'editorial_group','origin':'editorial','label_ja':front[fn][1],'heading_segment_ids':[]}); book=None
 else:
  book=int(re.search(r'(\d+)',fn).group(1)); section=f'book-{book:02d}'
  d['sections'].append({'id':section,'parent_id':None,'kind':'part','origin':'source','heading_segment_ids':[]})
 d['scope']['included'].append({'source_id':sid,'description_ja':front[fn][1] if isfront else f'第{book}篇全文（見出し・本文・原注）。'})
 anchor=None; note_mode=False; local=0; heading_count=0
 for n in root.find_all(blocks+['a']):
  if n.name=='a':
   if n.has_attr('name'):
    anchor=n['name']
    if not isfront and re.fullmatch(r'\d+[ab]?',anchor):
     section=f'book-{book:02d}-chapter-{anchor.zfill(2)}'; note_mode=False; heading_count=0
     if not any(x['id']==section for x in d['sections']):d['sections'].append({'id':section,'parent_id':f'book-{book:02d}','kind':'chapter','origin':'source','heading_segment_ids':[]})
    elif anchor.startswith('z'):note_mode=True
   continue
  if n.find(blocks):continue
  t=re.sub(r'\s+',' ',n.get_text()).strip()
  if not t or re.fullmatch(r'[_―]+',t):continue
  if n.name=='p' and re.match(r'\d+\. Kapitel',t):continue
  if n.name=='p' and n.find('a',href=True) and not isfront and section==f'book-{book:02d}':continue
  if n.name=='h1':continue
  if n.name=='h2' and (isfront or ('Theil' in t and book not in (1,5,7))):continue
  local+=1; seq_no+=1; uid=(f'front-{files.index(fn)+1:02d}' if isfront else f'b{book:02d}')+f'-s{local:04d}'
  kind='heading' if n.name in ['h2','h4','h5'] else ('note_body' if note_mode or (n.name=='p' and t.startswith('*)')) else 'paragraph')
  xpath_parts=[];node=n
  while node is not None and node.name!='[document]':
   idx=1+len(node.find_previous_siblings(node.name));xpath_parts.append(f'{node.name}[{idx}]');node=node.parent
  loc={'source_id':sid,'precision':'block','source_sequence':local,'url':base+fn,'xpath':'/'+ '/'.join(reversed(xpath_parts))}
  if anchor:loc['anchor']=anchor
  voice='editor' if fn=='cla_krih.html' else 'author'; contributor='marie' if voice=='editor' else 'clausewitz'
  if fn=='cla_krih.html' and 5<=local<=8:voice='author';contributor='clausewitz'
  seg={'id':uid,'section_id':section,'kind':kind,'origin':'source','source_text':t,'source_languages':['de'],'source_locations':[loc],'translation_ja':None,'translation_status':'pending','attributions':[{'voice':voice,'contributor_id':contributor}]}
  d['segments'].append(seg)
  if kind=='heading':
   heading_count+=1
   if isfront or heading_count<=2 or section==f'book-{book:02d}':next(x for x in d['sections'] if x['id']==section)['heading_segment_ids'].append(uid)
# Main text footnote order and attribution will be checked against each full chapter at review.
class Dumper(yaml.CSafeDumper):
 def ignore_aliases(self,data):return True
def string(dumper,v):return dumper.represent_scalar('tag:yaml.org,2002:str',v,style='|' if '\n' in v else '"')
Dumper.add_representer(str,string)
out.write_bytes(yaml.dump(d,Dumper=Dumper,allow_unicode=True,sort_keys=False,width=100000).encode())
print('saved',len(d['segments']),'segments',len(d['sections']),'sections')
for x in d['segments'][:50]:print(x['id'],x['source_text'])
