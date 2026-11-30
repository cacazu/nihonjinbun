from pathlib import Path
from collections import Counter,defaultdict
from datetime import datetime,timezone
import hashlib,json,re,subprocess,sys,yaml
r=Path.cwd()
d=r/'.translation-work/theater/scratch/freytag'
f=r/'.translation-work/theater/drafts/freytag/freytag-technique-of-drama-de-ja.yaml'
validator=(Path(__file__).resolve().parents[5] / 'book-sources/translated-yaml/scripts/translation_yaml.py')
sys.path.insert(0,str(validator.parent))
from translation_yaml import content_hash
local=d/'freytag_append.py'
g={'__file__':str(local)}
exec(compile(local.read_text(encoding='utf8').split('id=sys.argv[1]',1)[0],str(local),'exec'),g)
loc,span,part,Literal=[g[k] for k in ('get_loc','make_span','part','Literal')]
base='aad01b1b4e00dd16265cd10a1c6f39eec6a7f01d43fc1b4e450881f6ce8d8210'
old=f.read_bytes()
assert hashlib.sha256(old).hexdigest()==base
data=yaml.safe_load(old)
seg={x['id']:x for x in data['segments']}
refs=defaultdict(list)
for x in data['references']:
    refs[x['from']['segment_id']].append(x)
def spans(s):
    for a in s.get('annotations',[]): 
        if a['side']=='translation': yield a['span']
    for v in s.get('attributions',[])+s.get('issues',[])+s.get('source_alignment',[]):
        if 'translation_span' in v:yield v['translation_span']
    for rr in refs[s['id']]:
        a=rr['from']
        if 'translation_span' in a:yield a['translation_span']
    for k,m in [('groups','members'),('notes','body')]:
        for x in data.get(k,[]):
            for z in x[m]:
                if z['segment_id']==s['id'] and 'translation_span' in z:yield z['translation_span']
changes=[]
def edit(sid,old,new,why=None):
    s=seg[sid]; t=s['translation_ja']
    assert t.count(old)==1, (sid,old,t)
    a=t.index(old);b=a+len(old);shift=len(new)-len(old)
    target=t[:a]+new+t[b:]
    for e in spans(s):
        if e['end']<=a:continue
        if e['start']>=b:e['start']+=shift;e['end']+=shift
        elif e['start']<=a and e['end']>=b:
            e['end']+=shift;e['exact']=target[e['start']:e['end']]
        else:
            candidates=[m.start() for m in re.finditer(re.escape(e['exact']),target)]
            assert len(candidates)==1,(sid,e,candidates)
            e['start']=candidates[0];e['end']=e['start']+len(e['exact'])
        assert target[e['start']:e['end']]==e['exact']
    s['translation_ja']=target
    changes.append(dict(id=sid,before=old,after=new,reason=why))
def append_note(sid,stem,de,j_prefix,jp,page):
    a=seg[sid]; assert a['source_locations'][0]['printed_page']==str(page)
    tag='［訳注］'
    # existing patch placed this marker; no second marker in this unit
    assert a['translation_ja'].count(tag)==1 and j_prefix+tag in a['translation_ja']
    note_body={'id':stem+'-text','section_id':a['section_id'],'kind':'note_body','origin':'translator','source_text':None,'source_languages':[],'source_locations':[loc(page,page)],'translation_ja':jp,'translation_status':'draft'}
    data['segments'].insert(data['segments'].index(a)+1,note_body)
    seg[note_body['id']]=note_body
    data['notes'].append({'id':stem,'origin':'translator','label':'訳注','form':'footnote','source_locations':[loc(page,page)],'body':[{'segment_id':note_body['id']}]})
    data['references'].append({'id':stem+'-ref','kind':'note','origin':'translator','from':{'segment_id':sid,'source_span':span(a['source_text'],de),'translation_span':span(a['translation_ja'],tag)},'to':{'type':'note','id':stem},'status':'verified'})
    refs[sid].append(data['references'][-1])

c01=json.loads((d/'li-independent-freytag-ch01-review.json').read_bytes())
c02=json.loads((d/'freytag-review-ch02-english.json').read_bytes())
c45=json.loads((d/'freytag-review-ch04-05.json').read_bytes())
assert c01['base_sha256']==c02['source_sha256']==c45['source_sha']==base
assert c01['reviewed_units']==152 and len(c02['reviewed_segments'])==197 and c45['reviewed_units']==138
assert len(data['segments'])==c01['reviewed_units']+len(c02['reviewed_segments'])+c45['reviewed_units']+178
for x in c01['corrections']:edit(x['id'],x['old_ja'],x['new_ja'],x['reason_ja'])
for x in c02['updates']:
    assert x['source_exact'] in seg[x['segment_id']]['source_text']
    edit(x['segment_id'],x['existing_ja'],x['replace_with_ja'],x['reason_ja'])
