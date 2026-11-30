from pathlib import Path
import hashlib,json,re,yaml,collections
root=Path.cwd(); p=Path('../drafts/theatre/aubignac-pratique-du-theatre-1657-fr-ja.yaml')
old=p.read_bytes()
def sha(x):return hashlib.sha256(x).hexdigest()
assert sha(old)=='3297905eff8ce11eef4446dc4d91d28c8c841acd22b206de54286632ad39912c'
d=yaml.safe_load(old)
s={v['id']:v for v in d['segments']}
def load(x,digest=None):
 b=Path(x).read_bytes()
 if digest:assert sha(b)==digest,(x,sha(b),digest)
 return json.loads(b.decode('utf-8-sig'))
def span(t,exact):
 i=t.index(exact)
 return dict(start=i,end=i+len(exact),exact=exact)
def bookloc(source_id,page,url=None):
 out=dict(source_id=source_id,precision='page',printed_page=str(page))
 if url:out['url']=url
 return out
def addloc(a,b):
 if b not in a:a.append(b)
def patch(u,side,before,after,prefer_bracket=False):
 fld='source_text' if side=='source' else 'translation_ja'; pre=u[fld]
 if before==after:return
 finder='['+before+']' if prefer_bracket and pre.count('['+before+']')==1 else before
 assert pre.count(finder)==1,(u['id'],side,before)
 a=pre.index(finder); b=a+len(finder); fix='['+after+']' if finder!=before else after
 new=pre[:a]+fix+pre[b:];u[fld]=new
 arr=[x['span'] for x in u.get('annotations',[]) if x['side']==side]
 for c in ('source_alignment','attributions','issues'):
  arr.extend(x[side+'_span'] for x in u.get(c,[]) if side+'_span' in x)
 arr.extend(x['from'][side+'_span'] for x in d['references'] if x['from']['segment_id']==u['id'] and side+'_span' in x['from'])
 for v in arr:
  i,j=v['start'],v['end'];assert pre[i:j]==v['exact'],(u['id'],v)
  if i>=b:i,j=i+len(fix)-len(finder),j+len(fix)-len(finder)
  elif j>a:
   y=v['exact']
   if new.count(y)==1:i=new.index(y);j=i+len(y)
   elif i<=a and j>=b:j+=len(fix)-len(finder)
   elif a<=i and j<=b:i,j=a,a+len(fix)
   else:raise ValueError((u['id'],side,v,before,after))
  assert i<j
  v.update(start=i,end=j,exact=new[i:j])
base='https://books.google.com/books?id=7cw1FCQAZ4wC'
d['sources'].append(dict(id='lyon-1683',role='comparison',title='La Pratique du Theatre',languages=['fr'],url=base,edition='Paris : Denys Thierry, 1683. Bibliothèque municipale de Lyon, cote 345108.',contributor_ids=['author'],work_rights=dict(status='public_domain',jurisdiction='US',evidence_url=base+'&pg=PP5'),transcription_rights=dict(status='licensed',license_id='CC0-1.0',license_url='https://creativecommons.org/publicdomain/zero/1.0/',note_ja='比較情報は独自記録。紙面画像の再利用条件を示すものではない。'),description_ja='1657年の初版とは別の後年版。巻末三論考と第4巻の一部を比較するために用い、底本の版や印刷本文としては扱わない。画像の転載なし。'))
de=load('aubignac-scan/de-aubignac-lyon-review.json','f8d4bd462ce5790617c5ea2b943d17eb9479eb390718ed07f6e125103ecaf007')
assert len(de)==29 and len({x['id'] for x in de})==20
for row in de:
 u=s[row['id']]
 patch(u,'source',row['before'],row['after'],True)
 if 'translation_before' in row:
  v=row['translation_after']
  if row['translation_before'].startswith('［') and row['translation_before'].endswith('］') and not v.startswith('［'):v='［'+v+'］'
  patch(u,'translation',row['translation_before'],v)
 loc=bookloc('lyon-1657',row['page'],row['source_url'])
 if 'page_start' in row:
  v=bookloc('lyon-1657',row['page_start'],row['source_url_start'])
  addloc(u['source_locations'],v)
 addloc(u['source_locations'],loc)
 u.setdefault('source_variants',[]).append(dict(kind='comparison',text=row['after'],source_locations=[loc],description_ja='1657年同年リヨン本を本文の採用読みとした。'+row['note']))
 for item in u['source_variants']:
  if item is not u['source_variants'][-1] and any(x['source_id']=='amsterdam-1715' for x in item.get('source_locations',[])) and not item['description_ja'].startswith('旧比較記録：'):
   item['description_ja']='旧比較記録：'+item['description_ja']+' 採録元は同年リヨン本との別添校合を優先。'
 if u['kind']=='note_body':
  for nt in d['notes']:
   if {'segment_id':u['id']} in nt['body']:addloc(nt['source_locations'],loc)
