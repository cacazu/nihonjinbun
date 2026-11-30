
from pathlib import Path
from hashlib import sha256
import json,yaml,re,sys,shutil
w=Path(__file__).resolve().parent
p=w.parent/'drafts/baker/dramatic-technique-en-ja.yaml'
ob=p.read_bytes(); expected='b3d8e4c41d7b569b3263a3743ddf50da8dc224cf7dbe6ca3ef5b15f37ffcd425'
assert sha256(ob).hexdigest()==expected
d=yaml.safe_load(ob); by={z['id']:z for z in d['segments']}
work_id=d['work_id']; root=w/'release-assets'
packs=[('baker-back-figures-01-04.json','f5c197f5c01aebfd4331ad2b9c2bca27bb2ee51f0dcb3a9d8584525353bebe81'),('baker-back-figures-05-07.json','efe1d8f589d80467845e4903e64c49f1a3d739140a78200bb4c0921cd9b99598')]
source1='houghton-mifflin-1919'; source2='pg-36580-html'
d.setdefault('assets',[]);d.setdefault('figures',[])
oldfig={r[0]:r[1:] for r in d['provenance']['chapter_9_10_progress']['chapter_9_diagram_index']}
figids=[];lids=[];ex=[];media=[]
for f,sha in packs:
 a=(w/f).read_bytes(); assert sha256(a).hexdigest()==sha
 for z in json.loads(a.decode('utf8'))['items']:
  k=z['number'];i=z['figure_id'];anchor=z['anchor_segment_id']
  rec=z['source_locus']; m=z['media']; r=z['rights']; ll=z['legend']
  assert z['placement']=='after_segment' and anchor==z['placement_segment_id'] and by[anchor]['section_id']=='dt-c09'
  pg=int(rec['printed_page']); xp=rec['project_gutenberg_xpath']
  bb=rec['first_edition_page_url']; fn=Path(m['work_relative_path']).name
  src=w/m['work_relative_path']; raw=src.read_bytes()
  assert sha256(raw).hexdigest()==m['sha256'] and len(raw)==m['byte_count'] and raw.startswith(b'\xff\xd8\xff')
  key=i+'-asset'; pub=f'assets/{work_id}/plate-p{pg}.jpg'
  out=root/pub;out.parent.mkdir(parents=True,exist_ok=True)
  if out.is_file():assert out.read_bytes()==raw
  else:out.write_bytes(raw)
  pgdirect=f'https://www.mirrorservice.org/sites/ftp.ibiblio.org/pub/docs/books/gutenberg/3/6/5/8/36580/36580-h/images/{fn.removeprefix("pg-")}'
  assert oldfig[anchor][0]==pg and oldfig[anchor][2]==xp
  u=[dict(source_id=source1,precision='page',printed_page=str(pg),url=bb),dict(source_id=source2,precision='block',xpath=xp,url=pgdirect)]
  legal=r['term_note_ja'].replace('無名図の旧公表後50年','無名図の旧法経過表上の公表後38年')
  rights=dict(status=r['status'],jurisdiction='日本・米国',evidence_url=bb,attribution=r['original_credit'],note_ja=r['attribution_note_ja']+' '+legal+' '+r['reproduction_note_ja'])
  d['assets'].append(dict(id=key,status='available',path=pub,media_type=m['mime_type'],rights=rights,source_locations=u,sha256=m['sha256'],bytes=m['byte_count'],width=m['width_px'],height=m['height_px']))
  # The printed labels themselves are not invented. Position descriptions and
  # unclear positions in the Japanese text are explicitly editorial additions.
  leg_id=i+'-legend';lids.append(leg_id)
  xx=[]; yy=[]; unclear=[]
  for v in ll:
   en=v.get('en');ja=v.get('ja'); position=v.get('position_ja'); n=v.get('count')
   if not en or not ja:
    unclear.append(v);continue
   xx.append(en)
   tail=('（図中'+str(n)+'か所）' if isinstance(n,int) and n>1 else '')
   if position:tail+='〔'+position+'〕'
   yy.append(ja+tail)
  assert xx, (i,[type(x) for x in ll])
  v=dict(id=leg_id,section_id='dt-c09',kind='figure_text',origin='source',source_text='\n'.join(xx),source_languages=['en'],source_locations=u,translation_ja='\n'.join(yy),translation_status='draft')
  if unclear or z.get('uncertain_labels') or z.get('unreadable_labels'):
   v['issues']=[dict(kind='unreadable',status='resolved',message_ja='原刊でも解けない一小文字を無理に補わない。図像はそのまま収録。')];v['translation_status']='partial'
  place=dict(anchor_type='segment',anchor_id=anchor,position='after')
  original_caption=by[anchor]['kind']=='figure_text' and pg==436
  ff=dict(id=i,asset_id=key,caption_ja=None if original_caption else z['caption_ja'],alt_ja=z['alt_ja'],placement=place,required=True,text_segment_ids=[leg_id],description_ja=z['orientation_note_ja']+' '+z['diagram_explanation_ja']+' '+r['attribution_note_ja'])
  if original_caption:ff['caption_segment_ids']=[anchor]
  d['figures'].append(ff);figids.append(i)
  d['segments'].insert(next(j for j,v0 in enumerate(d['segments']) if v0['id']==anchor)+1,v)
  by[leg_id]=v
  media.append(dict(asset_id=key,canonical_path=pub,sha256=m['sha256'],bytes=m['byte_count'],page=pg))
  ex.append(dict(figure_id=i,original_credit=r['original_credit'],locations=rec,legal_basis=r['laws'],orientation=z['orientation_note_ja'],diagram_note=z['diagram_explanation_ja'],licensing_note=r['reproduction_note_ja'],figure_text_id=leg_id,unclear_legend=unclear,prior_publication=z.get('prior_publication'),variant_or_other_section=z.get('source_edition_extra_labels')))
