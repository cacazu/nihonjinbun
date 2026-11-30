from pathlib import Path
from hashlib import sha1,sha256
from copy import deepcopy
import re,json,sys
import yaml
from lxml import html
from draft import Dumper,loc,segment,chapter
from gregory_more import multiline
work=Path(__file__).resolve().parent;root=work.parents[2]
sys.path.insert(0,str((Path(__file__).resolve().parents[4] / 'book-sources/translated-yaml/scripts')))
from translation_yaml import validate_document,image_dimensions
file=work.parent/'drafts/gregory/our-irish-theatre-1913-en-ja.yaml'
prior=file.read_bytes()
assert sha256(prior).hexdigest()=='7a18626ae25746ce28ba3faf9d215db52b92dbdbbd0582f429adbcea59846f4e'
doc=yaml.safe_load(prior); res=deepcopy(doc)
front_manifest=json.loads((work/'gregory-1913-plates/assets-verified.json').read_bytes())
pdf=(work/'gregory-1913-plates/ouririshtheatrec00greguoft.pdf').read_bytes()
assert (len(pdf),sha1(pdf).hexdigest())==(front_manifest['pdf_bytes'],front_manifest['pdf_sha1'])
res['sources'][1]['description_ja']='同年同版紙面。ページ境界と電子版の疑義を照合。前付の扉・著作権表示・目次・図版一覧は原刊確認済み。'
res['sources'][0]['transcription_rights']['note_ja']='ペンシルベニア大学デジタルライブラリの A Celebration of Women Writers 版、メアリー・マーク・オッカーブルーム編集。独自の案内、電子版の図版バイナリは収録しない。電子版の改番・誤リンクは原刊に照合し、校異と対訳の参照先を区別した。引用したテキストは原刊紙面に照合する。'
res['sources'][1]['transcription_rights']['note_ja']='紙面を本稿の照合に使用。図版のページ画像は個別の帰属・権利記載のあるもののみ取り込む。'
raw=(work/'gregory.html').read_bytes(); assert sha256(raw).hexdigest()==res['sources'][0]['sha256']
tree=html.fromstring(raw);front,=tree.xpath('/html/body/section[2]')
paths=tree.getroottree(); seq={n:i for i,n in enumerate(tree.iter()) if isinstance(n.tag,str)}
def paper(page,pageno):
 o=loc('paper-1913-ia',page)
 o.update(pdf_page=pageno,url=f'https://archive.org/details/ouririshtheatrec00greguoft/page/n{pageno-1}/mode/1up')
 return o
def location(n,printed,pdf_page):
 return (loc('upenn-1913',printed,paths.getpath(n),anchor=printed),paper(printed,pdf_page))
def visible(p):
 en=multiline(p)
 return re.sub(r'\s+([.,])',r'\1',en)
rows=[];refs=[]
def src(sid,sec,kind,selector,ja,printed,pdf_page):
 node,=front.xpath('./'+selector);a,b=location(node,printed,pdf_page)
 r=segment(sid,sec,kind,visible(node),ja,a,seq[node]);r['source_locations'].append(b);rows.append(r);return node,r
def part(value,s):
 z=value.index(s);return dict(start=z,end=z+len(s),exact=s)
def ref(sid,row,kind,dest,label,evidence,src_phrase,ja_phrase):
 refs.append({'id':sid,'kind':kind,'origin':'source','label':label,'from':{'segment_id':row['id'],'source_span':part(row['source_text'],src_phrase),'translation_span':part(row['translation_ja'],ja_phrase)},'to':dest,'status':'verified','evidence':[evidence]})
def sec(sid,head,kind):
 item=chapter(sid,head);item['kind']=kind;return item