def nid():return f'aubignac-{len(d["segments"])+1:04}'
def sec(id,kind,parent,heading=None,label=None,location=None):
 q=dict(id=id,parent_id=parent,kind=kind,heading_segment_ids=[heading] if heading else [],origin='source' if heading else 'editorial')
 if label:q['label_ja']=label
 if location:q['source_locations']=location
 assert all(x['id']!=id for x in d['sections'])
 d['sections'].append(q)
 return id
def segment(section,kind,fr,ja,locs,langs=('fr',),source_kind=None):
 id=nid()
 u=dict(id=id,section_id=section,kind=kind,origin='source' if fr is not None else 'translator',source_text=fr,source_languages=list(langs),source_locations=locs,translation_ja=ja,translation_status='draft')
 if source_kind:u['source_kind']=source_kind
 d['segments'].append(u);s[id]=u
 return u
def location(first,leaf,last=None,leaf_end=None):
 o=dict(source_id='print',precision='page',pdf_page=int(leaf))
 if first is not None:o['printed_page']=str(first)
 if last is not None and str(last)!=str(first):o['printed_page_end']=str(last)
 if leaf_end is not None and int(leaf_end)!=int(leaf):o['pdf_page_end']=int(leaf_end)
 return o
def add_note(anchor,body,origin='author',spans=None):
 i=len(d['notes'])+1
 n=f'aubignac-note-{i:02}'
 d['notes'].append(dict(id=n,origin=origin,label='訳者注' if origin=='translator' else '原注',form='footnote' if origin=='translator' else 'marginal',body=[dict(segment_id=body['id'])],source_locations=body['source_locations']))
 f=dict(segment_id=anchor['id'])
 if spans:
  for side,exact in zip(('source','translation'),spans):
   if exact is not None:
    field='source_text' if side=='source' else 'translation_ja'
    f[side+'_span']=span(anchor[field],exact)
 d['references'].append(dict(id=f'aubignac-ref-{i:02}',kind='note',origin='source' if origin=='author' else 'translator',status='verified',**{'from':f,'to':dict(type='note',id=n)}))
book4hand=load('aubignac-book4/initial-draft-handoff.json')
assert book4hand['total_segments']==208
mapping={}
for entry in book4hand['chapters']:
 pkg=load(Path('aubignac-book4')/entry['file'],entry['sha256']); chapter=pkg['chapter']
 assert len(pkg['segments'])==entry['segments'] and pkg['status']=='draft-complete'
 for x in pkg['segments']:
  oldid=x['id'];k=x['kind'];fr=x['source_text'];ja=x['translation_ja']; base_location=location(x['printed_page'],x['pdf_page'],x.get('printed_page_end'),x.get('pdf_page_end'))
  if k=='part_heading':
   sec('book4','part',None,nid());section='book4'
  else:
   section=chapter
   if k=='heading':sec(chapter,'chapter','book4',nid())
  if oldid=='bk4c04-006':
   assert 'magnâ expectatione' in fr
   fr=fr.replace('magnâ expectatione','magnam expectationem')
   ja='『アンドロスの女』冒頭のものがそうである。「短く喜劇らしいこの思案は、まもなくいくつもの出来事が起こると、心を動かして大きな期待を呼び起こす。」ドナトゥス、テレンティウス『アンドロスの女』注。'
  if oldid=='bk4c05-006':
   ja='自然が万人に等しく授ける本能なら、それを誤りではないかと疑うには及ばない。'
  if oldid=='bk4c07-012':
   ja='父上、わたしがしたことを正当と証してくれるのは自然です。父上には、自然が請け合ってくれましょう。……'
  if k=='part_heading':k='heading'
  u=segment(section,'paragraph' if k in ('quotation','colophon') else k,fr,ja,[base_location],langs=x['source_languages'],source_kind=k if k in ('quotation','colophon') else None)
  mapping[oldid]=u['id']
  if k=='quotation':
   u['annotations']=[dict(side='source',kind='emphasis',span=span(fr,fr))]
  for row in x.get('comparison',[]):
   loc=bookloc('lyon-1657',row['printed_page'],row['url'])
   addloc(u['source_locations'],loc)
   why=row['reason_ja']
   if oldid=='bk4c04-006':why+=' 同年本の呼応する鼻音略記は magn am expectation em と展開し、奪格に改めない。'.replace('magn am expectation em','magnam expectationem')
   if oldid in ('bk4c06-001','bk4c07-001','bk4c08-001'):why+=' 同年初版の印刷章番号に校訂。'
   val=row.get('source_text') or (fr if oldid=='bk4c04-006' else None)
   if val:
    u.setdefault('source_variants',[]).append(dict(kind='comparison',text=val,source_locations=[loc],description_ja=why))
   if row.get('secondary_1683_url'):
    addloc(u['source_locations'],bookloc('lyon-1683',row['printed_page'],row['secondary_1683_url']))
  if k=='note_body':
   assert x['note_for'] in mapping
   add_note(s[mapping[x['note_for']]],u,spans=(x.get('note_source_span'),x.get('note_target_span')))
