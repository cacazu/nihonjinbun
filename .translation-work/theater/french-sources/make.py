from pathlib import Path
import re,hashlib,yaml,json
src=Path('becq12489.txt').read_bytes()
t=src.decode('latin1').replace('\r','')
blockmatches=list(re.finditer(r'(?ms)\S[^\n]*(?:\n(?!\s*\n)[^\n]+)*',t))
blocks=re.split(r'\n\s*\n',t)
translations=Path('fr-ja.txt').read_text(encoding='utf-8-sig').splitlines()
next_i=9+len(translations)
sec={}
segs=[]
base='https://www.gutenberg.org/ebooks/12489'
work='becq-de-fouquieres-art-de-la-mise-en-scene-1884-fr-ja'
def addsec(k,parent,kind,label=None):
 sec[k]=dict(id=k,parent_id=parent,kind=kind,heading_segment_ids=[],origin='editorial' if label else 'source')
 if label:sec[k]['label_ja']=label
addsec('front',None,'editorial_group','標題紙')
addsec('preface',None,'section')
addsec('main',None,'part')
chap=0
for i,j in enumerate(translations,9):
 s=' '.join(blocks[i].split())
 if i>=31 and re.fullmatch('CHAPITRE [A-Z]+',s):
  chap+=1;addsec('ch'+str(chap).zfill(2),'main','chapter')
 k='front' if i<14 else 'preface' if i<30 else 'main' if i==30 else 'ch'+str(chap).zfill(2)
 heading=i in [10,11,14,30] or (i>=31 and re.fullmatch('CHAPITRE [A-Z]+',s)!=None)
 segid=f"becq-{i-8:04d}"
 if heading and k!='front':sec[k]['heading_segment_ids'].append(segid)
 anns=[]
 while (m:=re.search(r'_([^_]+)_',s)):
  word=m[1];s=s[:m.start()]+word+s[m.end():]
  anns.append(dict(side='source',kind='emphasis',span=dict(start=m.start(),end=m.start()+len(word),exact=word)))
 seg=dict(id=segid,section_id=k,kind='heading' if heading else 'paragraph',origin='source',source_text=s,source_languages=['fr'],source_locations=[dict(source_id='pg12489',precision='line',source_sequence=i-8,line_start=t.count('\n',0,t.index(blocks[i],sum(len(v) for v in blocks[:i])))+1,line_end=t.count('\n',0,t.index(blocks[i],sum(len(v) for v in blocks[:i]))+len(blocks[i]))+1)],translation_ja=j,translation_status='draft')
 if anns:seg['annotations']=anns
 segs.append(seg)
nxt=' '.join(blocks[next_i].split())[:75]
d=dict(schema_version='2.0',work_id=work,metadata=dict(title_ja='演出の芸術',subtitle_ja='舞台美学試論',title_original="L’art de la mise en scène : essai d’esthétique théâtrale",original_languages=['fr'],target_language='ja',contributors=[dict(id='becq',name_ja='ルイ・ベック・ド・フーキエール',name_original='Louis Becq de Fouquières',roles=['author'])],translation_rights=dict(status='licensed',license_id='CC0-1.0',license_url='https://creativecommons.org/publicdomain/zero/1.0/')),sources=[dict(id='pg12489',role='primary',title="L'art de la mise en scène : essai d'esthétique théâtrale",languages=['fr'],url=base,edition='Paris : G. Charpentier et Cie, 1884. Project Gutenberg, eBook 12489 (2004), fichier 12489-8.txt.',contributor_ids=['becq'],sha256=hashlib.sha256(src).hexdigest(),work_rights=dict(status='public_domain',jurisdiction='US',evidence_url=base),transcription_rights=dict(status='public_domain',jurisdiction='US',evidence_url=base,attribution='Robert Connal, Renald Levesque and the Online Distributed Proofreading Team, from images supplied by Gallica (Bibliothèque nationale de France).',note_ja='原著本文の翻刻を用いた。電子版の商標・再頒布条件は https://www.gutenberg.org/policy/license.html を参照。'),description_ja='電子翻刻内の行範囲と、著者名を起点とする原文ブロック番号を記録した。折り返しを結合し、強調用の下線記号を文字範囲へ移した。')],scope=dict(included=[dict(source_id='pg12489',description_ja='著者の標題紙から序・全四十章・巻末目次までを翻訳対象とする。')],excluded=[dict(source_id='pg12489',description_ja='電子版作成者による配布・技術情報。')],known_gaps=[dict(source_id='pg12489',description_ja=f'初稿は {segs[-1]["id"]} まで。次の原文は {nxt}（{work} の対訳ID becq-{next_i-8:04d}）で、以降は未訳。')]),sections=list(sec.values()),segments=segs,workflow=dict(stage='translating',full_review=dict(status='not_started')))
class D(yaml.SafeDumper):
 def ignore_aliases(self,data):return True
D.add_representer(str,lambda dumper,s:dumper.represent_scalar('tag:yaml.org,2002:str',s,style='"'))
out=(Path(__file__).resolve().parent.parent/'drafts'/'theatre')/(work+'.yaml')
out.parent.mkdir(exist_ok=True,parents=True)
with out.open('x',encoding='utf-8',newline='\n') as output:
 yaml.dump(d,output,Dumper=D,allow_unicode=True,sort_keys=False,width=100000)
print(out,len(segs),sum(len(s['translation_ja']) for s in segs),nxt)


