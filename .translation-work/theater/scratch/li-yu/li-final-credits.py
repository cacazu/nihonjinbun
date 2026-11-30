
from pathlib import Path
from datetime import datetime,timezone
import sys,yaml,hashlib,re,copy
from yaml import SafeDumper
sys.path.insert(0,str(Path(__file__).resolve().parents[5]/'book-sources'/'translated-yaml'/'scripts'))
from translation_yaml import content_hash,validate_document
f=Path(sys.argv[1]); scratch=Path(sys.argv[2]); root=scratch/'release-assets'
raw=f.read_bytes(); h=lambda x:hashlib.sha256(x).hexdigest()
assert h(raw)=='c7eeafbd3d1ca4c320bdb257e1e5ba476c17b89738640398d9656c5f645821d7',h(raw)
doc=yaml.safe_load(raw); old=copy.deepcopy(doc); a=doc['segments']; by={s['id']:s for s in a}
vols=[(1,36,'一','將舒','陶長'),(2,4,'二','將開','信斯'),(2,56,'三','將榮',''),
(3,4,'四','將舒','陶長'),(3,66,'五','將芬',''),(4,4,'六','將芳','漱六'),(4,57,'七','將蟠',''),
(5,5,'八','將舒','陶長'),(5,67,'九','將開','信斯'),(6,4,'十','將華','莊南'),(6,53,'十一','將芬',''),
(7,6,'十二','將芳','漱六'),(7,71,'十三','將舒','陶長'),(8,7,'十四','將華','莊南'),(8,59,'十五','將華','莊南'),(8,119,'十六','將蟠','')]
people={'將舒':('li-jiangshu','李将舒'),'將開':('li-jiangkai','李将開'),'將榮':('li-jiangrong','李将栄'),
'將芬':('li-jiangfen','李将芬'),'將芳':('li-jiangfang','李将芳'),'將蟠':('li-jiangpan','李将蟠'),'將華':('li-jianghua','李将華')}
def cfg(i,j,s,r):return {'id':i,'name_ja':j,'name_original':s,'roles':[r]}
doc['metadata']['contributors'].append(cfg('shen-xinyou','沈心友','沈心友','editor'))
for name,(pid,ja) in people.items():doc['metadata']['contributors'].append(cfg(pid,ja,'李'+name,'editor'))
handled={}
for n,(vol,p,cn,name,zi) in enumerate(vols,1):
 toc=f'mg-v{n:02d}'; at=a.index(by[toc+'-list'])+1
 sid=f'cadal-020972{24+vol:02d}'; url=f'https://archive.org/download/{sid.split("-")[1]}.cn/{sid.split("-")[1]}.cn.pdf#page={p}'
 assert p==by[toc+'-list']['source_locations'][0]['pdf_page_end']+1
 assert next(z for z in doc['sources'] if z['id']==sid)['sha256']==h((scratch/(sid.split('-')[1]+'.cn.pdf')).read_bytes())
 nameid,jname=people[name]
 ruby=zi if n!=12 else '〔潄・漱の字形不鮮明〕六'
 jzi={'陶長':'陶長','信斯':'信斯','漱六':'漱六','莊南':'荘南','':''}[zi]
 e=f'『閑情偶寄』巻{cn}の本文扉。湖上の笠翁・李漁が著し、娘婿の沈心友（因伯）と子の{jname}'+(f'（{jzi}）' if jzi else '')+'が共同で校訂した。'
 if n==12:e+=' 「漱」はこの紙面で不鮮明のため、巻六の署名で補って読んだ。'
 st=f'閒情偶寄卷之{cn}\n湖上笠翁李漁著\n壻沈心友因伯　男{name}{ruby}　仝訂'
 loc={'source_id':sid,'precision':'page','pdf_page':p,'url':url}
 sg={'id':toc+'-imprint','section_id':toc,'kind':'paragraph','origin':'source','source_kind':'volume_title_and_credits',
 'source_text':st,'source_languages':['zh-Hant'],'source_locations':[loc],'translation_ja':e,'translation_status':'reviewed'}
 if n==12:
  sg['source_variants']=[{'kind':'comparison','text':'男將芳漱六','source_locations':[{'source_id':'cadal-02097228','precision':'page','pdf_page':4,'url':'https://archive.org/download/02097228.cn/02097228.cn.pdf#page=4'}],'description_ja':'明瞭な巻六扉により、巻十二の潰れた字を「漱」と補読。』と表示せず、版面の不鮮明を明示。'.replace('。』と表示せず、版面の不鮮明を明示。','。')}]
 a.insert(at,sg); by[sg['id']]=sg
 handled.setdefault(sid,[]).append(sg['id'])
for sid,ids in handled.items():
 doc['scope']['included'].append({'source_id':sid,'segment_ids':ids,'description_ja':'巻首本文扉の刊本名義を独自翻刻し、各巻目次の末に添えた。李漁と共同校訂者の表示であり、無署名の欄外評の作者を示さない。'})
by['mg-original-toc-intro']['translation_ja']+=' 各巻の末に、原刊の本文扉に見える著者・共同校訂者の名義を添えた。ここに名があることを根拠に、巻中の無署名の欄外評をその人の執筆とみなすことはできない。'
corrections={'li-fig-lattice':'縦の桟と横の桟が交互に並ぶ原図。','li-fig-diagonal':'斜めの桟が山形に並ぶ原図。','li-fig-waves':'梅花模様と波形の桟を組み合わせた原図。'}
for fig in doc['figures']:
 if fig['id'] in corrections:
  assert fig['caption_segment_ids']==[fig['placement']['anchor_id']]
  assert by[fig['placement']['anchor_id']]['kind']=='heading'
  fig['caption_segment_ids']=[]
  fig['caption_ja']=corrections[fig['id']]
doc['provenance']['review_coverage']['original_volume_title_credits']=16
now=datetime.now(timezone.utc).isoformat(timespec='seconds').replace('+00:00','Z')
doc['workflow']['full_review']['completed_at']=now
doc['workflow']['full_review']['content_sha256']=content_hash(doc)
assert all(by[z['id']]['source_text']==z['source_text'] for z in old['segments'])
assert len(doc['figures'])==len(doc['assets'])==20
for xyz in old['figures']:
 if xyz['id'] not in corrections:assert xyz==next(r for r in doc['figures'] if r['id']==xyz['id'])
errors=validate_document(doc,root);assert not errors,errors
class D(SafeDumper):
 def ignore_aliases(self,data):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
D.add_representer(str,lambda d,s:d.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s else '"'))
out=yaml.dump(doc,Dumper=D,allow_unicode=True,sort_keys=False,width=100000); assert yaml.safe_load(out)==doc
f.write_text(out,encoding='utf8',newline='\n')
print('FINAL',h(f.read_bytes()),doc['workflow']['full_review']['content_sha256'],len(a),f.stat().st_size,now)
print('PARTS',len([x for x in a if re.fullmatch('s[0-9]{4}a?',x['id'])]),'toc',len(vols),'refs',len(doc['references']),'notes',len(doc['notes']),'figs',len(doc['figures']),sum(z['bytes'] for z in doc['assets']))
