from pathlib import Path
from bs4 import BeautifulSoup
import yaml,re,json,hashlib,urllib.request
from PIL import Image
p=Path('translations/clausewitz/vom-kriege-de-ja.yaml');d=yaml.load(p.read_text(encoding='utf-8'),Loader=yaml.CSafeLoader)
# Correct element classification without changing a source string or fixed ID.
byloc={(x['source_locations'][0]['source_id'],x['source_locations'][0].get('xpath')):x for x in d['segments'] if x['source_locations']}
node_to_seg={};soups={}
for src in d['sources']:
 if not src['id'].startswith('ba-'):continue
 fn=src['url'].rsplit('/',1)[-1];soup=BeautifulSoup((Path('clausewitz')/fn).read_bytes(),'html.parser');soups[src['id']]=soup
 for n in soup.select('.contentus h2,.contentus h3,.contentus h4,.contentus h5,.contentus p'):
  parts=[];v=n
  while v is not None and v.name!='[document]':
   parts.append(f'{v.name}[{1+len(v.find_previous_siblings(v.name))}]');v=v.parent
  xpath='/'+'/'.join(reversed(parts));seg=byloc.get((src['id'],xpath))
  if not seg:continue
  node_to_seg[(src['id'],id(n))]=seg
  is_note=n.name=='p' and any(re.fullmatch(r'#z\d+',a.get('href','')) for a in n.find_all('a'))
  seg['kind']='note_body' if is_note else ('heading' if n.name in ('h2','h4','h5') else 'paragraph')
  if is_note and '(Anmerkung der Herausgeberin.)' in seg['source_text']:seg['attributions']=[{'voice':'editor','contributor_id':'marie'}]
 for a in soup.select('.contentus a[href]'):
  if not re.fullmatch(r'#f\d+',a['href']):continue
  block=a.find_parent(['h3','h4','p']);seg=node_to_seg.get((src['id'],id(block)))
  if not seg:continue
  num=a['href'][2:];back=soup.select_one(f'.contentus a[href="#z{num}"]');nid=f'{src["id"]}-note-{num}';refid=f'{src["id"]}-callout-{num}'
  if src['id']=='ba-kriv':continue
  if back is None:
   d['references'].append({'id':refid,'kind':'note','origin':'source','from':{'segment_id':seg['id']},'to':None,'status':'unresolved','unresolved_label':a.get_text(),'description_ja':'電子翻刻に注呼出しはあるが注本文が欠ける。初版資料との照合待ち。'});continue
  body=back.find_parent('p');target=node_to_seg.get((src['id'],id(body)))
  assert target,(src['id'],num)
  origin='editor' if 'Anmerkung der Herausgeberin' in target['source_text'] else 'author'
  # A final displayed note may refer to an early chapter. Bind its canonical membership there.
  target['section_id']=seg['section_id']
  d['notes'].append({'id':nid,'origin':origin,'label':a.get_text(),'body':[{'segment_id':target['id']}],'form':'footnote','source_locations':target['source_locations']})
  marker=a.get_text();m=re.search(r'(?<!\*)'+re.escape(marker),seg['source_text']);assert m
  d['references'].append({'id':refid,'kind':'note','origin':'source','from':{'segment_id':seg['id'],'source_span':{'start':m.start(),'end':m.end(),'exact':marker}},'to':{'type':'note','id':nid},'status':'verified'})
# Mark the first chapter as independently checked, rather than certifying the entire work.
for x in d['segments']:
 if x['id'].startswith('b01') and int(x['id'].split('s')[-1])<=176:x['translation_status']='reviewed'
d['provenance']['independent_review']['reviewed_ranges'][-1]={'first_segment_id':'b01-s0001','last_segment_id':'b01-s0176','result_ja':'第1篇第1章176単位を原文全文と独立対照。努力の極限の訳を修正し、修正文も再確認。'}
# Preserve consecutive original heading lines as one displayed heading, with no copied text.
run=[]
for x in d['segments']+[{'kind':'end'}]:
 if x['kind']=='heading' and (not run or x['section_id']==run[-1]['section_id']):run.append(x);continue
 if len(run)>1:d.setdefault('groups',[]).append({'id':'heading-lines-'+run[0]['id'],'kind':'heading','members':[{'segment_id':z['id']} for z in run],'separator':' '})
 run=[x] if x['kind']=='heading' else []