assert sorted(x['page'] for x in media)==[435,436,437,439,441,443,445] and len(set(figids))==7
witness=d['provenance']['edition_witnesses'];witness['first_issue_publisher_ad']='https://archive.org/details/dramatictechniqu00bake/page/n546/mode/1up'
witness['first_issue_back_matter_ja']='本文521頁、522頁白。巻末索引は523～531頁、532頁白。版元広告はPDF上の無丁付2面（葉n546とn547）；版元の記述を本文から区別。'
d['provenance']['chapter_9_figure_sources']=ex
d['scope']['included'][0]['description_ja']+=' 第9章の原刊図7点（435・436・437・439・441・443・445頁）と図中文字を含む。'
d['scope']['known_gaps'][0]['description_ja']=d['scope']['known_gaps'][0]['description_ja'].replace('図7点の画像・図中文字は順次収録。','第9章第6図の右下に小文字1点、確読できず補わない。').replace('引用権利、原刊目次・図、全稿対照は未完。','第8・9章の限定引用・原語からの独立訳・非転記は個別に示す。')
d['workflow']['stage']='reviewing';d['workflow']['full_review']=dict(status='in_progress')
sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')))
from translation_yaml import validate_document
err=validate_document(d,root)
if err:print('\n'.join(err[:65]));raise ValueError(len(err))
class Dumper(yaml.SafeDumper):
    def ignore_aliases(self,data): return True
    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,False)
def scalar(dr,s):return dr.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s and not any(l.endswith(' ') for l in s.splitlines()) else '"')
Dumper.add_representer(str,scalar)
out=yaml.dump(d,Dumper=Dumper,allow_unicode=True,sort_keys=False,width=168).encode('utf8')
assert yaml.safe_load(out)==d
v=w/'baker-with-seven-figures-candidate.yaml';v.write_bytes(out)
manifest=w/'baker-release-assets.json';manifest.write_text(json.dumps(media,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
if '--write' in sys.argv:
 assert p.read_bytes()==ob
 tmp=p.with_suffix('.yaml.new');assert not tmp.exists();tmp.write_bytes(out);tmp.replace(p)
print('7 figures, validation success',len(d['segments']),len(d['notes']),len(d['groups']),sha256(out).hexdigest(),sha256(manifest.read_bytes()).hexdigest())