new_sections=[sec('front-portrait',[],'section'),sec('front-title',['front-title-heading'],'section'),sec('front-original-contents',['front-contents-heading','front-contents-appendices-heading'],'section'),sec('front-original-illustrations',['front-illustrations-heading'],'section')]
front_figure='gregory-frontispiece-figure';front_figure_caption='front-portrait-signature'
node,=front.xpath('./p[1]'); src_img,=node.xpath('./img')
a,b=location(src_img,'frontispiece',8);a['url']='https://digital.library.upenn.edu/women/gregory/theatre/front-page.gif'
a['source_sequence']=seq[src_img]; b['source_sequence']=seq[src_img]; src_sig='Augusta Gregory'
r=segment(front_figure_caption,'front-portrait','figure_text',src_sig,'オーガスタ・グレゴリー',b,seq[src_img]); rows.append(r)
src('front-title-heading','front-title','heading','p[2]','私たちのアイルランド演劇\n自伝の一章','i',11)
src('front-title-byline','front-title','paragraph','p[4]','グレゴリー夫人 著','i',11)
src('front-title-illustrated','front-title','paragraph','p[6]','図版入り','i',11)
src('front-title-imprint','front-title','paragraph','p[8]','G・P・パトナムズ・サンズ\nニューヨークおよびロンドン\nニッカーボッカー・プレス\n1913年','i',11)
src('front-title-original-copyright','front-title','paragraph','p[9]','1913年、グレゴリー夫人に著作権。','ii',12)
src('front-title-original-press','front-title','paragraph','p[10]','ニッカーボッカー・プレス、ニューヨーク。','ii',12)
src('front-contents-heading','front-original-contents','heading','h3[1]','原刊目次','iii',13)
src('front-contents-column-headings','front-original-contents','paragraph','table[1]/tr[1]','章　頁','iii',13)
chapter_targets=[s for s in doc['segments'] if re.fullmatch('chapter-0[1-7]-heading',s['id'])]
chapter_targets.append(next(x for x in doc['segments'] if x['id']=='section-binding-heading'))
for ix,target in enumerate(chapter_targets,1):
 x=ix+1; sel=f'table[1]/tr[{x}]'; n,=front.xpath('./'+sel)
 en_title=multiline(n.xpath('.//a')[0]);pn=multiline(n.xpath('td[last()]')[0])
 ja_title=target['translation_ja'].split('\n')[-1]
 ja=f'第{ix}章　{ja_title}　{pn}頁' if ix<8 else f'{ja_title}　{pn}頁'
 n,row=src(f'front-contents-main-{ix:02}','front-original-contents','paragraph',sel,ja,'iii',13)
 assert pn==target['source_locations'][0]['printed_page']
 ref(row['id']+'-ref',row,'cross_reference',{'type':'segment','id':target['id']},'原刊参照頁 '+pn,paper('iii',13),en_title,ja_title)
src('front-contents-appendices-heading','front-original-contents','heading','h3[2]','付録','iii',13)
appts=[x for x in doc['segments'] if re.fullmatch('appendix-0[1-5]-heading',x['id'])]
for ix,(rom,target) in enumerate(zip(['I','II','III','IV','V'],appts,strict=True),1):
 sel=f'table[2]/tr[{ix}]'; n,=front.xpath('./'+sel)
 en_title=multiline(n.xpath('.//a')[0]);pn=multiline(n.xpath('td[last()]')[0])
 ja_title=target['translation_ja'].split('\n')[-1] if ix<5 else '支持者から見た私たち'
 n,row=src(f'front-contents-appendix-{ix:02}','front-original-contents','paragraph',sel,f'付録{rom}　{ja_title}　{pn}頁','iii',13)
 assert pn==target['source_locations'][0]['printed_page']
 ref(row['id']+'-ref',row,'cross_reference',{'type':'segment','id':target['id']},'原刊参照頁 '+pn,paper('iii',13),en_title,ja_title)
