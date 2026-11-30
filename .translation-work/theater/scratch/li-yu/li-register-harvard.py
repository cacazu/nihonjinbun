
from pathlib import Path
import urllib.parse as U
import sys,yaml,hashlib,json,shutil,copy,io
from yaml import SafeDumper
from PIL import Image
d=Path(sys.argv[1]); f=Path(sys.argv[2]); root=d/'release-assets'
manifest=d.parent/'li-yu-review-english'/'original-figures-archive-review'/'publication-candidates'/'li-harvard-publication-candidates.json'
h=lambda b:hashlib.sha256(b).hexdigest()
def read(p,digest):
 b=p.read_bytes(); assert h(b)==digest,(p,h(b)); return json.loads(b)
m=read(manifest,'1727adc5ea0b0964642b7483a9882d2604bff9bbeb96f2736470c0fbafeff917')
q=read(d/'li-fr-v5-inscriptions-087-099.json','988e0aa1a793f27070ae10ada57d1634fe9527066b9383de1b27c052e07c1e9d')
raw=f.read_bytes(); assert h(raw)=='35e2d204a6d1a40fb03c448a4147e7b2fe802846e0f051672f2d970b2919ee46'
doc=yaml.safe_load(raw); before=copy.deepcopy(doc)
by={x['id']:x for x in doc['segments']}
idx={p:{'087':'banana-couplet','092':'scroll-plaque','094':'album-plaque','096':'white-plaque','099':'autumn-plaque'}[f'{p:03d}'] for p in (87,92,94,96,99)}
source_id='harvard-1671-figures'; hr=m['assets'][0]['rights']
def src_loc(figure):
 return {'source_id':source_id,'precision':'region','source_sequence':figure['sequence'],'url':figure['source_url']}
def cad_loc(page):
 return {'source_id':'cadal-02097229','precision':'page','pdf_page':page,'url':f'https://archive.org/download/02097229.cn/02097229.cn.pdf#page={page}'}
def add(sid,parent,kind,source,ja,loc,issue=None):
 o={'id':sid,'section_id':parent['section_id'],'kind':kind,'origin':'source','source_text':source,'source_languages':['zh-Hant'],'source_locations':[loc],'translation_ja':ja,'translation_status':'draft' if source else 'partial'}
 if issue:o['issues']=[issue]
 doc['segments'].insert(doc['segments'].index(parent)+1,o); by[sid]=o;return o
doc['sources'].append({'id':source_id,'role':'primary','title':'閒情偶寄 十六卷 Harvard-Yenching Library 原刊図版','languages':['zh-Hant'],'url':m['assets'][0]['source_iiif_manifest'],'edition':'Harvard-Yenching Library中国清初木版本、刊年表示[1671?]。図版の出典。','contributor_ids':['li-yu'],'work_rights':{'status':'public_domain','note_ja':'清初の木版図。'},'transcription_rights':{'status':'public_domain','evidence_url':hr['policy_url'],'attribution':hr['credit'],'note_ja':'公開IIIFで原刊影印から図の範囲を切り抜いた。所蔵館の後援・推奨を意味しない。'}})
scope=doc['scope']; gap_ids=[]
for row in q['figures']:
 p=row['pdf_page']; key='li-fig-'+idx[p]
 sg=by[key+'-title']; labels=row['labels']; start=sg
 for j,label in enumerate(labels,1):
  target=key+'-label-'+f'{j:02}'
  existing_id=key+'-inscription'
  if label['type']=='inscription' and existing_id in by:
   if p==94: start=by[existing_id]; start['translation_ja']=label['ja']
   else: raise ValueError(f'Unexpected duplicate label {key}')
   continue
  stat=label['confidence']; source=label['source']
  if stat=='unreadable':
   text='図中の'+('印文' if label['type']=='seal' else '小字')+'は判読できない。'
   issue={'kind':'unreadable','status':'open','message_ja':label['location']+'の文字。原図に保持し、読みを補わない。'}
   start=add(target,start,'figure_text',None,text,cad_loc(p),issue); gap_ids.append(target); continue
  issue=None
  if stat=='medium':
   issue={'kind':'uncertain_translation','status':'open','message_ja':'小字の読みは有力候補。字画の一部がかすれ、確定できない。'}
  start=add(target,start,'figure_text',source,label['ja']+('〔釈読は未確定〕' if stat=='medium' else ''),cad_loc(p),issue)
 scope['included'].append({'source_id':'cadal-02097229','description_ja':f'PDF{p}頁の図中の書・題款を影印から翻刻。{row["note_ja"]}','segment_ids':[k for k in by if k.startswith(key+'-') and not k.endswith('-title')]})
