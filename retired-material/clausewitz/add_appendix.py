from pathlib import Path
import yaml,json,hashlib,shutil,urllib.request
from xml.etree import ElementTree as E
p=Path('translations/clausewitz/vom-kriege-de-ja.yaml');d=yaml.safe_load(p.read_text(encoding='utf-8'));j=json.loads(Path('clausewitz/appendix-source.json').read_text(encoding='utf-8'))
sid='dta-1834-volume3';imgsid='erara-first-edition'
d['sources'].extend([{'id':sid,'role':'primary','title':'Vom Kriege. Dritter Theil. — Deutsches Textarchiv / TextGrid','languages':['de'],'url':j['source_url'],'edition':j['edition'],'work_rights':{'status':'public_domain','note_ja':'1834年原著。'},'transcription_rights':{'status':'licensed','license_id':'CC-BY-4.0','license_url':'https://creativecommons.org/licenses/by/4.0/','evidence_url':j['source_landing_url'],'attribution':'TextGrid Repository (2025). Clausewitz, Carl von. Vom Kriege. Corpus of Literary Modernity (Kolimo+) / Deutsches Textarchiv','note_ja':j['rights_note_ja']},'sha256':j['source_sha256'],'description_ja':'本文第7・8篇の底本とは区別し、第3分冊付録と前付の初版翻刻として使用。','page_inventory':[{'location':{'source_id':sid,'precision':'page','printed_page':x['printed_page'],'anchor':x['facs']},'role':'appendix'} for x in j['page_inventory']]},{'id':imgsid,'role':'comparison','title':'Vom Kriege — 初版全3分冊、ETH-Bibliothek Zürich所蔵','languages':['de'],'url':'https://www.e-rara.ch/zut/content/titleinfo/20498226','edition':'Berlin: Ferdinand Dümmler, 1832–1834. ETH-Bibliothek Zürich, Rar 33843: 1-3.','work_rights':{'status':'public_domain','license_id':'PDM-1.0','license_url':'https://creativecommons.org/publicdomain/mark/1.0/','evidence_url':'https://www.e-rara.ch/zut/content/titleinfo/20498226'},'transcription_rights':{'status':'public_domain','license_id':'PDM-1.0','license_url':'https://creativecommons.org/publicdomain/mark/1.0/','evidence_url':'https://www.e-rara.ch/zut/content/titleinfo/20498226','attribution':'ETH-Bibliothek Zürich, Rar 33843: 1-3, https://doi.org/10.3931/e-rara-73563'},'description_ja':'付録の図掲載頁と末尾604番を比較。全頁を原刊画像と照合したとは表示しない。'}])
d['scope']['included'].append({'source_id':sid,'description_ja':'第3分冊付録、原刊203–386頁。軍事教育の概要、軍隊の有機的編制、戦術・戦闘理論の計画と指針604項。'})
d['sections'].append({'id':'appendices','parent_id':None,'kind':'editorial_group','origin':'editorial','label_ja':'付録','heading_segment_ids':[]})
for sec in j['sections']:
 d['sections'].append({'id':sec['id'],'parent_id':sec['parent_id'] or 'appendices','kind':'section','origin':'source','heading_segment_ids':[u['id'] for u in j['units'] if u['section_id']==sec['id'] and u['kind']=='heading']})