src('front-illustrations-heading','front-original-illustrations','heading','h3[3]','原刊図版一覧','v',15)
src('front-illustrations-column-heading','front-original-illustrations','paragraph','table[3]/tr[1]','頁','v',15)
for ix,(target,main_title,credit,pnl) in enumerate([
 (front_figure,'グレゴリー夫人',None,'口絵'),
 ('chapter-01-figure-abbey','ダブリンのアベイ劇場','アイルランド、キーオ兄弟社撮影。','40頁'),
 ('chapter-03-figure-sara','サラ・オールグッド嬢','ロバート・グレゴリーの素描。','80頁'),
 ('chapter-05-plate-120-figure','J・M・シング','ロバート・グレゴリーの1904年の素描。','120頁'),
],1):
 sel=f'table[3]/tr[{ix+1}]'
 n,row=src(f'front-illustration-{ix:02}','front-original-illustrations','paragraph',sel,
            f'{main_title}　{pnl}'+(('\n'+credit) if credit else ''),'v',15)
 en_title=multiline(n.xpath('.//a')[0])
 ref(row['id']+'-ref',row,'figure',{'type':'figure','id':target},f'原刊図版、{pnl}',paper('v',15),en_title,main_title)
by_id={x['id']:x for x in res['assets']}
new_fig={'id':front_figure,'asset_id':'gregory-frontispiece','caption_ja':None,'alt_ja':None,'placement':{'anchor_type':'segment','anchor_id':front_figure_caption,'position':'before'},'required':True,'caption_segment_ids':[front_figure_caption]}
res['figures'].insert(0,new_fig)
res['assets'].insert(0,{'id':'gregory-frontispiece','source_locations':[a]})
image_info={
 'gregory-frontispiece':('frontispiece','グレゴリー夫人の肖像写真。写真家不詳。グレゴリー夫人の自筆署名。','1913年刊の口絵で、写真家の表示なし。署名は被写体であるオーガスタ・グレゴリー本人のもの。米国では1913年公表、日本では旧法の写真保護期間に最長の戦時加算を考慮しても満了。','https://kokkai.ndl.go.jp/simple/detail?minId=114505077X01319990611&spkNum=26'),
 'abbey-theatre-plate':('40','アイルランド、キーオ兄弟社撮影。','1913年刊の40頁対向写真。米国では1913年公表、日本では旧法の写真保護期間に最長の戦時加算を考慮しても満了。紙面画像を右90度回転して正立させている。','https://kokkai.ndl.go.jp/simple/detail?minId=114505077X01319990611&spkNum=26'),
 'sara-allgood-plate':('80','ロバート・グレゴリーの素描。','1913年刊の80頁対向図版。画家ロバート・グレゴリー（1918年没）。米国では1913年公表、日本では保護期間満了。','https://catalogue.nli.ie/Collection/vtls000029624'),
 'chapter-05-plate-120':('120','ロバート・グレゴリーの1904年の素描。','1913年刊の120頁対向図版。画家ロバート・グレゴリー（1918年没）。米国では1913年公表、日本では保護期間満了。','https://catalogue.nli.ie/Record/vtls000635865'),
}
by_id={x['id']:x for x in res['assets']}
for rec in front_manifest['assets']:
 id=rec['id'];x=by_id[id]
 printed,attribution,rights,evidence=image_info[id]
 ploc=paper(printed,rec['pdf_page']);assert ploc['url']==rec['page_url']
 x.update(status='available',path='assets/'+doc['work_id']+'/'+rec['filename'],media_type='image/jpeg',rights={'status':'public_domain','jurisdiction':'JP, US','attribution':attribution,'note_ja':rights,'evidence_url':evidence},source_locations=[ploc]+x['source_locations'],**{k:rec[k] for k in ('bytes','sha256','width','height')})
 f,=[f for f in res['figures'] if f['asset_id']==id]
 f['alt_ja']=rec['alt_ja'].replace('アベイ劇場','アベイ劇場')
