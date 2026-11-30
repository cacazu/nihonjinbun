
from pathlib import Path
import sys,yaml,hashlib,json,io,copy
from yaml import SafeDumper
from PIL import Image
d=Path(sys.argv[1]); f=Path(sys.argv[2]); root=d/'release-assets'
manifest=d.parent/'li-yu-review-english'/'original-figures-archive-review'/'publication-candidates'/'li-nlc-publication-candidates.json'
h=lambda b:hashlib.sha256(b).hexdigest()
b=manifest.read_bytes(); assert h(b)=='7d2bd7403504860564fd98f1c90aa28de63ba84f651f2a79e2183084e5573915'
m=json.loads(b); raw=f.read_bytes()
assert h(raw)=='d37ab16e6afb1dcedcfdb981eac3b5669f5be767bdceab617f3580b7d291fd09'
doc=yaml.safe_load(raw); old=copy.deepcopy(doc)
by={x['id']:x for x in doc['segments']}
rr=m['assets'][0]['rights']; src='nlc-892-v05-figures'
doc['sources'].append({'id':src,'role':'primary','title':'閑情偶寄　第五冊（中国国家図書館所蔵・翼聖堂本）','languages':['zh-Hant'],'url':rr['commons_copy'],'sha256':m['assets'][0]['source_pdf_sha256'],'edition':'中国国家図書館 善本書号16866、翼聖堂 清康熙年間刊。図版の出典。','contributor_ids':['li-yu'],'work_rights':{'status':'public_domain','note_ja':'清刊木版本の版画。'},'transcription_rights':{'status':'public_domain','evidence_url':rr['rights_url'],'attribution':rr['credit'],'note_ja':rr['note_ja']}})
def src_loc(a):return {'source_id':src,'precision':'page','pdf_page':a['source_pdf_page'],'url':a['source_url']}
def add(parent,k,t,j,loc,issue=None):
 x={'id':k,'section_id':parent['section_id'],'kind':'figure_text','origin':'source','source_text':t,'source_languages':['zh-Hant'],'source_locations':[loc],'translation_ja':j,'translation_status':'draft' if t else 'partial'}
 if issue:x['issues']=[issue]
 doc['segments'].insert(doc['segments'].index(parent)+1,x); by[k]=x; return x
for a in m['assets']:
 key=a['id']; anchor=a['anchor_id']; path=(root/a['recommended_repository_path']).resolve()
 assert path.parent==(root/'assets'/'xianqing-ouji-zh-ja').resolve() and path.name==key+'.jpg'
 assert Path(a['local_path']).resolve()==(manifest.parent/a['file']).resolve()
 b=Path(a['local_path']).read_bytes(); assert h(b)==a['sha256'] and len(b)==a['bytes']
 with Image.open(io.BytesIO(b)) as im: assert im.format=='JPEG' and im.size==(a['width'],a['height'])
 if path.exists(): assert h(path.read_bytes())==a['sha256']
 else:
  with path.open('xb') as fp:fp.write(b)
 loc=src_loc(a)
 rights=a['rights']; assert rights['status']=='public_domain'
 crop={'unit':'pixel',**dict(zip(('x','y','width','height'),a['source_pdf_crop_xywh']))}
 asset={'id':'asset-'+key,'status':'available','path':a['recommended_repository_path'],'media_type':'image/jpeg','rights':{'status':'public_domain','evidence_url':rights['rights_url'],'attribution':rights['credit'],'note_ja':rights['note_ja']},
 'source_locations':[loc], 'sha256':a['sha256'],'bytes':a['bytes'],'width':a['width'],'height':a['height'],'processing':[{'kind':'crop','description_ja':a['crop_ja']+f' PDFを{a["dpi"]}dpiで読んだ時の座標。','crop':crop}]}
 doc['assets'].append(asset)
 cid=key+'-title'
 if key=='li-fig-stone-plaque':
  title=add(by[anchor],cid,'石光匾','図　石光の扁額',loc)
  main=add(title,key+'-inscription','〔木偏の一字未確定〕雲谷','雲谷〔第一字は未確定〕。',loc,
  {'kind':'uncertain_translation','status':'open','message_ja':'地の白い文字のうち「雲谷」は判読可。右端の一字は棲に見えるが、確証なく未確定とする。'})
  label=add(main,key+'-signature',None,'図中左寄りの小字は判読できない。',loc,
  {'kind':'unreadable','status':'open','message_ja':'岩に見立てた額の左部にある小字。透かしと濃淡が重なり不読。'})
  doc['scope']['known_gaps'][-1]['segment_ids'].append(label['id'])
 else:
  by[cid]['source_locations'].append(loc)
  for sg in [x for x in by.values() if x['id'].startswith(key+'-label-') and x.get('source_text')]:
   sg['source_locations'].append(loc)
 fig={'id':key,'asset_id':asset['id'],'caption_ja':None,'alt_ja':a['alt_ja'],'placement':{'anchor_type':'segment','anchor_id':cid,'position':'after'},'required':True,'caption_segment_ids':[cid],
 'text_segment_ids':[k for k in by if k.startswith(key+'-') and k!=cid],'description_ja':a['cadal_comparison']['visual_observation_ja']}
 doc['figures'].append(fig)
doc['figures'].sort(key=lambda f:doc['segments'].index(by[f['placement']['anchor_id']]))
known=doc['scope']['known_gaps']; known[5]['description_ja']='「聯匾第四」ではCADALで確かめた図と、比較した木版本だけが載せる図を区別して掲載。碑文額はHarvard本、手卷額・石光匾・秋葉匾は国家図書館本。図の一部の小字と印文は不読として明記。'
assert len(doc['figures'])==len(doc['assets'])==20
assert all(by[x['id']]['source_text']==x['source_text'] for x in old['segments'])
class D(SafeDumper):
 def ignore_aliases(self,data):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
D.add_representer(str,lambda d,s:d.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s else '"'))
data=yaml.dump(doc,Dumper=D,allow_unicode=True,sort_keys=False,width=100000); assert yaml.safe_load(data)==doc
f.write_text(data,encoding='utf8',newline='\n'); print(h(f.read_bytes()),len(doc['segments']),len(doc['assets']))