# Do not present the electronic index's number as an original chapter number.
sec=next(x for x in d['sections'] if x['id']=='book-07-chapter-22');sec['kind']='section'
d['provenance']['edition_note_ja']='Bibliotheca Augustanaは1832–34初版を掲げる電子翻刻であり、現代表記と電子目次の整理を含む。第7篇末アンカー22は初版の無番号論文。第22章という原著見出しを補わない。'
for src in d['sources']:
 if src['id'].startswith('ba-'):src['edition']='1832–1834年初版を掲げるBibliotheca Augustana電子翻刻（Ulrich Harsch, 2005）。現代表記・電子目次の整理を含み、初版画像そのものではない。'
# Record diagram labels once in standard segments and reuse original page assets.
labels=json.loads(Path('clausewitz/figure-labels.json').read_text(encoding='utf-8'))
for item in labels['figures']:
 fig=next(x for x in d['figures'] if x['id']==item['figure_id']);aid=fig['placement']['anchor_id'];anchor=next(x for x in d['segments'] if x['id']==aid)
 uid=item['figure_id']+'-labels';txt=item['source_text'];translated=txt.replace('reit. Art.','騎馬砲兵')
 loc={'source_id':'erara-first-edition','precision':'page','printed_page':item['printed_page'],'url':next(x['source_locations'][0]['url'] for x in d['assets'] if x['id']=='appendix-page-'+item['printed_page'])}
 seg={'id':uid,'section_id':anchor['section_id'],'kind':'figure_text','origin':'source','source_text':txt,'source_languages':['de'],'source_locations':[loc],'translation_ja':translated,'translation_status':'draft'}
 idx=next(i for i,x in enumerate(d['segments']) if x['id']==aid);d['segments'].insert(idx+1,seg);fig['text_segment_ids']=[uid];fig['description_ja']=fig['description_ja'].replace('図中文字の別単位化は作業中。','図中文字は画像を視認して別単位に転記。字母の位置・点・配置寸法は原画像で確認する。')
# Main-text diagram, with exact bytes and dimensions. This electronic image's rights stay distinct.
url='https://www.tha.de/~harsch/germanica/Chronologie/19Jh/Clausewitz/cla_k624.jpg';dest=Path('assets')/d['work_id']/'book06-ch24-diagram.jpg';dest.write_bytes(urllib.request.urlopen(url,timeout=30).read());im=Image.open(dest)
srcid='ba-kri6';soup=soups[srcid];n=soup.select_one('img[src="cla_k624.jpg"]');prior=n.find_previous('h3');anchor=node_to_seg[(srcid,id(prior))]
d['assets'].insert(0,{'id':'book06-ch24-diagram','status':'available','path':dest.as_posix(),'media_type':'image/jpeg','rights':{'status':'unknown','attribution':'Bibliotheca Augustana / Ulrich Harsch, 2005','note_ja':'原著の図は保護期間満了だが、この電子画像の再利用条件は未確認。'},'source_locations':[{'source_id':srcid,'precision':'block','url':url,'anchor':'24'}],'sha256':hashlib.sha256(dest.read_bytes()).hexdigest(),'bytes':dest.stat().st_size,'width':im.width,'height':im.height})
d['figures'].insert(0,{'id':'book06-ch24-figure','asset_id':'book06-ch24-diagram','caption_ja':None,'alt_ja':'第6篇第24章「側面作用」の配置図。','placement':{'anchor_type':'segment','anchor_id':anchor['id'],'position':'after'},'required':True,'text_segment_ids':[],'description_ja':'原文の図を保持。図中文字の転記と初版の図との照合は作業中。'})
class D(yaml.CSafeDumper):
 def ignore_aliases(self,x):return True
def st(d,v):return d.represent_scalar('tag:yaml.org,2002:str',v,style='|' if '\n' in v else '"')
D.add_representer(str,st);p.write_bytes(yaml.dump(d,Dumper=D,allow_unicode=True,sort_keys=False,width=100000).encode());print('kinds, notes, references, headings and 10 figures updated')