assert len(d['segments'])==786 and len(mapping)==208
append_bytes=Path('aubignac-appendices/1657-appendices-ja.jsonl').read_bytes()
assert sha(append_bytes)=='05f24cdb3aeb15f469571e769e77174f8a898913d8d8efab347237c269dad541'
append=[json.loads(line) for line in append_bytes.decode('utf-8-sig').splitlines() if line]
assert len(append)==77
append_lut={'aj':'appendix-ajax','pa':'appendix-pantheia','pr':'appendix-project'}
sec('appendices','editorial_group',None,label='巻末の三論考')
for x in append:
 key=x['id'];k=x['kind'];section=append_lut[key.split('-')[0]]
 if k=='heading':sec(section,'section','appendices',nid())
 orig=location(x['first'],x['pdf'][0],x['last'],x['pdf'][-1])
 u=segment(section,'paragraph' if k=='paratext' else k,x['fr'],x['ja'],[orig],source_kind='end_marker' if k=='paratext' else None)
 mapping[key]=u['id']
 for field,source_id in [('other_1657_copy','lyon-1657'),('compare_1683','lyon-1683')]:
  locs=[bookloc(source_id,r['page'],r['url']) for r in x.get(field,[])]
  for loc in locs:addloc(u['source_locations'],loc)
  if locs and field=='other_1657_copy' and x.get('note'):
   u.setdefault('source_variants',[]).append(dict(kind='comparison',text=u['source_text'],source_locations=locs,description_ja=x['note']))
 if key=='aj-11':
  assert '〔細部省略〕' in u['translation_ja']
  p480=location(480,494)
  nt=segment(section,'note_body',None,'原刊480頁のこの一箇所では、剣を具体的に据える手順を述べる従属節だけを省きました。出来事の結果と、劇作上の論旨は残しています。',[p480],langs=())
  add_note(u,nt,origin='translator',spans=(None,'〔細部省略〕'))
  d['scope']['excluded'].append(dict(source_id='print',segment_ids=[u['id']],description_ja='原刊480頁（底本PDF494葉）の一箇所では、剣を具体的に据える手順を述べる従属節だけを原文・訳文から除き、省略位置を訳者注で示す。該当段落のほかの叙述・劇作論は採録。'))
