from pathlib import Path
import hashlib,json,yaml,sys
class D(yaml.SafeDumper):
 def ignore_aliases(self,data):return True
D.add_representer(str,lambda d,s:d.represent_scalar('tag:yaml.org,2002:str',s,style=('|' if '\n' in s else '"')))
stem=sys.argv[1]
conf=json.loads(Path(stem+'-conf.json').read_text(encoding='utf-8-sig'))
q=conf
rows=[r.split('|') for r in Path(stem+'-pairs.txt').read_text(encoding='utf-8-sig').splitlines() if r.strip()]
secs={}; ss=[]
for idx,(pdf,code,kind,fr,ja) in enumerate(rows,1):
 pg,*en=map(int,pdf.split('-'));sid=f'{stem}-{idx:04d}'
 if code not in secs:
  secs[code]=dict(id=code,parent_id=None,kind='editorial_group' if code in q['editorial'] else 'section',heading_segment_ids=[],origin='editorial' if code in q['editorial'] else 'source')
  if code in q['editorial']:secs[code]['label_ja']=q['editorial'][code]
 if kind=='heading' and code not in q['editorial']:secs[code]['heading_segment_ids'].append(sid)
 loc=dict(source_id='print',precision='page',pdf_page=pg)
 if en:loc['pdf_page_end']=en[0]
 if pg>=q['num_from'] and code not in q.get('unnumbered',[]):
  loc['printed_page']=str(pg+q['page_offset'])
  if en:loc['printed_page_end']=str(en[0]+q['page_offset'])
 ss.append(dict(id=sid,section_id=code,kind=kind,origin='source',source_text=fr.replace('~','\n'),source_languages=['fr'],source_locations=[loc],translation_ja=ja.replace('~','\n'),translation_status='draft'))
source=dict(id='print',role='primary',title=q['title'],languages=['fr'],url=q['url'],edition=q['edition'],contributor_ids=['author'],sha256=hashlib.sha256(Path(stem+'.pdf').read_bytes()).hexdigest(),work_rights=dict(status='public_domain',jurisdiction='US',evidence_url=q['evidence']),transcription_rights=dict(status='licensed',license_id='CC0-1.0',license_url='https://creativecommons.org/publicdomain/zero/1.0/',note_ja='本原稿に収録した原文は印刷版の画像と照合した独自翻刻。画像の再利用条件を示すものではない。'),description_ja=q['method'])
if 'book1-ch1' in secs: secs['book1']['kind']='part'; secs['book1-ch1'].update(kind='chapter',parent_id='book1')
d=dict(schema_version='2.0',work_id=q['work'],metadata=dict(title_ja=q['title_ja'],title_original=q['title'],original_languages=['fr'],target_language='ja',contributors=[dict(id='author',name_ja=q['name_ja'],name_original=q['name'],roles=['author'])],translation_rights=dict(status='licensed',license_id='CC0-1.0',license_url='https://creativecommons.org/publicdomain/zero/1.0/')),sources=[source],scope=dict(included=[dict(source_id='print',description_ja=q['include'])],excluded=[dict(source_id='print',description_ja=q['exclude'])],known_gaps=[dict(source_id='print',description_ja=f'初稿は {ss[-1]["id"]} まで。次の対訳ID {stem}-{len(ss)+1:04d} から未訳。'+q['next'])]),sections=list(secs.values()),segments=ss,workflow=dict(stage='translating',full_review=dict(status='not_started')))
if stem=='appia':
 notes=[];refs=[]
 for k,row in enumerate(ss):
  if row['kind']!='note_body':continue
  if k<1:raise ValueError('note first')
  prev=k-1
  while ss[prev]['kind']=='note_body':prev-=1
  owner=ss[prev];num=len(notes)+1
  offsets=[m.start() for m in __import__('re').finditer(r'\*',owner['source_text'])]
  trpositions=[m.start() for m in __import__('re').finditer(r'\*',owner['translation_ja'])]
  idx=k-prev-1
  start=offsets[idx];trstart=trpositions[idx]
  nid=f'appia-note-{num:02d}'
  notes.append(dict(id=nid,origin='author',label='*',form='footnote',body=[dict(segment_id=row['id'])],source_locations=row['source_locations']))
  refs.append(dict(id=f'appia-ref-{num:02d}',kind='note',origin='source',status='verified',**{'from':dict(segment_id=owner['id'],source_span=dict(start=start,end=start+1,exact='*'),translation_span=dict(start=trstart,end=trstart+1,exact='*')),'to':dict(type='note',id=nid)}))
 if notes:d['notes']=notes;d['references']=refs
out=(Path(__file__).resolve().parent.parent/'drafts'/'theatre')/(q['work']+'.yaml')
out.write_text(yaml.dump(d,Dumper=D,sort_keys=False,allow_unicode=True,width=100000),encoding='utf-8',newline='\n');print(len(ss),sum(len(s['translation_ja']) for s in ss),out)