stele=next(a for a in m['assets'] if a['id']=='li-fig-stele-plaque'); sg=by[stele['anchor_id']]
stele_title=add('li-fig-stele-plaque-title',sg,'figure_text','碑文額','図　碑文のような扁額',src_loc(stele))
add('li-fig-stele-plaque-inscription',stele_title,'figure_text','芥子園','芥子園（庭園の名）。',src_loc(stele))
for dct in m['assets']:
 key=dct['id']; anchor=dct['anchor_id']; assetid='asset-'+key
 assert Path(dct['local_path']).resolve()==(manifest.parent/dct['file']).resolve()
 path=(root/dct['recommended_repository_path']).resolve(); assert path.is_relative_to((root/'assets'/'xianqing-ouji-zh-ja').resolve()) and path.name==key+'.jpg'
 incoming=Path(dct['local_path']).read_bytes(); assert h(incoming)==dct['sha256'] and len(incoming)==dct['bytes']
 with Image.open(io.BytesIO(incoming)) as im:
  assert im.format=='JPEG' and im.size==(dct['width'],dct['height'])
 if path.exists(): assert h(path.read_bytes())==dct['sha256']
 else:
  path.parent.mkdir(parents=True,exist_ok=True)
  with path.open('xb') as fp: fp.write(incoming)
 assert h(path.read_bytes())==dct['sha256']
 rights=dct['rights']; assert rights['status']=='public_domain'
 crop={'unit':'pixel',**dict(zip(('x','y','width','height'),dct['source_iiif_region_xywh']))}
 source=src_loc(dct); source['crop']=crop
 asset={'id':assetid,'status':'available','path':dct['recommended_repository_path'],'media_type':'image/jpeg',
        'rights':{'status':'public_domain','evidence_url':rights['commons_copy'].replace('閒情偶寄','%E9%96%92%E6%83%85%E5%81%B6%E5%AF%84'),'attribution':rights['credit'],'note_ja':rights['note_ja']+' 根拠：'+rights['policy_url']},'source_locations':[source],
        'sha256':dct['sha256'],'bytes':dct['bytes'],'width':dct['width'],'height':dct['height'],'processing':[{'kind':'crop','description_ja':dct['crop_ja'],'crop':crop}]}
 doc.setdefault('assets',[]).append(asset)
 cid=key+'-title' if key+'-title' in by else anchor
 fig={'id':key,'asset_id':assetid,'caption_ja':dct['title_ja'],'alt_ja':dct['alt_ja'],'placement':{'anchor_type':'segment','anchor_id':cid,'position':'after'},'required':True,'caption_segment_ids':[cid],'text_segment_ids':[k for k in by if k.startswith(key+'-') and k!=cid],'description_ja':dct['cadal_comparison']['visual_observation_ja']}
 doc.setdefault('figures',[]).append(fig)
 for i in by[anchor].get('issues',[]):
  if i['kind']=='missing_source':
   i['status']='resolved'; i['message_ja']='PG電子底本は図題のみ。CADALの実頁で別本の図を確認し、権利表記のあるHarvard刊本の同図を掲載。'
 if key=='li-fig-stele-plaque':
  fig['description_ja']='Harvard本の「碑文額」。「芥子園」とある。CADAL本の「手卷額（天半朱霞）」とは異なる独立した図。'
for i in (3,4,6):
 scope['known_gaps'][i]['description_ja']=scope['known_gaps'][i]['description_ja'].split('。')[0]+'。同じ図のHarvard-Yenching Library所蔵木版本の原図を掲載。'
scope['known_gaps'].append({'source_id':'cadal-02097229','description_ja':'聯匾図の一部の押印・小字は明確に読めない。絵の文字を創作せず、見える刻痕だけを画像及び不読表示に残す。','segment_ids':gap_ids})
front=[
('fm-rule-4','戒めの趣旨をことさらに言葉に出すことはしない。','人を励まし戒めるその意図は、決して直接には口にしない。'),
('fm-rule-5','他人がすでに言った文句','他人がすでに口にした文句'),
('fm-rule-6','後の世の出来事が常識から外れていても、根拠にと先人の一字を借りはしない。','ここに述べる事柄が常識外れでも、裏づけのために先人の一字を借りはしない。'),
('fm-rule-6','どの題目にも漏れのないことを求め、ひとことごとに完璧を要求なさらないよう願いたい。','どの題目にも漏れがないよう、ひとことごとに完全であるよう、求めないでいただきたい。')]
for k,x,y in front:
 sg=by[k]; assert sg['translation_ja'].count(x)==1,(k,x); sg['translation_ja']=sg['translation_ja'].replace(x,y)
sg=by['fm-rule-5']; assert '人所既言者' in sg['source_text']; sg['source_text']=sg['source_text'].replace('人所既言者','人口所既言者').replace('〔字未確定〕','〔字不鮮明、唾か〕')
sg['issues'][0]['message_ja']='影印27頁末の「嚼前人…餘」の中間一字は紙面不鮮明。「唾」が有力だが確字ではない。意味は前後から補った。'
assert all(by[x['id']]['source_text']==x['source_text'] for x in before['segments'] if x['id']!='fm-rule-5')
class D(SafeDumper):
 def ignore_aliases(self,data):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
D.add_representer(str,lambda d,s:d.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s else '"'))
data=yaml.dump(doc,Dumper=D,allow_unicode=True,sort_keys=False,width=100000); assert yaml.safe_load(data)==doc
f.write_text(data,encoding='utf8',newline='\n'); print(h(f.read_bytes()),len(doc['segments']),len(doc['figures']),len(doc['assets']),len(gap_ids))