for idx,u in enumerate(j['units']):
 loc={'source_id':sid,'precision':'block','printed_page':u['start']['printed_page'],'printed_page_end':u['end']['printed_page'],'xpath':u['xpath'],'source_sequence':idx+1,'anchor':u['start']['facs']}
 x={'id':u['id'],'section_id':u['section_id'],'kind':u['kind'],'origin':'source','source_text':u['source_text'],'source_languages':['de'],'source_locations':[loc],'translation_ja':None,'translation_status':'pending','attributions':[{'voice':'author','contributor_id':'clausewitz'}]}
 if u.get('digital_corrections_not_silently_adopted'):
  x['issues']=[{'kind':'uncertain_translation','status':'open','message_ja':'電子版に校訂案があるが原文はsicを保持。翻訳時に文脈で確認する。'+json.dumps(u['digital_corrections_not_silently_adopted'],ensure_ascii=False)}]
 if u['id']=='appendix-unit-1145':x['issues']=[{'kind':'uncertain_translation','status':'open','message_ja':'TEI末尾のJ.は比較したe-rara初版386頁には見えない。原文欄に保持し、著者署名と断定しない。'}]
 d['segments'].append(x)
 if u['kind']=='note_body':
  nid='appendix-author-note-1';d['notes'].append({'id':nid,'origin':'author','label':u['label'],'body':[{'segment_id':u['id']}],'form':'footnote','contributor_id':'clausewitz','source_locations':[loc]});d['references'].append({'id':'appendix-author-callout-1','kind':'note','origin':'source','from':{'segment_id':u['parent_unit_id']},'to':{'type':'note','id':nid},'status':'verified','description_ja':'TEIの親段落中のnote要素に対応。注番号の本文への自動挿入はしない。'})
d['provenance']['appendix_normalization_ja']=j['normalization_ja']
assetdir=Path('assets/clausewitz-vom-kriege');assetdir.mkdir(parents=True,exist_ok=True);d['assets']=[];d['figures']=[]
for im in j['images']:
 dest=assetdir/im['file'];shutil.copyfile(Path('clausewitz')/im['file'],dest);aid='appendix-page-'+im['printed_page']
 d['assets'].append({'id':aid,'status':'available','path':dest.as_posix(),'media_type':'image/jpeg','rights':{'status':'public_domain','license_id':'PDM-1.0','license_url':'https://creativecommons.org/publicdomain/mark/1.0/','attribution':im['attribution'],'evidence_url':im['evidence_url']},'source_locations':[{'source_id':imgsid,'precision':'page','printed_page':im['printed_page'],'url':im['url']}],'sha256':hashlib.sha256(dest.read_bytes()).hexdigest(),'bytes':dest.stat().st_size,'width':im['width'],'height':im['height']})
# Locate standalone TEI figures relative to original unit order, not inferred page starts.
root=E.parse('clausewitz/volume3.xml').getroot();ns={'tei':'http://www.tei-c.org/ns/1.0'};allnodes=list(root.iter());positions={id(n):i for i,n in enumerate(allnodes)}
def getnode(xpath):return root.find('./'+xpath.split('/',2)[2],ns)
for fig in j['figures']:
 anchor=fig['parent_unit_id']
 if not anchor:
  node=getnode(fig['xpath']);pos=positions[id(node)];prior=[u for u in j['units'] if positions[id(getnode(u['xpath']))]<pos];anchor=prior[-1]['id']
 d['figures'].append({'id':fig['id'],'asset_id':'appendix-page-'+fig['location']['printed_page'],'caption_ja':None,'alt_ja':f"付録、原刊{fig['location']['printed_page']}頁の配置図。図を含む原刊頁の全体画像。",'placement':{'anchor_type':'segment','anchor_id':anchor,'position':'after'},'required':True,'text_segment_ids':[],'description_ja':fig['note_ja']+' 同頁の複数図は同一の原刊頁画像を参照。図中文字の別単位化は作業中。'})
d['scope']['known_gaps']=[{'description_ja':'全篇の逐次翻訳中。未訳単位はtranslation_status: pending。翻訳途中であり原典欠損ではない。'},{'source_id':sid,'description_ja':'付録の電子翻刻にsic/corrの異同8件と、末尾J.の疑義がある。原文欄は保持し翻訳時に確認する。'},{'description_ja':'全篇の原注リンク・図中文字・前付標題と原刊目次の収録確認を進行中。第3分冊編者序文も追加対象。'}]
class D(yaml.CSafeDumper):
 def ignore_aliases(self,x):return True
def st(d,v):return d.represent_scalar('tag:yaml.org,2002:str',v,style='|' if '\n' in v else '"')
D.add_representer(str,st);p.write_bytes(yaml.dump(d,Dumper=D,allow_unicode=True,sort_keys=False,width=100000).encode());print('segments',len(d['segments']),'sections',len(d['sections']),'figures',len(d['figures']))