res['sections']=new_sections+res['sections']
old_ids={s['id'] for s in res['segments']}
assert not old_ids&{r['id'] for r in rows}
res['segments']=rows+res['segments']
res['references']=refs+res['references']
res['scope']['included'][0]['section_ids']=[s['id'] for s in res['sections']]
res['scope']['included'][0]['description_ja']='原刊口絵・扉・著作権頁・目次・図版一覧、本文内扉、第1〜7章（1〜252頁）、結び（253〜257頁）、付録扉、付録I〜V（261〜319頁）、原注5件、図版5点。'
res['scope']['known_gaps'][0]['description_ja']='全範囲の対訳初稿あり。原刊と全文の照合、訳文の通読校閲、引用部分の個別の公開条件の確認は未了。5図の実ファイルは作業フォルダで検証済み。'
res['scope']['excluded'][0]['description_ja']='電子版独自の案内・装飾および同版の電子図版バイナリは収録しない。1913年原刊の無署名書簡の図は掲載位置に置くが、新たな翻刻・翻訳は行わない。'
res['scope']['excluded'].append({'source_id':'paper-1913-ia','description_ja':'著者の既刊案内（原刊PDF6）と巻末の版元広告（PDF343〜347）、図書館の蔵書印・管理紙（PDF348〜352）、空白頁・複製撮影は作品本文外のため除く。作品の最終印刷頁は319頁。'})
changed_ja={}
for q in res['segments']:
 if q['id']=='appendix-05-p027':
  a,b=q['source_text'].split('\n\n');trans1='最後の錨地へ向かう日は、遠い先のことであれ、\n樫の竜骨をもつ汝、おお「戦うテメレール号」よ、\nにぎわう港の外へ、いつか船出する日のことは。\n願わくは、今なお雄々しい戦いに身を投じよ。\n一つの民の姿をその民自身に示し、\nそこだけの深さと気質を測り知り、\nその人間味の調べをとらえ、\nその哀しみを舞台でそっと歌うために。'
  trans2='いや、エリンの先見者たちのうちでも偉大で飾らぬ人よ、\n汝が炉辺にとどまろうとはせず、\nむなしい歳月を嘆きもしなかったのを、私たちはどんなに喜んでいることか。\n汝は内なる耳で律動する調べを聴いた、\n重荷を負うアイルランドの神秘な心の調べを、\nそして、気高い役割を演じることをいとうこともなかった！'
  assert len(a.splitlines())==len(trans1.splitlines())==8 and len(b.splitlines())==len(trans2.splitlines())==6
  changed_ja[q['id']]=trans1+'\n\n'+trans2
 if q['source_locations'][0].get('xpath')=='/html/body/section[3]/p[397]':
  assert 'a week and a half ago' in q['source_text'] and '先週の半ばに' in q['translation_ja']
  changed_ja[q['id']]=q['translation_ja'].replace('先週の半ばに','一週間半前に')
 if q['section_id'] in ('appendix-04','appendix-05') and 'アビー' in q['translation_ja']:
  changed_ja[q['id']]=q['translation_ja'].replace('アビー','アベイ')
for r in res['segments']:
 if r['id'] in changed_ja:
  assert not any('translation_span' in a for a in r.get('attributions',[]))
  assert not any(x['from']['segment_id']==r['id'] for x in refs+doc['references'])
  r['translation_ja']=changed_ja[r['id']]
for r in res['assets']:
 path=work/'gregory-1913-plates'/Path(r['path']).name; data=path.read_bytes()
 assert (len(data),sha256(data).hexdigest(),image_dimensions(path,r['media_type']))==(r['bytes'],r['sha256'],(r['width'],r['height']))
for x,y in zip(doc['segments'],res['segments'][len(rows):],strict=True):
 if x['id'] not in changed_ja: assert x==y,x['id']
assert res['workflow']==doc['workflow']
out=yaml.dump(res,Dumper=Dumper,sort_keys=False,allow_unicode=True,width=1000,indent=2).encode('utf-8')
after=yaml.safe_load(out)
assert not (errors:=validate_document(after,repo_root=None)),errors
assert file.read_bytes()==prior
tmp=work/'gregory-draft-check.yaml';assert not tmp.exists()
tmp.write_bytes(out);tmp.replace(file)
print('Valid',len(after['segments']),'segments;',len(rows),'front elements;',len(refs),'front refs; all 5 images verified; chars',sum(len(x['translation_ja']) for x in after['segments']),'asset bytes',sum(x['bytes'] for x in after['assets']), 'sha',sha256(out).hexdigest(),'; amended',list(changed_ja))