for x in c45['reviewed_changes']:edit(x['id'],x['old'],x['replacement'],x['why'])
for a,b,c in [
('dedication-p002','それはしばしば、苦労し、遠回りをして、ようやく喜ばしい成果にたどり着く中で身につくものです。','それも、しばしば苦労と遠回りを重ね、喜ばしい成果に生かすには遅くなってから得た経験です。'),
('chapter-03-section-02-p002','Aの言い分をただ受け流す','Aの言い分をただ受け身に聞き入れる'),
('chapter-03-section-02-p019','感情をそっけないほど短く表す','感情を簡潔な言葉で表す'),
('chapter-03-section-02-p041','そこで、観客を引きつける契機を挟み、群衆をいくつかの組に分けて、出入りそのものを引き立たせなければならない。','そこで、観客を引きつける場面を挟み、群衆をいくつかに分けて、この難点を和らげなければならない。'),
('chapter-06-p003','舞台の綱元の下を歩く','舞台の綱すのこの下を歩く'),
('chapter-06-p019','それほど重んじるほどのことではない','たいして重んじることではない'),
('chapter-06-p041','芝居がまずまずの出来で迎えられれば','作品がまずまず成功を収めれば'),
('toc-chapter-02-section-01','戯曲と悲劇。','正劇と悲劇。'),
('chapter-06-note-text-01','『メアリ・ステュアート』','『メアリー・スチュアート』'),
]:
    edit(a,b,c,'完稿後の前付・第3章・第6章と巻末の原文対照。')
append_note('chapter-01-section-03-p029','chapter-01-section-03-antigone-apparent-misprint','der Iphigeneia und des Kreon','イフィゲネイアとクレオンの強情な性格','原刊38頁は「イフィゲネイア」とするが、クレオン、イスメネ、ハイモンと対になる人物はソポクレス『アンティゴネー』のアンティゴネーと考えられる。原刊の名をそのまま訳した。',38)
append_note('chapter-01-section-04-p007','chapter-01-section-04-historical-perspective','solche fremde Nationalitäten aufzuführen','異国の民族を舞台に載せることは、なおさら避けるだろう。','ここに見られる民族や肌の色による判断は、19世紀の著者の欧州中心的な演劇観を示す。日本などの演劇の歴史や、人々の表現力についての事実として読むことはできない。',47)
for rr in data['references']:
    if rr['origin']!='translator' or rr['kind']!='note' or not rr['from'].get('translation_span'):continue
    v=rr['from']; s=seg[v['segment_id']]; e=v['translation_span']; t=s['translation_ja']; mark='［訳注］'
    if e['exact']==mark:continue
    i=e['end']; assert t[e['start']:i]==e['exact']
    s['translation_ja']=t[:i]+mark+t[i:]
    for other in spans(s):
        if other is e:continue
        if other['start']>=i:other['start']+=len(mark);other['end']+=len(mark)
        elif other['end']>i:other['end']+=len(mark);other['exact']=s['translation_ja'][other['start']:other['end']]
        assert s['translation_ja'][other['start']:other['end']]==other['exact']
    v['translation_span']={'start':i,'end':i+len(mark),'exact':mark}
for ff in data['figures']:
    if ff['id']=='freytag-pyramid':
        ff['caption_ja']='戯曲の五部構成図（原刊100頁）'
for se in data['segments']:
    assert se['translation_status']=='draft'
    se['translation_status']='reviewed'
    for k in ('source_text','translation_ja'):
        if isinstance(se[k],str):se[k]=Literal(se[k])
assert len(data['segments'])==667 and len(data['notes'])==37
ts=datetime.now(timezone.utc).isoformat(timespec='seconds').replace('+00:00','Z')
data['workflow']={'stage':'ready','full_review':{'status':'complete','completed_at':ts,'reviewed_by':'ChatGPT（全巻対訳照合と分担レビュー）','content_sha256':content_hash(data)}}
candidate=d/'freytag-ready.yaml'
s=''.join(key+':\n'+part(key,val) if isinstance(val,(list,dict)) else yaml.dump({key:val},allow_unicode=True,sort_keys=False) for key,val in data.items())
candidate.write_text(s,encoding='utf8',newline='\n')
subprocess.run([sys.executable,str(validator),'--root',str(f.parent),str(candidate)],check=True)
rp=yaml.safe_load(candidate.read_bytes())
assert rp==data
assert hashlib.sha256(f.read_bytes()).hexdigest()==base
print(json.dumps({'candidate_sha256':hashlib.sha256(candidate.read_bytes()).hexdigest(),'review_hash':content_hash(rp),'changes':len(changes),'segments':len(rp['segments']),'notes':Counter(v['origin'] for v in rp['notes']),'refs':len(rp['references']),'work_id':rp['work_id']},ensure_ascii=False))
(d/'freytag-reviewed-changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
