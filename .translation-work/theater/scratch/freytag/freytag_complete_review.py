from pathlib import Path
from collections import Counter
import copy, hashlib, json, re, subprocess, sys
import yaml

root=Path.cwd()
scratch=root/'.translation-work/theater/scratch/freytag'
draft=root/'.translation-work/theater/drafts/freytag/freytag-technique-of-drama-de-ja.yaml'
verify=(Path(__file__).resolve().parents[5] / 'book-sources/translated-yaml/scripts/translation_yaml.py')
augment=scratch/'freytag_append.py'
g={'__file__':str(augment)}
exec(compile(augment.read_text(encoding='utf8').split('id=sys.argv[1]',1)[0],str(augment),'exec'),g)
loc, span, part, Literal, section=[g[k] for k in ('get_loc','make_span','part','Literal','section')]

def checked(name, expected):
    b=(scratch/name).read_bytes()
    assert hashlib.sha256(b).hexdigest()==expected, name
    return json.loads(b)
def notes(data, c, target, where, message, source_phrase, japanese_phrase):
    anchor=next(seg for seg in data['segments'] if seg['id']==c)
    sid=target+'-text'
    data['segments'].insert(data['segments'].index(anchor)+1,{'id':sid,'section_id':anchor['section_id'],'kind':'note_body','origin':'translator','source_text':None,'source_languages':[],'source_locations':[loc(where,where)],'translation_ja':Literal(message),'translation_status':'draft'})
    data['notes'].append({'id':target,'origin':'translator','label':'訳注','form':'footnote','source_locations':[loc(where,where)],'body':[{'segment_id':sid}]})
    data['references'].append({'id':target+'-ref','kind':'note','origin':'translator','from':{'segment_id':c,'source_span':span(anchor['source_text'],source_phrase),'translation_span':span(anchor['translation_ja'],japanese_phrase)},'to':{'type':'note','id':target},'status':'verified'})

c6=checked('freytag-batch-section-6-01-01.json','5b3827f326ac10eb0fccba7b12aa300d85dcbe4d2144c5cdc5041e2a38b74833')
n6=checked('freytag-chapter-06-notes.json','ccd67bb262baf26b801637a877fc0dc4116c12c87d0a069121cfa71d640fbdb6')
toc=checked('freytag-original-toc-and-colophon.json','73f8540249b74cfdcc83f12b1d227fea1cd582952142502de6580350347e7a67')
old=draft.read_bytes()
assert hashlib.sha256(old).hexdigest()=='28b78a55bff027cba8d245ead1a07afe07d4a996bf4cee56b6d14d41f09ca306'
data=yaml.safe_load(old)
assert data['segments'][-1]['id']=='chapter-05-separator-01'
assert len(c6)==49 and len(toc['units'])==29 and len(toc['original_page_links'])==20
oldseg={p['id']:p for p in data['segments']}
for s in data['segments']:
    for side in ('source_text','translation_ja'):
        if isinstance(s[side],str): s[side]=Literal(s[side])
for r in c6:
    if r[0]==n6['anchor_id']:
        assert r[-1].count('（原注）')==1
        r[-1]=r[-1].replace('（原注）','［*］')
note_segment='chapter-06-note-text-01'
ix=next(i for i,r in enumerate(c6) if r[0]==n6['anchor_id'])
marker='*) '
assert n6['source_text'].startswith(marker) and len(n6['table_rows'])==20
c6.insert(ix+1,[note_segment,'chapter-06','note_body',302,302,n6['source_text'][len(marker):],n6['translation_ja']])
data['sections'].extend([section('chapter-06',None,'chapter','chapter-06-heading',286,306),section('back-matter',None,'section','toc-heading',307,310),{
 'id':'colophon','parent_id':None,'kind':'editorial_group','origin':'editorial','label_ja':'印刷奥付','heading_segment_ids':[],'source_locations':[loc(310,310)]
}])
newrow={r[0]:r for r in c6+toc['units']}
headings={s['id']:s['translation_ja'] for s in data['segments'] if s['kind']=='heading'}
headings['chapter-06-heading']=newrow['chapter-06-heading'][-1]
for n in range(1,7):
    c=f'chapter-{n:02d}-heading'
    newrow['toc-'+c][-1]=headings[c]
for i in toc['original_page_links']:
    if (not i['segment_id'].endswith(('05','06')) or '-section-' in i['segment_id']) and i['segment_id']!='toc-intro':
        row=newrow[i['segment_id']]
        label=headings[i['target_heading_id']].rstrip('。')
        row[-1]=label+'。'+row[-1].partition('。')[2]
for row in toc['units']:
    row[-1]=row[-1].replace('ギリシア','ギリシャ').replace('ソフォクレス','ソポクレス').replace('『アンティゴネ』','『アンティゴネー』').replace('『ピッコローミニ父子』','『ピッコローミニ』')
newrow['toc-chapter-05'][-1]='散文と韻文。弱強五歩格。テトラメトロス、トリメトロス、アレクサンドラン、ニーベルンゲンの韻文。韻文における劇的なもの。色合いとは何か、それをどう見つけるか。\u3000271–285頁'
newrow['colophon-printer'][1]='colophon'
for id,s,typ,p,e,original,ja in c6+toc['units']:
    assert id not in oldseg
    data['segments'].append({'id':id,'section_id':s,'kind':typ,'origin':'source','source_text':Literal(original),'source_languages':['de'],'source_locations':[loc(p,e)],'translation_ja':Literal(ja),'translation_status':'draft'})
