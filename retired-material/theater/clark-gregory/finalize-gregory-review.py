from pathlib import Path
import json,yaml,hashlib,sys,re,copy,datetime,io,os
from PIL import Image
wd=Path('theater/clark-gregory');src=wd.parent/'drafts/gregory/our-irish-theatre-1913-en-ja.yaml';rb=src.read_bytes()
sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha(rb)=='d55989a8801bd195c78bf58a83bd66c77848426b151614db8635eb645dd7492d'
d=yaml.safe_load(rb);by={s['id']:s for s in d['segments']};assert len(by)==1039
read=lambda name:json.loads((wd/name).read_bytes())
prs=read('gregory-review-ch1-ch2.json');fr=read('gregory-review-ch3-ch6.json');en=read('gregory-review-ch7-app2-app5.json');ex=read('gregory-review-appendix-03-references.json')['references']
assert len(ex)==7 and en['draft_sha256']==sha(rb) and prs['review_base_sha256']==sha(rb)
def rep(i,o,n):
 u=by[i];assert u['translation_ja'].count(o)==1,(i,o);u['translation_ja']=u['translation_ja'].replace(o,n)
for i in prs['fixes']:
 for o,n in prs['fixes'][i]:rep(i,o,n)
fv={}
for x in fr:
 i=x['id']
 if x['field']=='translation_ja':rep(i,x['old'],x['new'])
 else:
  if i not in fv:fv[i]=dict(text=by[i]['source_text'],reasons=[],pages=[])
  obj=fv[i];assert obj['text'].count(x['old'])==1;obj['text']=obj['text'].replace(x['old'],x['new'])
  obj['reasons'].append(x['rationale_ja']);obj['pages'].extend(dict(source_id='paper-1913-ia',precision='page',printed_page=k,url=v) for k,v in zip(x['paper_pages'],x['paper_urls']))
for i,z in fv.items():
 locs=[];[locs.append(loc) for loc in z['pages'] if loc not in locs]
 by[i].setdefault('source_variants',[]).append(dict(kind='comparison',text=z['text'],description_ja=' '.join(z['reasons']),source_locations=locs))
for x in en['translation_replacements']:rep(x['segment_id'],x['old'],x['new'])
for x in en['source_variants']:by[x['segment_id']].setdefault('source_variants',[]).append(x['source_variant'])
rep('appendix-01-t04-r21-title','羊飼いたちの劇・第二部','第二羊飼い劇')
rep('appendix-03-p083','第7章参照。','第7章参照。この図は、グレゴリー夫人が手紙の文面と挿絵を論じた史料として、その掲載位置に示す。筆者は不明で、当時の許諾については記録を確認できない。本版の日本語訳に付したCC0の対象外。')
d['references'].extend(ex)
def span(t,v,first=False):
 if not first:assert t.count(v)==1,(t[:130],v)
 s=t.index(v);return dict(start=s,end=s+len(v),exact=v)
for ref in list(d['references']):
 if not ref['id'].startswith('front-'):continue
 f=ref['from'];w=by[f['segment_id']]
 ja=w['translation_ja'];en1=w['source_text']
 j=re.search(r'(口絵|\d+頁)(?:\n|$)',ja).group(1);e=re.search(r'(Frontispiece|\d+)\s*$',en1,re.I).group(1)
 r2=copy.deepcopy(ref);r2['id']=r2['id'].removesuffix('-ref')+'-printed-page-ref'
 spE=dict(start=en1.rfind(e),end=en1.rfind(e)+len(e),exact=e);spJ=dict(start=ja.rfind(j),end=ja.rfind(j)+len(j),exact=j)
 assert f['translation_span']['end']<=spJ['start'] and f['source_span']['end']<=spE['start']
 r2['from']['source_span']=spE;r2['from']['translation_span']=spJ;d['references'].append(r2)
