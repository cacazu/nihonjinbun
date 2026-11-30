
from pathlib import Path
import sys,yaml,json,hashlib,copy
from yaml import SafeDumper
d=Path(sys.argv[1]); f=Path(sys.argv[2]); cfg=json.loads((d/'li-figures-manifest.json').read_bytes()); edits=json.loads((d/'li-front-qa-yu.json').read_bytes())
h=lambda b:hashlib.sha256(b).hexdigest()
raw=f.read_bytes(); assert h(raw)==cfg['before']==edits['before']
doc=yaml.safe_load(raw); original=copy.deepcopy(doc)
by={x['id']:x for x in doc['segments']}; refs=doc.setdefault('references',[])
books={}
for b in cfg['books']:
 n=b['n']; i=b['id']; suffix=i.split('-')[-1]+'.cn'; url=f'https://archive.org/download/{suffix}/{suffix}.pdf'
 assert h((d/(suffix+'.pdf')).read_bytes())==b['sha']
 assert not any(x['id']==i for x in doc['sources'])
 source={'id':i,'role':'primary','title':f'閒情偶寄　第{n}冊（CADAL {suffix[:-3]}）','languages':['zh-Hant'],'url':url,'edition':f'北京大学図書館所蔵清刊本、CADAL公開影印第{n}冊（PDF{b["pages"]}頁）。','sha256':b['sha'],'contributor_ids':['li-yu'],'work_rights':{'status':'public_domain','note_ja':'清代の李漁の著作・版画。'},'transcription_rights':{'status':'public_domain','evidence_url':f'https://archive.org/details/{suffix}','note_ja':'図題・図版の位置と文字を影印から確認し、文字は独自に翻刻。ここではCADAL影印ファイルを転載しない。'}}
 doc['sources'].append(source);books[n]=source
def loc(n,p,q=None):
 b=books[n]; z={'source_id':b['id'],'precision':'page','pdf_page':p,'url':b['url']+f'#page={p}'}
 if q and p!=q:z['pdf_page_end']=q
 return z
for item in cfg['current']:
 i,n,pp,anchor,src,ja,alt=item
 sg=by[anchor]; sg['source_locations'].append(loc(n,pp[0],pp[-1]))
 if src: sg.setdefault('source_variants',[]).append({'kind':'comparison','text':src,'source_locations':[loc(n,pp[0])],'description_ja':'CADAL影印に見える図題。'})
for item in cfg['extra']:
 i,n,pp,anchor,src,ja,alt,*lettering=item
 sg=by[anchor]; at=doc['segments'].index(sg)+1
 def seg(ident,src,ja):
  return {'id':ident,'section_id':sg['section_id'],'kind':'figure_text','origin':'source','source_text':src,'source_languages':['zh-Hant'],'source_locations':[loc(n,pp[0],pp[-1])],'translation_ja':ja,'translation_status':'draft'}
 more=[seg(i+'-title',src,'図　'+ja)]
 if lettering: more.append(seg(i+'-inscription',*lettering))
 doc['segments'][at:at]=more
for k,x,y in edits['front']:
 seg=by[k]; t=seg['translation_ja']; assert t.count(x)==1,(k,x,t.count(x));seg['translation_ja']=t.replace(x,y)
assert all(next(v for v in doc['segments'] if v['id']==x['id'])['source_text']==x['source_text'] for x in original['segments'])
scope=doc['scope']; scope['included'].extend([
 {'source_id':books[5]['id'],'description_ja':'窓欄（巻八）と聯匾（巻九）の挿図を計17種19頁で照合。図題を対応づけ、原文になかった図題を補った。図中小字はさらに校合。','section_ids':['p04-c02','p04-c04']},
 {'source_id':books[6]['id'],'description_ja':'巻十「暖椅式」の挿図をPDF15頁で確認し、電子底本中の図題に対応づけた。','section_ids':['p05-c01-b02']}
])
for ix,description in [
 (3,'CADAL第5冊PDF30・32–33・36–37頁で三種5頁の図像を確認し、図題に紙面位置を補った。読書画面の図像は利用根拠の確認後に別図録で付す。'),
 (4,'「取景在借」全八件の図題とCADAL第5冊PDF48–49・51・54–55・58・61–62頁の現物図を照合し、相互の対応を記録。読書画面の図像は利用根拠の確認後に付す。'),
 (5,'「聯匾第四」のCADAL第5冊PDF87・89・92・94・96・99頁で六種の図を確認し、六題を補った。図中文字の詳読・画像の公開準備は継続。'),
 (6,'「暖椅式」は北京大学図書館所蔵CADAL第6冊PDF15頁で実物を確認し、図題に紙面の位置を記した。図中に図題以外の文字はない。'),
 (8,'「藤本第二」冒頭の花屏三式と「月月紅」の第3幅への参照を保持。電子底本では「真珠蘭」末から「草本第三」へ続く。比較したCADAL第7・8冊、Harvard早刊本、国家図書館翼聖堂本にも現存図を確認できない。後出別版の所在も未確定。')]:
 scope['known_gaps'][ix]['description_ja']=description
class D(SafeDumper):
 def ignore_aliases(self,data):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
D.add_representer(str,lambda d,s:d.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s else '"'))
data=yaml.dump(doc,Dumper=D,allow_unicode=True,sort_keys=False,width=100000); assert yaml.safe_load(data)==doc
f.write_text(data,encoding='utf8',newline='\n'); print(h(f.read_bytes()),len(doc['segments']))
