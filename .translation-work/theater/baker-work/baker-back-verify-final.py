from collections import Counter
from pathlib import Path
from hashlib import sha256
import json,re,yaml
R=Path('.')
load=lambda x:json.loads((R/x).read_text(encoding='utf8'))
b=(R/'theater-drama-36580.source').read_bytes(); ls=b.decode('latin1').splitlines()
wp=R/'ch09-10-validated-candidate.yaml'
y=yaml.safe_load(wp.read_bytes())
ids={s['id'] for s in y['segments']}
out={}
allindex=[]
for k,start,end in [('authors',21209,21427),('quotations',21428,21820),('subjects',21821,22147)]:
 fn=f'baker-back-{k}.json'
 d=load(fn); rr=d['rows']; d_ids={r['id'] for r in rr}
 assert len(d_ids)==len(rr)
 covered=set(); first_idx=len(allindex)
 for r in rr:
  lr=range(r['line_start'],r['line_end']+1)
  assert all(i not in covered for i in lr)
  covered.update(lr)
  target=' '.join(ls[i-1].strip() for i in lr)
  if target!=r['source_text']: assert target.replace('- ','-')==r['source_text']
  if r['level']==1: assert r['parent_id'] in d_ids and next(x for x in rr if x['id']==r['parent_id'])['line_start']<r['line_start']
  if r.get('index_crossref_id'): assert r['index_crossref_id'] in d_ids
  assert r['translation_ja'] and r['term_ja'] and r['index_page']!=528
 assert covered=={i for i in range(start+1,end+1) if ls[i-1].strip()}
 refs=[z for r in rr for z in r['page_references']]
 assert all(x['start_target']['target_segment_id'] in ids and x['label_ja']==x['label_original'].replace('-','–')+'頁' for x in refs)
 absent=[(r['id'],z['end_target']['page_label']) for r in rr for z in r['page_references'] if z['end_target'] and z['end_target']['target_segment_id'] not in ids]
 out[fn]={'rows':len(rr),'references':len(refs),'start_ids_verified':len(refs),'unmapped_range_endpoints_with_original_page_links':absent,'sha256':sha256((R/fn).read_bytes()).hexdigest()}
 allindex.extend(rr)
ad=load('baker-back-advertisements.json'); assert len(ad)==43
assert Counter(x['ia_page'] for x in ad)=={'n546':10,'n547':33}
for a in ad: assert a['translation_ja'] and a['source_text'] and a['printed_page_label'] is None
manifest=load('baker-back-bpl-images.json')
for row in manifest:
 fn,url,dims,S,size=row
 assert sha256((R/fn).read_bytes()).hexdigest()==S and (R/fn).stat().st_size==size
assert len(manifest)==17
out['baker-back-advertisements.json']={'sha256':sha256((R/'baker-back-advertisements.json').read_bytes()).hexdigest(),'units':43,'catalog_entries':39}
out['baker-back-scope-and-mapping.json']={'sha256':sha256((R/'baker-back-scope-and-mapping.json').read_bytes()).hexdigest()}
assert len({a['id'] for a in allindex+ad})==546
out['review']={'fixed_candidate_sha':sha256(wp.read_bytes()).hexdigest(),'pg_source_sha256':sha256(b).hexdigest(),'printed_page_audit_ja':'BPL初版523〜531を実影印で見て、2段組のOCRを使って全行の照合を補助。OCRが疑わしい字・頁は画像で再読。528白。広告n546およびn547、次の白・所蔵印・装丁も画像照合。463–464を採用し、句読・綴りだけの初版異同は該当行primary_source_textに保持。','exact_citation_distinction_ja':'内部の着点は原則参照頁の冒頭にあたる本文段落または抜粋の収録位置。語句の完全一致を保証するものではない。武者小路氏関連は明示的な非掲載編注を着点とする。445頁はいずれも依存のない範囲終端、原刊図のみなので外部紙面URLを保持。','ending_url':'https://archive.org/details/dramatictechniqu00bake/page/n547/mode/1up'}
raw=(json.dumps(out,ensure_ascii=False,indent=2)+'\n').encode('utf8')
Path('baker-back-validation.json').write_bytes(raw)
print(raw.decode()); print('VALIDATION SHA256',sha256(raw).hexdigest())