assert len(d['segments'])==864
toc=load('aubignac-appendices/1657-original-toc-ja.json','95b318d49eeb7c025ccb575735cb43c7cc3cec40a14ad0ec1cf4b9eceb214de4')
num=0;links=[];sectoc='source-toc'
for entry in toc['segments']:
 key=entry['id'];fr=entry['fr'];ja=entry['ja']
 printed=entry.get('page_printed');target_page=entry.get('link_target_page')
 loc=location(None,entry['leaves'][0],leaf_end=entry['leaves'][-1]);locs=[loc]
 for leaf in entry['leaves']:
  q=toc['source_leaves'][str(leaf)]
  addloc(locs,dict(source_id='lyon-1657',precision='page',url=q['stable_url']))
 if key=='toc-head':
  sec(sectoc,'section',None,nid());selected=sectoc;k='heading'
 elif key.endswith('-head'):
  selected=key;sec(selected,'section',sectoc,nid());k='heading'
 elif key=='toc-end':
  selected=sectoc;k='paragraph'
 else:
  k='list_item'
  if key.startswith('toc-essay-'):
   akey={'toc-essay-1':'aj-head','toc-essay-2':'pa-head','toc-essay-3':'pr-head'}[key]
   target=s[mapping[akey]]
   selected=sectoc
  else:
   _,book,c=key.split('-')
   wanted=f'book{book}-ch{c}'
   heading=next(z for z in d['sections'] if z['id']==wanted)
   target=s[heading['heading_segment_ids'][0]]
   j=target['translation_ja']
   m=re.match(r'^(第[0-9一二三四五六七八九十]+章)[\s　]*(.*)$',j,flags=re.S)
   if m:
    payload=m.group(2).strip()
    if not payload:
     pos=d['segments'].index(target)
     nxt=d['segments'][pos+1]
     assert nxt['section_id']==wanted
     payload=nxt['translation_ja'].strip()
    ja=m.group(1)+'　'+payload
   selected=f'toc-{book}-head'
  num+=1
  src=fr if printed is None else f'{fr} {printed}'
  dst=ja if printed is None else f'{ja}　{printed}頁'
  u=segment(selected,k,src,dst,locs,source_kind='table_of_contents')
  actual=int(target['source_locations'][0]['printed_page'])
  link=dict(id=f'aubignac-toc-ref-{num:02}',kind='cross_reference',origin='source',status='verified',**{'from':dict(segment_id=u['id'],source_span=span(src,fr),translation_span=span(dst,ja)),'to':dict(type='segment',id=target['id'])})
  if target_page is not None and actual!=target_page:
   link['description_ja']=f'原刊目次の参照頁は{target_page}頁だが、実際の章見出しの{actual}頁へ結ぶ。'
  d['references'].append(link)
  links.append(dict(toc_id=key,segment_id=u['id'],target=target['id'],original_toc_page=printed,actual_page=actual))
  mapping[key]=u['id'];continue
 u=segment(selected,k,fr,ja,locs,source_kind='table_of_contents' if key!='toc-end' else 'end_marker')
 mapping[key]=u['id']
assert num==39 and len(d['segments'])==909 and len(d['notes'])==219 and len(d['references'])==258
for x in d['scope']['included']:
 if x['source_id']=='amsterdam-1715':
  x['description_ja']='旧稿では主底本の被覆・欠葉の補読に1715年版を用いた。最終の印刷本文は同年のリヨン個体を優先し、1715年版は旧補読・異同の記録および原刊262頁の訳の読解補助として参照。'
 elif x['source_id']=='lyon-1657':
  x['description_ja']=x['description_ja'].rstrip('。')+'。第I・II巻の補読26箇所余を独立に同年本文で校合した。第IV巻と巻末三論考でも、Acting Archivesの主底本で覆われた印刷や章番号を同年本で確認した。巻末目次の印刷形も同年別本と照合した。'
for x in d['scope']['excluded']:
 if '1715年版119–120頁' in x['description_ja']:
  x['description_ja']='主底本のPDF173葉の原刊168頁からPDF174葉の171頁の間に、原刊169–170頁の葉がない。同年リヨン本p168–171の原画像を用いて欠葉と前後の被覆本文を採録済み。'
d['scope']['excluded'].append(dict(source_id='print',description_ja='第IV巻の主底本PDF428–440葉は手書きで差し込まれた信心についての章。初版印刷の全八章とは区別し翻訳対象外。原刊467頁の結字より後の手書き、PDF484の空白葉も収録しない。'))
d['scope']['included'].append(dict(source_id='lyon-1683',description_ja='Denys Thierryが1683年に刊行した別版は、第IV巻と巻末論考の比較に限る。1657年の初版の本文を置き換える底本ではない。'))
d['scope']['known_gaps']=[]
d['workflow']=dict(stage='reviewing',full_review=dict(status='in_progress'))
class D(yaml.SafeDumper):
 def ignore_aliases(self,x):return True
D.add_representer(str,lambda d,s:d.represent_scalar('tag:yaml.org,2002:str',s,style=('|' if '\n' in s else '"')))
b=yaml.dump(d,Dumper=D,sort_keys=False,allow_unicode=True,width=100000)
assert yaml.safe_load(b)==d and p.read_bytes()==old
q=p.with_suffix('.combined-v2.yaml')
with q.open('x',encoding='utf-8',newline='\n') as f:f.write(b)
Path('aubignac-integration-map.json').write_text(json.dumps(dict(pre_base_sha256=sha(old),draft_sha256=sha(q.read_bytes()),counts=dict(segments=len(d['segments']),japanese_characters=sum(len(v['translation_ja']) for v in d['segments']),notes=len(d['notes']),toc_links=num),temporary_id_to_final=mapping,toc_links=links),ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(len(d['segments']),sum(len(v['translation_ja']) for v in d['segments']),len(d['notes']),len(d['references']),sha(q.read_bytes()),q.name)