newseg={s['id']:s for s in data['segments']}
data['notes'].append({'id':n6['id'],'origin':'author','contributor_id':'gustav-freytag','label':'*)','form':'footnote','source_locations':[loc(302,302)],'body':[{'segment_id':note_segment}],'description_ja':'原刊は縦に十項ずつ並ぶ二列。左列、右列の順に収録し、繰り返し記号は単位「Verse」（行）として補った。'})
data['references'].append({'id':'chapter-06-note-ref-01','kind':'note','origin':'source','from':{'segment_id':n6['anchor_id'],'source_span':span(newseg[n6['anchor_id']]['source_text'],'*)'),'translation_span':span(newseg[n6['anchor_id']]['translation_ja'],'［*］')},'to':{'type':'note','id':n6['id']},'status':'verified'})
for i in toc['original_page_links']:
    f=i['segment_id']; t=i['target_heading_id']; s=i['page_printed']; e=i['page_printed_end']; tok=f'{s}–{e}'
    where=newseg[t]['source_locations'][0]
    mismatch=where['printed_page']!=str(s)
    assert not mismatch or (f,s,where['printed_page'])==('toc-chapter-01-section-04',45,'44')
    data['references'].append({'id':f+'-page-ref','kind':'cross_reference','origin':'source','from':{'segment_id':f,'source_span':span(newseg[f]['source_text'],tok),'translation_span':span(newseg[f]['translation_ja'],tok+'頁')},'to':{'type':'segment','id':t},'status':'verified','evidence':[loc(s,e)]})
    if mismatch:
        data['references'][-1]['description_ja']='原刊の巻末目次は45–53頁と記すが、原刊の見出しは44頁（ノンブル省略）にある。リンクは見出しを指す。'
        data['references'][-1]['evidence'].append(loc(44,44))
note_info=[
('chapter-05-p002','chapter-05-variant-01',272,'初版の「dem poetischen Darstellung」は文法上「der poetischen Darstellung」に当たり、1876年の第3版ではこのように改められている。原文欄は初版のまま。','dem poetischen Darstellung','文学の表現'),
('chapter-05-p028','chapter-05-variant-02',284,'初版の「in die er seiner Seele gegeben hat」は in の余分な箇所と解し、意味を取った。1876年の第3版では in がない。','in die er seiner Seele gegeben hat','自分の心に宿した'),
('chapter-05-p030','chapter-05-variant-03',285,'初版では「die Personen seines Helden」と複数の Personen に単数の Helden が続く。文脈上、劇作家の描く主人公たちの人物像として訳し、原文欄は初版のまま。','die Personen seines Helden','主人公たちの人物像'),
]
assert len(n6['readings'])==3
note_info += [
('chapter-06-p026','chapter-06-variant-01',297,'初版は「auf den Bühne」と印刷する。舞台上の意味で訳し、原文欄では格語尾を直さない。','auf den Bühne','舞台で'),
('chapter-06-p028','chapter-06-variant-02',298,'初版の改行箇所に「Wirkun-kungen」と重複があり、ほかに「den Bühnen」「Regisseus」という綴りも見える。原文欄は初版のまま（改行ハイフンを除く）とし、訳は意味を取った。','Wirkunkungen','効果がどれほど変わるか'),
('chapter-06-p029','chapter-06-variant-03',298,'初版は「vieles Vieles」と重ねている。原文欄は初版どおりとし、訳は意味を取った。','vieles Vieles','じつに多くのこと'),
]
data['scope']['known_gaps']=[]
data['scope']['included'][0].update({'description_ja':'1863年初版。標題紙・標題紙裏、バウディッシン伯爵への献辞、序論、第1～6章、原注（構成図4点と戯曲20作の詩行数一覧を含む）、巻末目次、印刷奥付。','section_ids':[s['id'] for s in data['sections']]})
for item in note_info:
    notes(data,*item)
data['workflow']={'stage':'reviewing','full_review':{'status':'not_started'}}
base=old.decode('utf8').split('\nscope:',1)[0]
s=base+'\n'+''.join(key+':\n'+part(key,data[key]) for key in data if key not in ('schema_version','work_id','metadata','sources'))
candidate=scratch/'freytag-complete-review-candidate.yaml'
candidate.write_text(s,encoding='utf8',newline='\n')
subprocess.run([sys.executable,str(verify),'--root',str(draft.parent),str(candidate)],check=True)
assert old==draft.read_bytes()
parsed=yaml.safe_load(candidate.read_text(encoding='utf8'))
pages=set()
for sg in parsed['segments']:
    li=sg['source_locations'][0]
    if li.get('printed_page'):
        lo=int(li['printed_page']); hi=int(li.get('printed_page_end',lo)); pages.update(range(lo,hi+1))
assert pages==set(range(1,311)), sorted(set(range(1,311))-pages)
assert [(x['id'],x['source_text']) for x in parsed['segments'] if x['id'] in oldseg]==[(x['id'], x['source_text']) for x in yaml.safe_load(old)['segments']]
if '--save' in sys.argv:
    draft.write_bytes(candidate.read_bytes())
print(json.dumps({'sha256':hashlib.sha256(candidate.read_bytes()).hexdigest(),'totals':{k:len(parsed[k]) for k in ['sections','segments','notes','figures','assets','references']},'notes_by_kind':Counter(x['origin'] for x in parsed['notes']),'pages':len(pages),'saved':'--save' in sys.argv},ensure_ascii=False))
