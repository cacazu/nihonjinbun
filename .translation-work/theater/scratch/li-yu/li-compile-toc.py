
from pathlib import Path
import sys,yaml,hashlib,json,copy
from yaml import SafeDumper
d=Path(sys.argv[1]); f=Path(sys.argv[2]); write='--write' in sys.argv[3:]
base_ref={
 1:(1,34,35),2:(2,2,3),3:(2,53,55),4:(3,2,3),5:(3,64,65),6:(4,2,3),7:(4,55,56),8:(5,2,4),9:(5,64,66),10:(6,2,3),11:(6,51,52),12:(7,2,5),13:(7,67,70),14:(8,2,6),15:(8,57,58),16:(8,115,118)
}
file_meta={
 1:(94,'785bdab73b6920495f33238b77c0aaf952dc99f4a65f0cff4bd1363941eb089a'),
 2:(107,'6d2e38c72469c9e9e944c1d12367160e840eff2c0574b1fb7fd972eb61880bf0'),
 3:(106,'58512e2b6c9942aff8786d101d7a5a2e0d1fd68b2914f223fcde1750218db964'),
 4:(130,'5acdc727073a8c1c79c07be212e4e7fa69ee96b66e62cc4de5c8554b9a8c0b5b'),
 5:(113,'3d6d8f63e41129eb9f3b147f86b41482b54c7f2c398bffa3cf3ad3fc869bfb53'),
 6:(87,'72a576d51c4a51a86fc38e27b24baa82c0439ae9b84117447bc514f1b7030c4d'),
 7:(118,'863244174c125d69a53cb4c25dcf79937b8ff73db423c490fbd27904faeebaed'),
 8:(167,'c3eff46f6dbe5c06e50e97af8308974106d9360572c6cc9071a1be5551bf16bc')
}
def id_(phys):return f'cadal-020972{24+phys:02d}'
def file_url(phys):
 fn=id_(phys).split('-')[1]+'.cn'
 return f'https://archive.org/download/{fn}/{fn}.pdf'
h=lambda b:hashlib.sha256(b).hexdigest()
raw=f.read_bytes(); doc=yaml.safe_load(raw); orig=copy.deepcopy(doc)
by={x['id']:x for x in doc['segments']}; assert 'mg-v01' not in {x['id'] for x in doc['sections']}
inputs=[
 ('li-toc-original-vol-01.json',None),
 ('li-voltoc-drama.json','30a4dccd35b8fdb8c7889d31526a476bf9978588619cc22936df846c90db9a9b'),
 ('li-toc-original-vol-04-05.json','3dc1229f7116d04096bc5a39a13a0b60a4579dbe06eae173db988a72047eda48'),
 ('li-voltoc-fr.json','00bfd52a126957cbf13b63e5ab5badaf78074d1feff34419f3bd27ecd09550c5'),
 ('li-voltoc-parent-08-09.json','5a64060040d6b3715a6945e6f3924eb94392bc007f2d40d78e101c61f37e0137'),
 ('li-voltoc-de.json','a9d695be197a7575d4a6efc92a8c461098d1fd5187b98b710f16695a228bac4c'),
 ('li-voltoc-english.json','6a7665f6e54a155fad7e5dd8349b8ab7c6470b5cef96dbc6248ea9e04f247471'),
 ('li-voltoc-parent-14-16.json','42760802d28dfba19861d5b7769631b8dc24fab120d80e220a6c4477cf0f203f'),
]
rows={}
for name, expected in inputs:
 p=d/name
 if not p.is_file(): print('pending',name); continue
 b=p.read_bytes(); assert not expected or h(b)==expected,(name,h(b))
 for row in json.loads(b):
  n=row[0]; assert n in base_ref and n not in rows,(name,n)
  rows[n]=row