ru=next(x for x in d['references'] if x['id']=='gregory-ref-letter-plate-to-main');ru['from']['translation_span']=span(by['appendix-03-p083']['translation_ja'],'第7章参照')
ctid='chicago-daily-tribune-1912';cturl='https://archive.org/details/per_chicago-daily-tribune_1912-01-30_71_26/page/n0/mode/1up'
d['sources'].append(dict(id=ctid,role='comparison',title='Chicago Daily Tribune, January 30, 1912',languages=['en'],url=cturl,edition='Chicago Daily Tribune, vol. 71 no. 26, p. 1. 紙面記事 Mayor Ordered to Bar “Playboy”: Irish Back Move。',work_rights=dict(status='unknown',note_ja='比較用典拠。記事本文を本資料から新たに転載していない。'),transcription_rights=dict(status='unknown',note_ja='紙面の日付と記事を原刊295頁と照合。')))
en['note_proposals'][2]['text_ja']='転載元の『シカゴ・デイリー・トリビューン』は1912年1月30日付1面。本書の1913年初版では、記事の日付が1913年1月30日と印刷されている。本文は初版の表記を残した。'
en['note_proposals'][2]['evidence'].append(dict(source_id=ctid,precision='page',printed_page='1',pdf_page=1,url=cturl))
note_targets=[('chapter-07-p087','four degrees above zero','四度'),('appendix-02-p021','W. G. BERNARD SHAW','ショー'),('appendix-03-p080','January 30, 1913','一九一三年一月三十日')]
for n,(o,(u,base,translated)) in enumerate(zip(en['note_proposals'],note_targets),1):
 w=by[u];nid=f'gregory-translator-note-{n}';wid=nid+'-text'
 source_locations=w['source_locations'];nte=dict(id=wid,section_id=w['section_id'],kind='note_body',origin='translator',source_text=None,source_languages=[],source_locations=o.get('evidence',source_locations),translation_ja=o['text_ja'],translation_status='reviewed')
 secends=max(j for j,a in enumerate(d['segments']) if a['section_id']==w['section_id'])
 d['segments'].insert(secends+1,nte);by[wid]=nte
 d['notes'].append(dict(id=nid,origin='translator',label='訳注'+str(n),body=[dict(segment_id=wid)],form='footnote',source_locations=o.get('evidence',source_locations)))
 def addr(u,base,translated,suffix):
  w=by[u];d['references'].append(dict(id=nid+'-ref'+suffix,kind='note',origin='translator',**{'from':dict(segment_id=u,source_span=span(w['source_text'],base),translation_span=span(w['translation_ja'],translated))},to=dict(type='note',id=nid),status='verified'))
 addr(u,base,translated,'')
 if n==1:addr('chapter-07-p136','six below zero','六度','-2')
for i,r in enumerate(d['references']):
 w=by[r['from']['segment_id']]
 for sk,fk in [('source_span','source_text'),('translation_span','translation_ja')]:
  sp=r['from'].get(sk)
  if sp and w[fk][sp['start']:sp['end']]!=sp['exact']:
   assert w[fk].count(sp['exact'])==1,(r['id'],fk,sp)
   r['from'][sk]=span(w[fk],sp['exact'])
assert sum(x['id'].endswith('-printed-page-ref') for x in d['references'])==17
d['metadata']['translation_rights']['note_ja']='CC0 1.0はグレゴリー夫人の原著本文に対する本版の日本語訳と独自の訳注に限る。原刊図版（296頁の無署名書簡を含む）、他者の手紙・寄稿・引用文とそれらの日本語訳に対する権利宣言ではない。'
d['scope']['known_gaps']=[]
d['scope']['included'][0]['description_ja']='原刊の口絵・扉・著作権頁・目次・図版一覧、本文内扉、全7章（1–252頁）、「結び」（253–257頁）、付録扉、付録I–V（261–319頁）、原注5件と図版5点を収録。原刊296頁の無署名書簡は、第7章で手紙の文面と挿絵を論じる箇所に結び付く初版の図として扱い、新たな全文転記や翻訳を付さない。'
d['provenance']={'editorial_note_ja':'本文・資料は1913年刊本に照合。後年刊の別刷は底本に用いていない。付録の署名 Mary F. McWhorter と Mary Boyle O’Reilly はそれぞれ署名記事の執筆者で、グレゴリー自身の執筆と区別する。','contributor_rights_evidence':en['rights_evidence']}
for item in d['assets']:
 a=wd/'gregory-1913-plates'/Path(item['path']).name;b=a.read_bytes();assert len(b)==item['bytes'] and sha(b)==item['sha256']
 im=Image.open(io.BytesIO(b));im.verify();assert im.size==(item['width'],item['height'])
for i in ('chapter-05-p018','chapter-05-p022'):
 s=by[i];at=s['attributions'][0]['translation_span'];oldseg=next(w for w in yaml.safe_load(rb)['segments'] if w['id']==i)
 assert at['end']==len(oldseg['translation_ja']) and s['translation_ja'].startswith(oldseg['translation_ja'][:at['start']]) and s['translation_ja'][at['start']]=='「' and s['translation_ja'].endswith('」')
 at['end']=len(s['translation_ja']);at['exact']=s['translation_ja'][at['start']:]
for s in d['segments']:s['translation_status']='reviewed'
sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts').resolve()))
from translation_yaml import validate_document,content_hash
d['workflow']=dict(stage='ready',full_review=dict(status='complete',completed_at=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),reviewed_by='翻訳・校正担当4名。完稿後の原文対訳1,039単位を109・170・384・376単位に分担して照合。加えた訳注3件・修正箇所と参照先を再確認。',content_sha256=content_hash(d)))
class DD(yaml.SafeDumper):
 def ignore_aliases(self,d):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
def scalar(dr,s):return dr.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s and not any(l.endswith(' ') for l in s.splitlines()) else '"')
DD.add_representer(str,scalar)
rv=yaml.dump(d,Dumper=DD,allow_unicode=True,sort_keys=False,width=168).encode();assert yaml.safe_load(rv)==d
issues=validate_document(d)
if issues:raise ValueError('\n'.join(str(j) for j in issues))
t=src.with_suffix('.yaml.reviewing');assert not t.exists() and src.read_bytes()==rb;t.write_bytes(rv);t.replace(src)
print('READY',len(by),len(d['notes']),len(d['references']),len(rv),sha(rv))
