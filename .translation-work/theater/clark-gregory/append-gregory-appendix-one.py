from datetime import date
from pathlib import Path
from hashlib import sha256
import re,sys,yaml
from lxml import html
from draft import Dumper,loc,segment,chapter
from gregory_more import multiline
work=Path(__file__).resolve().parent
root=work.parents[2]
sys.path.append(str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')))
from translation_yaml import validate_document
file=work.parent/'drafts/gregory/our-irish-theatre-1913-en-ja.yaml'
prior=file.read_bytes();d=yaml.safe_load(prior); body=prior.decode('utf-8'); sid='upenn-1913'; roottree=html.fromstring((work/'gregory.html').read_bytes()); tr=roottree.getroottree();main,=roottree.xpath('//section[@id="main"]');rank={n:i for i,n in enumerate(roottree.iter()) if isinstance(n.tag,str)}
assert d['segments'][-1]['id']=='section-binding-p010'
assert sha256((work/'gregory.html').read_bytes()).hexdigest()==d['sources'][0]['sha256']
lookup={}
for line in (work/'gregory-appendix-table-ja.txt').read_text(encoding='utf8').splitlines():
 if line.startswith('#'): batch=int(line[1:]);lookup[batch]=[]
 else: lookup[batch].append(line)
assert list(lookup)==list(range(1,7)) and list(map(len,lookup.values()))==[14,28,24,27,18,13]
au={
'W. B. Yeats':'W・B・イェイツ','Edward Martyn':'エドワード・マーティン','George Moore':'ジョージ・ムーア','Alice Milligan':'アリス・ミリガン','W. B. Yeats and George Moore':'W・B・イェイツ、ジョージ・ムーア','Douglas Hyde':'ダグラス・ハイド','"A.E."':'A・E','W. B. Yeats.':'W・B・イェイツ',"Seumas O'Cuisin":'シェイマス・オクーシン','Fred Ryan':'フレッド・ライアン','Lady Gregory':'グレゴリー夫人','J. M. Synge':'J・M・シング','Padraic Colum':'パードリック・コラム','Seumas McManus':'シェイマス・マクマナス','William Boyle':'ウィリアム・ボイル','Miss W. M. Letts':'W・M・レッツ嬢','Douglas Hyde and Lady Gregory':'ダグラス・ハイド、グレゴリー夫人','Wilfrid Scawen Blunt':'ウィルフリッド・スコーエン・ブラント','George Fitzmaurice':'ジョージ・フィッツモーリス','W. B. Yeats and Lady Gregory':'W・B・イェイツ、グレゴリー夫人','W. F. Casey':'W・F・ケイシー','Norreys Connell':'ノリーズ・コネル','Lennox Robinson':'レノックス・ロビンソン','Thomas MacDonogh':'トマス・マクドナ','D. L. Kelleher':'D・L・ケレハー','Lord Dunsany':'ダンセイニ卿','Bernard Shaw':'バーナード・ショー','R. J. Ray':'R・J・レイ','T. C. Murray':'T・C・マリー',"Seumas O'Kelly":'シェイマス・オケリー','St. John G. Ervine':'セント・ジョン・G・アーヴィン','Anon., first printed 1554':'作者不詳、1554年初刊','Anon., circa 1400':'作者不詳、1400年頃','Rutherford Mayne':'ラザフォード・メイン','circa 1400':'1400年頃','15th century':'15世紀','Joseph Campbell':'ジョゼフ・キャンベル','(Molière.)\nTranslated by\nLady Gregory':'モリエール\nグレゴリー夫人訳','(Maeterlinck.)':'メーテルリンク','(Sudermann.)\nTranslated by\nLady Gregory':'ズーダーマン\nグレゴリー夫人訳','(Goldoni.)\nTranslated by\nLady Gregory':'ゴルドーニ\nグレゴリー夫人訳','(Douglas Hyde.)\nTranslated by\nLady Gregory':'ダグラス・ハイド\nグレゴリー夫人訳','G. Sidney Paternoster':'G・シドニー・パターノスター','Gerhardt Hauptmann':'ゲルハルト・ハウプトマン','August Strindberg':'アウグスト・ストリンドベリ','John Guinan':'ジョン・ガイナン','Gertrude Robins':'ガートルード・ロビンズ','S. R. Day and G. D. Cummins':'S・R・デイ、G・D・カミンズ','Rabindranath Tagore':'ラビンドラナート・タゴール'}
months={x:i for i,ts in enumerate('Jan. Feb. Mar. Apr. May June July Aug. Sept. Oct. Nov. Dec.'.split(),1) for x in [ts]}
h1,h2=main.xpath('./p[382]|./h3[9]'); s0='appendices'; s1='appendix-01'; rows=[];groups=[];notes=[];refs=[]
def node_unit(key,sect,kind,node,ja,pp,src=None):
    xp=tr.getpath(node); return segment(key,sect,kind,src if src is not None else multiline(node),ja,loc(sid,pp,xp,anchor=pp),rank[node])
rows += [node_unit('appendices-heading',s0,'heading',h1,'付録','259'),node_unit('appendix-01-heading',s1,'heading',h2,'付録I\nアベイ劇団および前身団体の上演作品と初演日','261')]
sec=[chapter(s0,['appendices-heading']),chapter(s1,['appendix-01-heading'])];sec[1]['parent_id']=s0
mth=dy=yr=None; data_count=0;sheet_env=[]
col_header=set()
def flush(members,tab,next_no):
 if not members:return
 groups.append({'id':f'appendix-01-table-{tab:02}-{next_no:02}','kind':'table','members':members,'separator':'\n'})
def make_note(node_id,digit,mark,book,src_node):
  msg={2:'1909年、モールズワース・ホールにてアマチュア劇団が初演。',3:'1894年、ロンドンのアヴェニュー劇場で初演。'}[digit]
  n,=roottree.xpath(f'/html/body/section[4]/blockquote[{digit}]')
  nkey=f'gregory-note-{digit:02}-text'; np=node_unit(nkey,s1,'note_body',n,msg,'264')
  np['source_locations'][0]['anchor']=f'264-{digit-1}'
  sl=loc('paper-1913-ia','264');sl['url']='https://archive.org/download/ouririshtheatrec00greguoft/page/264.jpg'
  np['source_locations'].append(sl)
  reading=multiline(n)
  assert reading.startswith(str(digit)+' ') and book['source_text'].endswith(' '+str(digit))
  np['source_variants']=[{'kind':'comparison','text':mark+reading[1:],'description_ja':'1913年版原刊の原注記号。Penn電子翻刻は形式を連続番号に変更。','source_locations':[sl]}]
  book['source_variants']=[{'kind':'comparison','text':book['source_text'][:-2]+mark,'description_ja':'1913年版の原注呼出記号。','source_locations':[sl]}]
  ndict={'id':f'gregory-note-{digit:02}','origin':'author','label':mark,'form':'footnote','body':[{'segment_id':nkey}],'source_locations':[np['source_locations'][0],sl]}
  nsource=book['source_text'];nj=book['translation_ja'];mark_at=nj.index(mark)
  refs.append({'id':f'gregory-note-callout-{digit:02}','kind':'note','origin':'source','from':{'segment_id':book['id'],'source_span':{'start':len(nsource)-1,'end':len(nsource),'exact':str(digit)},'translation_span':{'start':mark_at,'end':mark_at+len(mark),'exact':mark}},'to':{'type':'note','id':ndict['id']},'status':'verified'})
  notes.append(ndict)
  return np
for tab,table in enumerate(main.xpath('./table[position()<=6]'),1):
 ppage=table.xpath('preceding::span[@class="pagenumber"]/@id')[-1]; assert ppage==str(260+tab)
 sub_count=1;members=[];grp_row=0
 for ir,(r,title_ja) in enumerate(zip(table.xpath('./tr'),lookup[tab],strict=True),1):
  entry=f'appendix-01-t{tab:02}-r{ir:02}'
  cell=r.xpath('./td|./th'); t=[multiline(c) for c in cell]
  if len(cell)==1:
   assert cell[0].get('colspan')=='5'
   flush(members,tab,sub_count); sub_count+=bool(members);members=[];grp_row=0
   rows.append(node_unit(entry+'-section',s1,'paragraph' if t[0].startswith('(') else 'heading',cell[0],title_ja,ppage))
   continue
  assert len(cell)==5 and t[3];data_count+=1;grp_row+=1
  if t[0]!='"': mth=months[t[0]]
  if t[1]!='"': dy=int(re.match(r'\d+',t[1]).group(0))
  if t[2] not in ('','"'): yr=int(re.match(r'\d+',t[2]).group(0))
  date(yr,mth,dy)
  source_on=' '.join(x for x in t[:3] if x)
  sr=node_unit(entry+'-date',s1,'table_cell',cell[0],f'{yr}年{mth}月{dy}日',ppage,source_on)
  sr['source_alignment']=[{'source_id':sid,'original_unit_id':f'dom-{rank[x]}','description_ja':tr.getpath(x)} for x in cell[:3]]
  addon=title_ja.split('｜')
  if not addon[0].startswith(('改作『','改訂版『','再演『')):addon[0]='『'+addon[0]+'』'
  title_ja='\n'.join(addon)
  call=r.xpath('.//a/@href')
  marker={'#264-1':(2,'*'),'#264-2':(3,'†')}.get(call[0]) if call else None
  if marker: title_ja+=marker[1]
  tit=node_unit(entry+'-title',s1,'table_cell',cell[3],title_ja,ppage)
  rows.extend([sr,tit]);members.extend([{'segment_id':sr['id'],'row':grp_row,'column':1},{'segment_id':tit['id'],'row':grp_row,'column':2}])
  if t[4]:
   rr=node_unit(entry+'-author',s1,'table_cell',cell[4],au[t[4]],ppage);rows.append(rr);members.append({'segment_id':rr['id'],'row':grp_row,'column':3})
  if marker: sheet_env.append(make_note(cell[3],*marker,tit,cell[3]))
 flush(members,tab,sub_count)
 assert grp_row>=1
# Keep document order for main body headings. Notes before the final appendix row list would confuse later continuation, so locate them first.
rows=rows[:2]+sheet_env+rows[2:]
assert data_count==114,(data_count,len(rows))
assert len(notes)==len(refs)==2 and rows[-1]['id']=='appendix-01-t06-r13-author'
def add(before, items, rootkey):
 global body
 if not items:return
 assert body.count(before)==1,before
 frag=yaml.dump({rootkey:items},Dumper=Dumper,sort_keys=False,allow_unicode=True,width=1000,indent=2).split('\n',1)[1].removesuffix('...\n')
 body=body.replace(before,frag+before,1)
add('"segments":',sec,'sections');add('"notes":',rows,'segments');add('"references":',notes,'notes');add('"workflow":',refs,'references');
end=body.rfind('\n...\n');assert end>body.index('"groups":'); frag=yaml.dump({'groups':groups},Dumper=Dumper,sort_keys=False,allow_unicode=True,width=1000,indent=2).split('\n',1)[1].removesuffix('...\n');body=body[:end+1]+frag+'...\n'
body=body.replace('        - "section-binding"\n  "excluded":','        - "section-binding"\n        - "appendices"\n        - "appendix-01"\n  "excluded":',1)
body,n=re.subn(r'("description_ja": "本文扉、第1章[^"\n]+)結び（253〜257頁）。',r'\g<1>結び（253〜257頁）、付録扉および付録Iの初演年表（259、261〜266頁）・原注2箇所。',body,count=1);assert n==1
body,n=re.subn(r'(?<="description_ja": ")現在の最終対訳：[^"\n]+','現在の最終対訳：appendix-01-t06-r13-author（原刊266頁）。次は付録II（p267）。前付の目次・図版一覧・口絵、図版画像、付録II以降、原注の残りは未収録。刊本の逐語照合と全文見直しは未実施。',body,count=1);assert n==1
res=yaml.safe_load(body)
assert d['segments']==res['segments'][:len(d['segments'])]
assert not (errors:=validate_document(res,repo_root=root)),errors
assert file.read_bytes()==prior
out=work/'gregory-appendix-1-check.yaml'; assert not out.exists(); out.write_bytes(body.encode('utf-8'));out.replace(file)
print(f'Valid {len(res["segments"])} segments; {len(rows)} new, {data_count} performance records, {len(groups)} table groups through p266; chars {sum(len(s["translation_ja"]) for s in res["segments"])}; SHA256 {sha256(file.read_bytes()).hexdigest()}')