if write: assert set(rows)==set(base_ref),(sorted(rows),sorted(set(base_ref)-set(rows)))
sections=doc['sections']; segments=doc['segments']; refs=doc.setdefault('references',[])
for n,(pages,digest) in file_meta.items():
 idg=id_(n); file=idg.split('-')[1]+'.cn.pdf'; assert h((d/file).read_bytes())==digest,(file,digest)
 if any(x['id']==idg for x in doc['sources']):continue
 url=file_url(n)
 doc['sources'].append({'id':idg,'role':'primary','title':f'閒情偶寄　第{n}冊（CADAL {idg.split("-")[1]}）','languages':['zh-Hant'],'url':url,'edition':f'北京大学図書館所蔵清刊本、CADAL公開影印第{n}冊（PDF{pages}頁）。巻頭目次の独自翻刻と翻訳用。','sha256':digest,'contributor_ids':['li-yu'],
 'work_rights':{'status':'public_domain','note_ja':'清代の李漁の著作（原書の刊本目次）。'},
 'transcription_rights':{'status':'public_domain','evidence_url':'https://archive.org/details/'+file[:-4],'note_ja':'紙面からの独自翻刻。影印は本文資料としてリンクし、画像は転載しない。'}})
def section(k,parent,kind,origin='source'):
 sections.append({'id':k,'parent_id':parent,'kind':kind,'heading_segment_ids':[k+'-head'],'origin':origin})
def seg(ident,k,kind,text,ja,location):
 return {'id':ident,'section_id':k,'kind':kind,'origin':'source' if text is not None else 'translator','source_text':text,
         'source_languages':['zh-Hant'] if text is not None else [],'source_locations':[location] if location else [],
         'translation_ja':ja,'translation_status':'draft'}
section('mg-original-toc',None,'chapter','translator')
segments.append(seg('mg-original-toc-head','mg-original-toc','heading',None,'原刊各巻目次',None))
segments.append(seg('mg-original-toc-intro','mg-original-toc','paragraph',None,'清刊の巻頭にある全16巻の目次を、刊本の順で集めた。本文の見出しと異なる箇所も、目次に現れるとおり残した。本文と対応する項目には参照を付けた。各巻の原図や本文は重複掲載しない。',None))
for n,row in sorted(rows.items()):
 n,src,p,q,title0,title1,text0,text1,labels=row[:9]
 phys,p0,q0=base_ref[n]; assert p==p0 and q==q0 and src==id_(phys),(n,src,p,q,base_ref[n])
 o=text0.splitlines(); j=text1.splitlines(); assert len(o)==len(j)==len(labels),(n,len(o),len(j),len(labels))
 k=f'mg-v{n:02d}'; section(k,'mg-original-toc','section')
 loc={'source_id':src,'precision':'page','pdf_page':p,'pdf_page_end':q,'url':file_url(phys)+f'#page={p}'}
 segments.append(seg(k+'-head',k,'heading',title0,title1,loc))
 segments.append(seg(k+'-list',k,'list_item',text0,text1,loc))
 pos0=pos1=0; count=0
 for jn,(a,b,c) in enumerate(zip(o,j,labels,strict=True),1):
  if c:
   assert isinstance(c,str) and c in by,(n,jn,c)
   assert a and b,(n,jn,a,b)
   refs.append({'id':f'ref-{k}-{jn:02d}','kind':'cross_reference','origin':'translator','from':{'segment_id':k+'-list','source_span':{'start':pos0,'end':pos0+len(a),'exact':a},'translation_span':{'start':pos1,'end':pos1+len(b),'exact':b}},'to':{'type':'segment','id':c},'status':'verified'})
   count+=1
  pos0+=len(a)+1;pos1+=len(b)+1
 assert pos0==len(text0)+1 and pos1==len(text1)+1,(n,'format')
 print('toc',n,src,p,q,len(o),count)
 doc['scope']['included'].append({'source_id':src,'description_ja':f'PDF{p}–{q}頁の第{n}巻巻頭目次。木版本の項目順・表記を保持し、対応する本文へリンク。','section_ids':[k]})
assert doc['segments'][:len(orig['segments'])]==orig['segments']
class D(SafeDumper):
 def ignore_aliases(self,data):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
D.add_representer(str,lambda d,s:d.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s else '"'))
text=yaml.dump(doc,Dumper=D,allow_unicode=True,sort_keys=False,width=100000);assert yaml.safe_load(text)==doc
if write: f.write_text(text,encoding='utf8',newline='\n')
print('Total',len(rows),'volumes',len(segments),'segments',len(refs),'refs',h(text.encode()),write)
