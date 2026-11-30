from pathlib import Path
from hashlib import sha256
import json,re,sys
import yaml
from lxml import html
from draft import Dumper,loc,segment,chapter
from gregory_more import multiline
work=Path(__file__).resolve().parent
root=work.parents[2]
site=(Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml')
sys.path.append(str(site/'scripts'))
from translation_yaml import validate_document,image_dimensions
file=work.parent/'drafts/gregory/our-irish-theatre-1913-en-ja.yaml'
ch_number,batch_number,start,old_id=tuple(sys.argv[1:5])
start=int(start); is_app=ch_number.startswith('appendix-'); chapter_id=ch_number if is_app else 'section-binding' if ch_number=='binding' else f'chapter-{int(ch_number):02}'
prior=file.read_bytes();doc=yaml.safe_load(prior)
assert doc['segments'][-1]['id']==old_id
body=prior.decode('utf-8')
assert '\r' not in body
def add(before, items, root_key):
    global body
    if not items:return
    assert body.count(before)==1
    frag=yaml.dump({root_key:items},Dumper=Dumper,sort_keys=False,allow_unicode=True,width=1000,indent=2).split('\n',1)[1]
    body=body.replace(before,frag+before,1)
def scope_edit(pattern,value):
    global body
    body,n=re.subn(r'(?<="description_ja": ")'+pattern+r'[^"\r\n]+',value,body,count=1);assert n==1
raw=(work/'gregory.html').read_bytes()
src=doc['sources'][0]
assert sha256(raw).hexdigest()==src['sha256']
tree=html.fromstring(raw)
main=tree.xpath('//section[@id="main"]')[0]
positions={n:i for i,n in enumerate(tree.iter()) if isinstance(n.tag,str)}
batch_part=ch_number if is_app or ch_number=='binding' else f'ch{int(ch_number):02}'
tp=work/f'gregory-{batch_part}-batch-{int(batch_number):02}.json'
batches=json.loads(tp.read_text(encoding='utf-8'))
# Match each contiguous textual node instead of only trusting the list index.
prior_node=next(r for r in reversed(doc['segments']) if r['kind']!='note_body')
zero=positions[tree.xpath(prior_node['source_locations'][0]['xpath'])[0]]
rows=[];assets=[];figures=[];references=[];groups={};own_chapter=False;first_pos=None;last_pos=None
for index,(xp,record) in enumerate(batches.items(),start):
    n,=main.xpath('./'+xp)
    page=n.xpath('preceding::span[@class="pagenumber"]/@id')[-1]
    marker=n.xpath('.//span[@class="pagenumber"]/@id')
    page_end=marker[-1] if marker else page
    key=f'{chapter_id}-p{index:03}'
    actual_pos=positions[n]
    if isinstance(record,str):
        ja=record
        cfg={}
    else:
        cfg=record
        ja=cfg['ja']
    kind=cfg.get('kind','paragraph')
    skey=page
    original=multiline(n,blank=kind=='verse')
    if n.tag=='h3':
        assert index==0
        own_chapter=True
        if is_app:
            rx={'appendix-02':'II','appendix-03':'III','appendix-04':'IV','appendix-05':'V'}
            assert original.startswith('APPENDIX '+rx[ch_number])
            skey=page
        elif ch_number!='binding':
            romans=['I','II','III','IV','V','VI','VII','VIII','IX','X']
            skey=romans[int(ch_number)-1]
            first='CHAPTER '+skey
            assert original.startswith(first)
            original=first+'\n'+original[len(first):].lstrip()
        else:
            assert original=='THE BINDING' and page=='253'
        key=f'{chapter_id}-heading';kind='heading'
    if cfg.get('selected_paper_plate'):
        assert xp=='p[466]' and page=='296' and not original
        img,=n.xpath('.//img'); assert img.get('src')=='296.gif'
        plate=json.loads((work/'gregory-1913-plates/letter-source-note.json').read_bytes())
        local_img=work/'gregory-1913-plates'/plate['filename']; raw_img=local_img.read_bytes(); mid='image/jpeg'
        assert len(raw_img)==plate['bytes'] and sha256(raw_img).hexdigest()==plate['sha256'] and image_dimensions(local_img,mid)==(plate['width'],plate['height'])
        loc_p=loc('paper-1913-ia','296');loc_p.update(pdf_page=plate['pdf_page'],url=plate['source_url'])
        loc_d=loc(src['id'],'296',tree.getroottree().getpath(img),anchor='296')
        loc_d['url']='https://digital.library.upenn.edu/women/gregory/theatre/296.gif'
        fid=plate['id']+'-figure'
        assets.append({'id':plate['id'],'status':'available','path':'assets/'+doc['work_id']+'/'+plate['filename'],'media_type':mid,'rights':{'status':'unknown','note_ja':plate['rights'],'attribution':'シカゴの無署名書簡（1912年2月5日）。オーガスタ・グレゴリー『私たちのアイルランド演劇』1913年刊296頁。','evidence_url':plate['source_url']},'source_locations':[loc_p,loc_d],**{k:plate[k] for k in ('sha256','bytes','width','height')}})
        figures.append({'id':fid,'asset_id':plate['id'],'caption_ja':None,'alt_ja':plate['alt'],'placement':{'anchor_type':'segment','anchor_id':key,'position':'before'},'required':True,'caption_segment_ids':[key]})
        here=dict(loc_p,source_sequence=actual_pos)
        rows.append({'id':key,'section_id':chapter_id,'kind':'figure_text','origin':'translator','source_text':None,'source_languages':[],'source_locations':[here],'translation_ja':ja,'translation_status':'draft'})
        excerpt,=[old for old in doc['segments'] if old['source_locations'][0].get('xpath')=='/html/body/section[3]/p[364]']
        q='脅迫状が来ていました'; ii=excerpt['translation_ja'].index(q); ej=excerpt['source_text']; e='a threatening letter'; j=ej.index(e)
        ref1={'id':'gregory-ref-letter-main-to-plate','kind':'figure','origin':'translator','status':'verified','label':'原刊296頁の書簡の図版','from':{'segment_id':excerpt['id'],'translation_span':{'start':ii,'end':ii+len(q),'exact':q},'source_span':{'start':j,'end':j+len(e),'exact':e}},'to':{'type':'figure','id':fid},'evidence':[loc_p]}
        ref2={'id':'gregory-ref-letter-plate-to-main','kind':'cross_reference','origin':'translator','status':'verified','label':'第7章の記述へ','from':{'segment_id':key},'to':{'type':'segment','id':excerpt['id']},'evidence':[loc_p]}
        references.extend([ref1,ref2]);first_pos=actual_pos if first_pos is None else first_pos;last_pos=actual_pos
        continue
    if n.xpath('.//img'):
        kind='figure_text'
        img,=n.xpath('.//img')
        original=original.replace(' From a drawing','\nFrom a drawing')
        element=img.get('src')
        figid=f'{chapter_id}-plate-{element.split(".",1)[0]}'
        extra=loc(src['id'],page,tree.getroottree().getpath(img),anchor=page)
        extra['url']='https://digital.library.upenn.edu/women/gregory/theatre/'+element
        assets.append({'id':figid,'status':'planned','path':'assets/'+doc['work_id']+'/'+element,'media_type':'image/gif',
                      'rights':{'status':'unknown','note_ja':'同版の画像照合と配布条件は未確定。画家の原刊帰属は対訳キャプションに記録。'},
                      'source_locations':[extra]})
        figures.append({'id':figid+'-figure','asset_id':figid,'caption_ja':None,'alt_ja':cfg.get('alt_ja'),
                       'placement':{'anchor_type':'segment','anchor_id':key,'position':'before'},
                       'required':True,'caption_segment_ids':[key]})
    assert original.strip() and ja.strip()
    assert actual_pos>(last_pos if last_pos is not None else zero)
    first_pos=actual_pos if first_pos is None else first_pos
    last_pos=actual_pos
    row=segment(key,chapter_id,kind,original,ja,loc(src['id'],page,tree.getroottree().getpath(n),printed_page_end=page_end,anchor=skey),actual_pos)
    pvariant=cfg.get('paper_variant')
    if pvariant:
        lhs,rhs,ppage,why=pvariant
        assert original.count(lhs)==1
        sl=loc('paper-1913-ia',ppage)
        sl['url']=f'https://archive.org/download/ouririshtheatrec00greguoft/page/{ppage}.jpg'
        row['source_variants']=[{'kind':'comparison','text':original.replace(lhs,rhs,1),'description_ja':why,'source_locations':[sl]}]
    voices=cfg.get('attributions',[])
    if 'attribution' in cfg: voices=[cfg['attribution']]
    for attribution in voices:
        who={'synge':('ジョン・ミリントン・シング','John Millington Synge'),
             'symons':('アーサー・シモンズ','Arthur Symons'),
             'shaw':('バーナード・ショー','Bernard Shaw'),
             'counsel':('弁護士（氏名不詳）','Counsel (unnamed)'),
             'yeats':('W・B・イェイツ','William Butler Yeats'),
             'rothenstein':('ウィリアム・ローゼンスタイン','William Rothenstein'),
             'united-irish-american-ny':('ニューヨーク・アイルランド系アメリカ人諸団体連合','United Irish-American Societies of New York'),
             'chicago-record-herald':('シカゴの『レコード・ヘラルド』紙（記者氏名不詳）','Chicago Record-Herald (author unnamed)'),
             'chicago-daily-tribune':('シカゴの『デイリー・トリビューン』紙（記者氏名不詳）','Chicago Daily Tribune (author unnamed)'),
             'philadelphia-north-american':('フィラデルフィアの『ノース・アメリカン』紙（記者氏名不詳）','The Philadelphia North American (author unnamed)'),
             'new-york-evening-sun':('『ニューヨーク・イヴニング・サン』紙（聞き手氏名不詳）','New York Evening Sun (interviewer unnamed)'),
             'greater-boston-irish-county':('大ボストン地域アイルランド郡人会','Irish County Associations of Greater Boston'),
             'new-york-times':('『ニューヨーク・タイムズ』紙（記者氏名不詳）','The New York Times (author unnamed)'),
             'quinn':('ジョン・クイン','John Quinn'),
             'new-york-sun':('『ニューヨーク・サン』紙（記者氏名不詳）','The New York Sun (author unnamed)'),
             'blake':('ウィリアム・ブレイク','William Blake'),
             'burns':('ロバート・バーンズ','Robert Burns'),
             'nation':('『ネイション』誌（署名なし）','The Nation (unsigned)'),
             'william-james':('ウィリアム・ジェイムズ','William James'),
             'gallagher':('J・T・ギャラガー博士','J. T. Gallagher'),
             'gaelic-american':('『ゲーリック・アメリカン』紙（執筆者不詳）','The Gaelic American (author unnamed)'),
             'america':('『アメリカ』誌（執筆者不詳）','America (author unnamed)'),
             'mary-mcwhorter':('メアリー・F・マクウォーター','Mary F. McWhorter'),
             'theodore-roosevelt':('セオドア・ルーズベルト','Theodore Roosevelt'),
             'mary-boyle-oreilly':('メアリー・ボイル・オライリー','Mary Boyle O’Reilly'),
             'freemans-journal':('『フリーマンズ・ジャーナル』紙（執筆者不詳）','The Freeman’s Journal (author unnamed)'),
             'new-york-journal':('ニューヨークの『ジャーナル』紙（執筆者不詳）','New York Journal (author unnamed)'),
             'chicago-poet-unnamed':('シカゴの『デイリー・トリビューン』紙掲載詩（作者不詳）','Chicago Daily Tribune poem (author anonymous)'),
             'leahy':('ウィリアム・A・リーヒー','William A. Leahy'),
             'providence-committee':('プロヴィデンスの抗議委員会','Providence protest committee'),
             'aloysius-society':('アロイシアス真理協会','The Aloysius Truth Society'),
             'castle-official':('ダブリン城の常任官（氏名不詳）','Permanent official in Dublin Castle (unnamed)')}[attribution['who']]
        voice=dict(voice='quoted_person',name_ja=who[0],name_original=who[1],evidence_ja=attribution['date'])
        if attribution.get('source_from'):
            si=original.index(attribution['source_from'])
            ji=ja.index(attribution['ja_from'])
            end_s=original.index(attribution['source_until'],si) if attribution.get('source_until') else len(original)
            end_ja=ja.index(attribution['ja_until'],ji) if attribution.get('ja_until') else len(ja)
            assert si<end_s and ji<end_ja
            voice['source_span']={'start':si,'end':end_s,'exact':original[si:end_s]}
            voice['translation_span']={'start':ji,'end':end_ja,'exact':ja[ji:end_ja]}
        row.setdefault('attributions',[]).append(voice)
    if cfg.get('group'): groups.setdefault(cfg['group'],[]).append(key)
    rows.append(row)
covered=[]
for parent in main:
    candidates=parent.xpath('./p') if parent.tag=='div' and parent.xpath('./p') else [parent]
    for item in candidates:
        if not isinstance(item.tag,str): continue
        if zero<positions[item]<=last_pos and item.tag not in ('span','hr') and (multiline(item).strip() or item.xpath('.//img')):
            covered.append(positions[item])
assert all(p in {row['source_locations'][0]['source_sequence'] for row in rows} for p in covered)
if own_chapter:
    sec=chapter(chapter_id,[f'{chapter_id}-heading'])
    if is_app: sec['parent_id']='appendices'
    add('"segments":',[sec],'sections')
    inclus='  "excluded":'
    body=body.replace(inclus,'        - "'+chapter_id+'"\n'+inclus,1)
note_rows=[]
if ch_number=='7' and batch_number=='5':
    note_body,=tree.xpath('/html/body/section[4]/blockquote[1]')
    note_anchor='202-1'
    nkey='gregory-note-01-text'
    note_id='gregory-note-01'
    nloc=loc(src['id'],'202',tree.getroottree().getpath(note_body),anchor=note_anchor)
    nsource=multiline(note_body)
    assert nsource=='1 See extract in appendix.'
    note_rows.append(segment(nkey,chapter_id,'note_body',nsource,'1　付録の抜粋を参照。',nloc,positions[note_body]))
    caller,=[r for r in rows if r['source_locations'][0]['xpath'].endswith('/p[280]')]
    call=tree.xpath(caller['source_locations'][0]['xpath'])[0]
    assert call.xpath('.//a[sup]/@href')==['#202-1']
    enspan=caller['source_text'].index('1 There')
    jasp=caller['translation_ja'].index('［1］')
    add('"workflow":',note_rows,'segments')
    notes=[{'id':note_id,'origin':'author','label':'1','form':'footnote','body':[{'segment_id':nkey}],'source_locations':[nloc]}]
    refs=[{'id':'gregory-note-callout-01','kind':'note','origin':'source','from':{'segment_id':caller['id'],'source_span':{'start':enspan,'end':enspan+1,'exact':'1'},'translation_span':{'start':jasp,'end':jasp+3,'exact':'［1］'}},'to':{'type':'note','id':note_id},'status':'verified'}]
add('"notes":' if '\n"notes":' in body else '"workflow":',rows,'segments')
if ch_number=='appendix-04':
    new_notes=[]; new_note_rows=[]
    for i,anchor,page,author,ja,callers in [
         (4,'307-1','307','グレゴリー','1　『鋳掛屋の婚礼』も『何もないところ』も、当劇団が上演したことは一度もない。──A・G',[(528,'4','Wedding. 4'),(530,'5','Nothing 5')]),
         (5,'311-1','311','グレゴリー','1　『キャスリーン伯爵夫人』の初演は1899年。『キャスリーン・ニ・フーリハン』の執筆は1902年。',[(553,'1','thing. 1')]),
         ]:
        path=f'/html/body/section[4]/blockquote[{i}]'
        n,=tree.xpath(path); nr=multiline(n); assert nr[0]==str(i)
        nloc=loc(src['id'],page,path,anchor=anchor); nloc['source_sequence']=positions[n]
        ploc=loc('paper-1913-ia',page); ploc['url']=f'https://archive.org/download/ouririshtheatrec00greguoft/page/{page}.jpg'
        nid=f'gregory-note-0{i}'; sid=nid+'-text'
        item=segment(sid,chapter_id,'note_body',nr,ja,nloc,positions[n])
        item['source_locations'].append(ploc)
        item['source_variants']=[{'kind':'comparison','text':'1'+nr[1:],'description_ja':f'1913年原刊{page}頁では同頁内の注番号1。Penn翻刻は通し番号{i}に置換。','source_locations':[ploc]}]
        new_note_rows.append(item)
        new_notes.append({'id':nid,'origin':'author','label':'1','form':'footnote','body':[{'segment_id':sid}],'source_locations':[nloc,ploc]})
        for index_call,(x,label,needle) in enumerate(callers,1):
            caller,=[q for q in rows if q['source_locations'][0]['xpath'].endswith(f'/p[{x}]')]
            en=caller['source_text']; ja=caller['translation_ja']
            s=en.index(needle)+len(needle)-1;j=ja.index('［1］')
            references.append({'id':f'{nid}-callout-{index_call}','kind':'note','origin':'source','from':{'segment_id':caller['id'],'source_span':{'start':s,'end':s+1,'exact':label},'translation_span':{'start':j,'end':j+3,'exact':'［1］'}},'to':{'type':'note','id':nid},'status':'verified','evidence':[ploc]})
    add('"notes":',new_note_rows,'segments')
    add('"references":',new_notes,'notes')
if note_rows:
    body=body.replace('"workflow":',yaml.dump({'notes':notes,'references':refs},Dumper=Dumper,sort_keys=False,allow_unicode=True,width=1000,indent=2).removesuffix('...\n')+'"workflow":',1)
add('"figures":',assets,'assets')
add('"groups":',figures,'figures')
if references: add('"workflow":',references,'references')
if groups:
    g=[{'id':gid,'kind':'quotation','members':[{'segment_id':e} for e in units],'separator':'\n'} for gid,units in groups.items()]
    gf=yaml.dump({'groups':g},Dumper=Dumper,sort_keys=False,allow_unicode=True,width=1000,indent=2).split('\n',1)[1]
    end_start=next(m.start() for m in re.finditer(r'^\.\.\.\n',body,flags=re.M) if m.start()>body.index('"groups":'))
    assert re.fullmatch(r'(?:(?:\.\.\.)?\n)+',body[end_start:])
    if gf.endswith('...\n'): gf=gf[:-4]
    body=body[:end_start]+gf+'...\n'
last=rows[-1]['id']; pn=rows[-1]['source_locations'][0].get('printed_page_end',rows[-1]['source_locations'][0]['printed_page'])
if ch_number=='appendix-05':
    scope_edit('本文扉、第1〜7章','本文扉、第1〜7章（原刊1〜252頁）、結び（253〜257頁）、付録扉、付録I〜V（261〜319頁）と全原注。')
    gap='前付の照合・図版の取り込みを進める。'
elif ch_number=='appendix-04':
    scope_edit('本文扉、第1〜7章','本文扉、第1〜7章（原刊1〜252頁）、結び（253〜257頁）、付録扉と付録I〜IV（261〜313頁）、全原注。')
    gap='次は原刊314頁の付録V。'
elif ch_number=='appendix-03':
    suffix='付録III全文（280〜305頁）。' if batch_number=='5' else '付録III連続初稿（280〜'+pn+'頁）。'
    scope_edit('本文扉、第1〜7章','本文扉、第1〜7章（原刊1〜252頁）、結び（253〜257頁）、付録扉、付録I（261〜266頁）、付録II（267〜279頁）、原注1〜3、'+suffix)
    gap='次は原刊306頁の付録IV。' if batch_number=='5' else f'次は直後の本文（{chapter_id}-p{index+1:03}）。'
elif ch_number=='appendix-02':
    suffix='付録II全文（267〜279頁）。' if batch_number=='2' else '付録II連続初稿（267〜'+pn+'頁）。'
    scope_edit('本文扉、第1(?:章|〜7章)','本文扉、第1〜7章（原刊1〜252頁）、結び（253〜257頁）、付録扉と付録I（259、261〜266頁）、原注1〜3、'+suffix)
    gap='次は原刊280頁「付録III」。' if batch_number=='2' else f'次は直後の本文（{chapter_id}-p{index+1:03}）。'
elif ch_number=='binding':
    scope_edit('本文扉、第1章','本文扉、第1章（原刊1〜49頁）、第2章（50〜77頁）、第3章（78〜108頁）、第4章（109〜118頁）、第5章（119〜139頁）、第6章（140〜168頁）、第7章（169〜252頁）の本文全文（書簡・詩・引用・図版キャプションを含む）、第7章原注1、結び（253〜257頁）。')
    gap='次は原刊259頁「付録」の扉と261頁の付録I。'
elif ch_number=='5' and batch_number=='4':
    scope_edit('本文扉、第1章','本文扉、第1章（原刊1〜49頁）、第2章（50〜77頁）、第3章（78〜108頁）、第4章（109〜118頁）、第5章（119〜139頁）の本文全文（書簡・詩・引用・図版キャプションを含む）。')
    gap='次は原刊140頁の第6章「城との争い」の章見出し（chapter-06-heading）。'
elif ch_number=='6' and batch_number=='5':
    scope_edit('本文扉、第1章','本文扉、第1章（原刊1〜49頁）、第2章（50〜77頁）、第3章（78〜108頁）、第4章（109〜118頁）、第5章（119〜139頁）、第6章（140〜168頁）の本文全文（書簡・詩・引用・図版キャプションを含む）。')
    gap='次は原刊169頁の第7章「アメリカでの『西の国の人気者』」の見出し（chapter-07-heading）。'
elif ch_number=='7' and batch_number=='10':
    scope_edit('本文扉、第1章','本文扉、第1章（原刊1〜49頁）、第2章（50〜77頁）、第3章（78〜108頁）、第4章（109〜118頁）、第5章（119〜139頁）、第6章（140〜168頁）、第7章（169〜252頁）の本文全文（書簡・詩・引用・図版キャプションを含む）と第7章原注1。')
    gap='次は原刊253頁「結び」の見出し（section-binding-heading）。'
elif ch_number=='7':
    scope_edit('本文扉、第1章','本文扉、第1章（原刊1〜49頁）、第2章（50〜77頁）、第3章（78〜108頁）、第4章（109〜118頁）、第5章（119〜139頁）、第6章（140〜168頁）の本文全文（書簡・詩・引用・図版キャプションを含む）、第7章連続初稿（169〜'+pn+'頁）。')
    gap=f'次は直後の本文（{chapter_id}-p{index+1:03}）。'
elif ch_number=='6':
    scope_edit('本文扉、第1章','本文扉、第1章（原刊1〜49頁）、第2章（50〜77頁）、第3章（78〜108頁）、第4章（109〜118頁）、第5章（119〜139頁）の本文全文（書簡・詩・引用・図版キャプションを含む）、第6章連続初稿（140〜'+pn+'頁）。')
    gap=f'次は直後の本文（{chapter_id}-p{index+1:03}）。'
else:
    scope_edit('本文扉、第1章','本文扉、第1章（原刊1〜49頁）、第2章（50〜77頁）、第3章（78〜108頁）、第4章（109〜118頁）の本文全文（書簡・詩・引用・図版キャプションを含む）、第5章連続初稿（119〜'+pn+'頁）。')
    gap=f'次は直後の本文（{chapter_id}-p{index+1:03}）。'
scope_edit('現在の最終対訳：',f'現在の最終対訳：{last}（原刊{pn}頁）。'+gap+('前付の目次・図版一覧・口絵と残る図版画像の取込は未了。刊本の逐語照合と全文見直しは未実施。' if ch_number in ('appendix-04','appendix-05') else '前付の目次・図版一覧・口絵、以後の本文、図版画像、付録と原注の残りは未収録。刊本の逐語照合と全文見直しは未実施。'))
res=yaml.safe_load(body)
assert doc['segments']==res['segments'][:len(doc['segments'])]
staged=[a for a in res.get('assets',[]) if a['status']=='available' and not (root/a['path']).is_file()]
for a in staged:
    f=work/'gregory-1913-plates'/Path(a['path']).name
    assert f.is_file() and len(f.read_bytes())==a['bytes'] and sha256(f.read_bytes()).hexdigest()==a['sha256']
    assert image_dimensions(f,a['media_type'])==(a['width'],a['height'])
assert not (errors:=validate_document(res,repo_root=None if staged else root)),errors
assert file.read_bytes()==prior
tmp=work/'gregory-draft-check.yaml'; assert not tmp.exists()
tmp.write_bytes(body.encode('utf8')); tmp.replace(file)
print(f'Valid {len(res["segments"])} segments; {len(rows)} new through {last} p.{pn}; {sum(len(s["translation_ja"]) for s in res["segments"])} chars; SHA256 {sha256(file.read_bytes()).hexdigest()}')

