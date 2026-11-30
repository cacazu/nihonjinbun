english=json.loads((D/'fuchs-review-first-three-english.json').read_bytes())
assert english['reviewed_sha256']==BASE and english['reviewed_count']==161
for r in english['edits']:
    assert r['source_phrase'] in (u[r['id']][S] or '')
    replace(r['id'],'ja',r['before'],r['after'],why=r['reason_ja'])
for cs, count in [(4,55),(5,31),(6,19)]:
    review=json.loads((D/f'de-fuchs-fixed-review-ch0{cs}.json').read_bytes())
    assert review['source_sha256']==BASE and review['count']==count
    for r in review['findings']:
        replace(r['id'],'ja',r['old'],r['proposed'],why=r['reason'])
replace('contents-entry-06','ja','第5章　戯曲','第5章　劇',why='章題の改訳に原刊目次の対応項をそろえる。')
replace('contents-entry-09','ja','芸術家劇場ができるまで','芸術家劇場の前史から',why='章題と原刊目次訳をそろえる。')
def set_call(ref_id,unit_id,text,mark):
    ref=next(x for x in b['references'] if x['id']==ref_id)
    x=ref['from']
    assert x['segment_id']==unit_id and x['translation_span']['exact']==text
    replace(unit_id,'ja',text,text+mark,why='本文を朗読から除外せず、訳注記号だけを参照にする。')
    x['translation_span']=h.span(u[unit_id][J],mark)
for id,n in english['reader_note_calls'].items():
    set_call(id,n['segment_id'],n['insert_after'],n['insert'])
set_call('chapter-04-caesar-note-link','chapter-04-p027','霊は控えめに、自分は「天使」だと言う。','［訳注］')
h.addref(b,'plate-206-printed-page-link','cross_reference',u['plate-206-editorial'],None,'原刊171頁','chapter-06-p005','segment','translator')
replace('chapter-02-note-text-01','ja','ドイツの形','ドイツの形式',why='書名 Deutsche Form を第1章原注の表記に合わせる。')
for i in ['chapter-01-p027','chapter-01-p046']:
    v=u[i][J]
    for a in ('デフリエント','デーフリエント'):
        if a in v: replace(i,'ja',a,'デフリーント',v.count(a),why='人名 Eduard Devrient を本書中で統一。')
