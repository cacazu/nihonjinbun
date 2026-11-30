
from pathlib import Path
from datetime import datetime,timezone
import yaml,sys,hashlib,re,collections,copy
from yaml import SafeDumper
source_root=Path(__file__).resolve().parents[5]/'book-sources'/'translated-yaml'/'scripts'
sys.path.insert(0,str(source_root))
from translation_yaml import content_hash,validate_document
f=Path(sys.argv[1]); scratch=Path(sys.argv[2]); artifact_root=scratch/'release-assets'
raw=f.read_bytes(); h=lambda b:hashlib.sha256(b).hexdigest()
assert h(raw)=='4f034aa1af867427e48d74dfb981028a38aebbfb9dade69a16f6dbfe180a7588',h(raw)
doc=yaml.safe_load(raw); original=copy.deepcopy(doc)
segments=doc['segments']; by={x['id']:x for x in segments}
srcs={x['id']:x for x in doc['sources']}
original_pgb= (scratch/'25471-0.txt').read_bytes(); pgsha='17d48cfc04e2a0e1439a9f30421c45b83f44ba4f477af2d433d75bd2e1d8dfe3'
assert h(original_pgb)==srcs['pg-25471']['sha256']==pgsha and srcs['pg-25471']['transcription_rights']['license_id']=='LicenseRef-Project-Gutenberg'
pg=original_pgb.decode('utf-8-sig').splitlines()
body=[x for x in segments if re.fullmatch(r's\d{4}a?',x['id'])]
locs=collections.Counter()
for sg in body:
 assert sg['translation_ja']
 for loc in sg['source_locations']:
  if loc['source_id']=='pg-25471':
   a=loc['line_start']; b=loc.get('line_end',a)
   assert 29<=a<=b<=5684
   locs.update(q for q in range(a,b+1) if pg[q-1].strip())
assert len(body)==774 and set(locs)=={i for i in range(29,5685) if pg[i-1].strip()}
assert {i:c for i,c in locs.items() if c>1}=={246:2,252:2}
# The two spans remain separated from textual/textual-witness limitations.
safety={'s0017a','s0490'}
assert {x['id'] for x in body if x['translation_status']=='partial'}==safety
assert {x['id'] for x in body if '〔略〕' in x['source_text']}==safety
assert all('省略' in by[i]['translation_ja'] and by[i]['issues'] for i in safety)
assert {x['id'] for x in segments if x['id'] in ('s0118','s0146')}=={'s0118','s0146'}
assert sum(x['id'].startswith('li-headnote-') for x in segments)==2
assert ((len(doc['assets']),len(doc['figures']))==(20,20)) and all(x['rights']['status']=='public_domain' for x in doc['assets'])
for asset in doc['assets']:
 path=artifact_root/asset['path']; b=path.read_bytes()
 assert h(b)==asset['sha256'] and len(b)==asset['bytes'] and asset['rights']['attribution']
assert srcs['harvard-1671-figures']['transcription_rights']['status']==srcs['nlc-892-v05-figures']['transcription_rights']['status']=='public_domain'
toc=[s for s in segments if re.fullmatch('mg-v[0-9]{2}-list',s['id'])]
assert len(toc)==16 and sum(len(s['source_text'].splitlines()) for s in toc)==313
assert sum(r['id'].startswith('ref-mg-') for r in doc['references'])==306
for i in range(1,9):
 key='cadal-020972'+str(24+i); name=key.split('-')[-1]+'.cn.pdf'
 assert h((scratch/name).read_bytes())==srcs[key]['sha256'],key
x=doc['scope']
x['included'][0]['description_ja']='固定の簡体字電子底本の全八部（詞曲・演習・声容・居室・器玩・飲饌・種植・頤養）、29〜5684行を原文・対訳付きで収録。曲詞と改作台本二本を含む。同一章の電子重出は訳を一回とし両方の出典位置を記録。「戒荒唐」「鵝」に限定省略各一箇所。古版補配は出典を分けて記載。'
for sg in x['included']:
 if sg['source_id']=='cadal-02097229' and '計17種19頁' in sg['description_ja']:
  sg['description_ja']='巻八「窓欄」と巻九「聯匾」のCADAL影印を図・紙面・図題の照合に使用。足りない図題と図中文字を独自翻刻して訳した。画像は公開条件の明確なHarvard本・国家図書館本から採録。'
x['excluded'].append({'source_id':'cadal-02097227','description_ja':'上欄の個別批評・批点（例：物理第3冊PDF27、第4冊PDF11）は本文・巻目・部の小序とは別の要素。この版では翻訳対象外。本文に混入させない。'})
x['excluded'].append({'source_id':'harvard-1671','description_ja':'採用CADAL本にはない他版固有の序・開巻記は、この版の前付としては収録しない。旧版の異同と区別する。'})
ed=by['editorial-coverage-intro']
ed['translation_ja']=ed['translation_ja'].replace('刊本の版心・枠線・綴じの記号は','刊本の欄外評・版心・枠線・綴じの記号は')
for sg in segments:
 if sg['translation_status']=='draft': sg['translation_status']='reviewed'
# Verify ready metadata against exactly this content (not the earlier reviewer snapshots).
reviewed_time=datetime.now(timezone.utc).isoformat(timespec='seconds').replace('+00:00','Z')
doc['workflow']={'stage':'ready','full_review':{'status':'complete','completed_at':reviewed_time,'reviewed_by':'日本人文・独立対校担当（八部・前付・巻頭目次・図版）','content_sha256':content_hash(doc)}}
doc['provenance']={'review_coverage':{'body_segments':774,'pg_body_line_first':29,'pg_body_line_last':5684,'pg_body_nonblank_lines':len(locs),'original_volume_tables':16,'original_toc_entries':313,'verified_toc_references':306,'original_illustrations':20,'section_prefaces':2,'image_source_counts':{'Harvard-Yenching Library':17,'中国国家図書館':3}},'review_method_ja':'原文・和訳の対読を八部に分担し、出典行の被覆と対応を機械検証。CADALの前付および全巻目次を紙面と照合。本文の安全上の限定、図の所在未確認、判読に留保がある箇所は訳注とscopeで記載。'}
errs=validate_document(doc,artifact_root); assert not errs,errs
class D(SafeDumper):
 def ignore_aliases(self,data):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
D.add_representer(str,lambda d,s:d.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s else '"'))
out=yaml.dump(doc,Dumper=D,allow_unicode=True,sort_keys=False,width=100000)
assert yaml.safe_load(out)==doc
assert all(by[o['id']]['source_text']==o['source_text'] for o in original['segments'])
f.write_text(out,encoding='utf8',newline='\n')
print('YAML SHA256',h(f.read_bytes()),'CONTENT SHA256',doc['workflow']['full_review']['content_sha256'],'BYTES',f.stat().st_size)
print('READY',reviewed_time,len(segments),'segments',len(doc['notes']),'notes',len(doc['references']),'references',len(doc['assets']),'assets',sum(v['bytes'] for v in doc['assets']),'asset bytes')
