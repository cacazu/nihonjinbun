
from pathlib import Path
import sys,yaml,hashlib,copy,re
from yaml import SafeDumper
f=Path(sys.argv[1]); raw=f.read_bytes(); doc=yaml.safe_load(raw)
write='--write' in sys.argv[2:]
orig=copy.deepcopy(doc)
scope=doc['scope']; all_segments=doc['segments']; lookup={x['id']:x for x in all_segments}
def note_text(msg):
 for a,b in (
 ('確定時に古版と照合する。','刊本での精査に留保がある。'),('原文表記は保持して古版と照合する。','原文欄は電子底本の表記を保つ。'),('古版と照合する。','刊本との字形比較には留保がある。'),('影印対照待ち。','影印の確読に留保がある。'),('古版対照待ち。','刊本の字形には留保がある。'),('古版・『西廂記』で再確認する。','古版・『西廂記』との比較でなお異読が残る。'),('刊本で確認する。','刊本での読みは確定しない。'),('を要する。','には留保がある。'),('未了。','（未確認）。')):
  msg=msg.replace(a,b)
 return msg
assert 'editorial-variants' not in {s['id'] for s in doc['sections']}
doc['sections'].append({'id':'editorial-variants','parent_id':None,'kind':'chapter','heading_segment_ids':['editorial-variants-head'],'origin':'editorial','label_ja':'底本の異同・収録上の留保'})
def editorial(i,kind,t): 
 return {'id':'editorial-'+i,'section_id':'editorial-variants','kind':kind,'origin':'translator','source_text':None,'source_languages':[],'source_locations':[],'translation_ja':t,'translation_status':'reviewed'}
append=[editorial('variants-head','heading','底本の異同・収録上の留保')]
add=append.append
add(editorial('variants-intro','paragraph','本文はProject Gutenbergの電子底本を基準とし、清刊本の影印から前付・巻頭目次・図版・図中文字などを補った。電子底本の文字と異本の字が異なるときは、原則として原文欄に電子底本の字を残し、和訳で採った読みを記した。判読できない字を作ってはならないので、一部の図中小字・印文と疑わしい電子底本の字は、そのままか留保表示とした。'))
add(editorial('coverage-intro','paragraph','電子底本の全八部と改作台本二本、清刊本の巻頭目次全十六巻を収める。目次にない本文、目次にのみ出る名称、版によって異なる図は別々に記録した。CADAL本に見えない別版の序文・開巻記と、刊本の版心・枠線・綴じの記号は本版の翻訳範囲としない。下の注は各項からも参照できる。'))
add(editorial('flower-gap','paragraph','「藤本第二」が予告し、「月月紅」が第三幅を指す花屏三式は、採用電子底本および比較した清刊の各現物で確認できなかった。図を推定して補うことはせず、本文の参照と巻十三目次の「屏式」は残した。'))
add(editorial('two-omissions','paragraph','「戒荒唐」と「鵝」では、具体的な危害の描写だけを二箇所省略した。省略を原文欄・訳文に示し、引例の意味と著者の批判は可能なかぎり残した。原典の脱落ではない。'))
add(editorial('old-medical-warning','paragraph','養生や病気、身体についての記述は、李漁と当時の人々の考えを伝える。現代の医療・安全についての助言ではない。'))
# Associates genuine editorial comparison notes with canonical passages; untranslated source text is not added.
notes=doc.setdefault('notes',[]); refs=doc.setdefault('references',[]); per=0; unc=[]; selected=[]
for sid in ('s0568','s0576'):
 for ii in lookup[sid].get('issues',[]):
  if ii['kind']=='missing_source':
   ii['message_ja']='本文が参照する花屏三式は、電子底本および比較したCADAL・Harvard・国家図書館の清刊現物で所在を確認できない。明記して図を補わない。'
# This is a difference in table of contents, not uncertain translated meaning.
for i in lookup['fm-toc-4'].get('issues',[]):
 i['status']='resolved'
