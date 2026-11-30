from pathlib import Path
from hashlib import sha256
from datetime import datetime,timezone
import copy,json,sys
import yaml
from lxml import html
base=Path(__file__).resolve().parents[1]
root=base/'drafts'/'clark'; work=base/'clark-gregory'; p=next(root.glob('*.yaml'))
ob=p.read_bytes()
assert sha256(ob).hexdigest()=='7083eb753b59992682560492d0934b910708fe354bf50faf859e29d4382ee7a2'
d=yaml.safe_load(ob); old=copy.deepcopy(d); sids={s['id']:s for s in d['segments']}
src=html.fromstring((work/'clark.html').read_bytes().decode('latin1'))
changed_assets={}
for a in d['assets']:
 if a['id'] not in ['import-image-ill09','import-image-ill09a','import-image-ill10','import-image-ill10a']:continue
 L=a['source_locations'][0]
 nodes=src.xpath('//img[@src=$src]',src='images/'+L['url'].rsplit('/',1)[1]);assert len(nodes)==1
 old_path=L['xpath']; new_path=nodes[0].getroottree().getpath(nodes[0])
 assert old_path!=new_path and nodes[0].get('src').endswith(L['url'].rsplit('/',1)[1])
 L['xpath']=new_path;changed_assets[a['id']]=(old_path,new_path)
assert len(changed_assets)==4
changed_segments={}
def edit(i,a,b):
 s=sids[i]; field='translation_ja'; t=s[field]
 assert t.count(a)==1,(i,a)
 assert all(r['from']['segment_id']!=i for r in d['references'])
 s[field]=t.replace(a,b);changed_segments[i]=[t,s[field]]
edit('chapter-10-s147','(F)','(F) ［底本の記号は SB。凡例に B はなく、1921年刷120頁では SR。］')
edit('chapter-05-table-cell-046','そうしよう！　君のおばさんに話してきなさい。','そうしよう！　君のおばさんに話してこよう。')
furl='https://upload.wikimedia.org/wikipedia/commons/b/b5/L%27%C3%A9t%C3%A9_de_la_Saint-Martin_%28IA_ltdelasaintmarti00meil%29.pdf'
nurl='https://catalog.freelibrary.org/Record/1884324'
nypl='https://upload.wikimedia.org/wikipedia/commons/7/79/Foreign_plays_in_English%3B_a_list_of_translations_in_the_New_York_Public_library%3B_%28IA_foreignplaysinen00newyiala%29.pdf'
d['sources'] += [
 {'id':'indian-summer-clark-1913-catalog','role':'comparison','title':'Indian Summer: A Comedy in One Act','languages':['en'],'url':nurl,
  'edition':'Samuel French（ニューヨーク、著作権表示1913年。英訳バレット・H・クラーク）。',
  'work_rights':{'status':'public_domain','jurisdiction':'JP, US','note_ja':'初期の英訳刊本を所蔵するフィラデルフィア自由図書館と同時代ニューヨーク公共図書館の書誌が、クラークの単独英訳・1913年ニューヨーク刊を確認。日本では米国の著作物の短期保護・戦時加算を含めても満了。'},'transcription_rights':{'status':'unknown'},
  'description_ja':'第5章71～72頁の抑揚の教示に引用された本。台詞欄の英語はクラークの1923年版から採り、この所蔵記録を刊本の出典・権利確認に用いた。'},
 {'id':'indian-summer-french-compare','role':'comparison','title':"L’Été de la Saint-Martin",'languages':['fr'],'url':furl,
  'edition':'原劇アンリ・メイヤック／リュドヴィク・アレヴィ、1873年初演。参照本、原刊32～33頁、第13～14場。',
  'work_rights':{'status':'public_domain','jurisdiction':'JP, US'},'transcription_rights':{'status':'unknown'},
  'description_ja':'台詞の話者と述語の照合用。英訳の台詞・舞台指示が原劇と異なる箇所は英語底本を保持。'}
]
sids['chapter-05-p048']['source_locations'].append(dict(source_id='indian-summer-clark-1913-catalog',precision='work',url=nurl))
sids['chapter-05-table-cell-046']['source_locations'].append(dict(source_id='indian-summer-french-compare',precision='page',printed_page='32',printed_page_end='33',url=furl))
d['provenance']['indian_summer_table_review']=dict(pub='1913 copyright, New York, Samuel French',translator='Barrett H. Clark',nypl=nypl,philadelphia=nurl,uchicago='https://campub.lib.uchicago.edu/text/?docId=mvol-0001-0016-0000',fr_context=furl,discrepancy_ja='小春日和の英訳では直前の主語・助動詞が省略されている箇所を、原劇の一人称と英語の直後の反復で確認した。台詞は他の点で底本英訳と差があるのでフランス語で置き換えない。')
d['provenance']['proper_names_review_evidence']['Lucky Pehr']='https://archive.org/details/howtoproduceamat00clarrich/page/120/mode/1up'
class Dumper(yaml.SafeDumper):
 def ignore_aliases(self,d):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
def scalar(dr,s):return dr.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s and not any(l.endswith(' ') for l in s.splitlines()) else '"')
Dumper.add_representer(str,scalar)
rv=yaml.dump(d,Dumper=Dumper,allow_unicode=True,sort_keys=False,width=168).encode('utf-8')
assert yaml.safe_load(rv)==d
assert len(d['segments'])==1099 and len(d['references'])==412
assert [x['id'] for x in d['segments']]==[x['id'] for x in old['segments']]
sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')))
from translation_yaml import validate_document
issues=validate_document(d,root)
if issues: raise ValueError('\n'.join(str(i) for i in issues))
assert p.read_bytes()==ob
t=p.with_suffix('.yaml.new');t.write_bytes(rv);t.replace(p)
audit={'previous':sha256(ob).hexdigest(),'current':sha256(rv).hexdigest(),'assets_changed_xpath':changed_assets,'changed_ja':changed_segments,'when_utc':datetime.now(timezone.utc).isoformat()}
(work/'clark-reviewed-changes-2.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(len(changed_assets),len(changed_segments),sha256(p.read_bytes()).hexdigest())