# The PG omission is openly reported and therefore uses partial status, not silently covered.
for sid in ('s0017a','s0490'):
 lookup[sid]['translation_status']='partial'
for sg in list(all_segments):
 sid=sg['id']; existing=sg.get('issues',[]); variants=sg.get('source_variants',[])
 active=[x for x in existing if x['status']=='open']
 if not active and not variants and sid!='fm-toc-4':continue
 if sid in ('s0017a','s0490'):
  parts=[a['message_ja'] for a in active]
 else:
  parts=[note_text(a['message_ja']) for a in active]
 for a in variants:
  t='異本の読み：'+a['text']+'。 '+a.get('description_ja','')
  links=[l['url'] for l in a.get('source_locations',[]) if l.get('url')]
  if links:t+=' 照合：'+'、'.join(links)
  parts.append(t.strip())
 if sid=='fm-toc-4':parts.append('この総目に「山石第五」はない。本文の見出し「山石第五」は別に収録した。')
 if not parts:continue
 numbers=[l for l in sg['source_locations'] if l['source_id']=='pg-25471' and 'line_start' in l]
 head=('電子底本'+str(numbers[0]['line_start'])+'行' if numbers else '影印のこの箇所')
 if sid.startswith('li-fig-'):
  pages=[l for l in sg['source_locations'] if 'pdf_page' in l]
  if pages: head=f'影印PDF{pages[0]["pdf_page"]}頁'
 body=editorial('note-'+sid,'note_body',head+'：'+' '.join(dict.fromkeys(parts)))
 add(body); nid='note-variant-'+sid
 notes.append({'id':nid,'origin':'translator','form':'endnote','label':'校異・留保','body':[{'segment_id':body['id']}]})
 refs.append({'id':'ref-'+nid,'kind':'note','origin':'translator','from':{'segment_id':sid},'to':{'type':'note','id':nid},'status':'verified'})
 per+=1
 if any(a['kind'] in ('uncertain_translation','unreadable') for a in active):unc.append(sid)
 if sg['translation_status']=='partial': selected.append(sid)
scope['known_gaps']=[
 {'source_id':'pg-25471','description_ja':'電子底本の異字・未確定の釈読は、比較注と巻末の「底本の異同・収録上の留保」に明示。古刊の余懐序・総目・凡例および原巻目次は別の底本から補った。','segment_ids':unc},
 {'source_id':'pg-25471','description_ja':'「戒荒唐」と「鵝」の各一箇所のみ、実害に関わる具体描写を原文・和訳から省いた。見解と歴史的叙述は収録。','segment_ids':['s0017a','s0490']},
 {'source_id':'pg-25471','description_ja':'本文の「藤本第二」が示す花屏三式と第三幅は、採用底本と比較した清刊現物から確認できないため、本文と巻目の参照だけを残した。','segment_ids':['s0568','s0576']},
 {'source_id':'cadal-02097229','description_ja':'聯匾の図中の一部の小字・印文は判読不可のため同定していない。採録した影印には元のまま見える。','segment_ids':[x for x in selected if x.startswith('li-fig-')]}
]
assert all_segments==orig['segments'] or all(x['id']==y['id'] for x,y in zip(all_segments,orig['segments'],strict=True))
all_segments.extend(append)
doc['workflow']={'stage':'reviewing','full_review':{'status':'in_progress'}}
class D(SafeDumper):
 def ignore_aliases(self,data):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
D.add_representer(str,lambda d,s:d.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s else '"'))
text=yaml.dump(doc,Dumper=D,allow_unicode=True,sort_keys=False,width=100000);assert yaml.safe_load(text)==doc
if write:f.write_text(text,encoding='utf8',newline='\n')
print('apparatus',per,'notes',len(unc),'uncertain historical/editorial units',len(selected),'partial',len(all_segments),hashlib.sha256(text.encode()).hexdigest(),write)
