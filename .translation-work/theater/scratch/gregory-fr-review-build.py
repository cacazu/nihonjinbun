from pathlib import Path
import collections, hashlib, json, sys, yaml
base=Path(sys.argv[1]); path=base/'drafts/gregory/our-irish-theatre-1913-en-ja.yaml'
raw=path.read_bytes(); assert hashlib.sha256(raw).hexdigest()=='d55989a8801bd195c78bf58a83bd66c77848426b151614db8635eb645dd7492d'
d=yaml.safe_load(raw); segments={u['id']:u for u in d['segments']}; records=[]
def row(i,old,new,reason,field='translation_ja',pages=()):
    assert old!=new and segments[i][field].count(old)==1,(i,field,old)
    r={'id':i,'field':field,'old':old,'new':new,'rationale_ja':reason}
    if pages:
        r['paper_pages']=[str(p) for p in pages]
        r['paper_urls']=[f'https://archive.org/download/ouririshtheatrec00greguoft/page/{p}.jpg' for p in pages]
    if field=='source_text':
        r['recommended_action']='source_variants.comparison に紙面読みを追記し、Penn翻刻の source_text と区別する。'
    records.append(r)
row('chapter-03-p011','メアリが幽霊かどうか迷っているところ','メアリが、ラフテリは幽霊なのかと迷うところ','Maire の属性ではなく、彼女がラフテリについて抱く疑い。')
i='chapter-03-p013'; a=segments[i]['translation_ja']; b=a
for old,new in [
 ('俺が学校に通っていたとき、おまえがアヒルを盗んでいたのを覚えている','おまえがまだ学校へ通う少年だった頃に、アヒルを盗んでいたのを覚えている'),
 ('妹なのだ。少し前に夫を亡くし、一人がさびしいし、兄が救貧院にいると思うとやりきれない。','二人はきょうだいだった。女は少し前に夫を亡くし、一人がさびしいし、きょうだいが救貧院にいると思うとやりきれない。'),
 ('と妹は答える','と女は答える'),
 ('と妹に聞く。妹は憤慨し','と女に聞く。女は憤慨し'),
 ('と妹は言う','と女は言う'),
 ('妹はあざけるように','女はあざけるように'),
 ('もう一度だけ兄に機会を与える','もう一度だけきょうだいに機会を与える'),
 ('と言い捨てて妹は出ていく','と言い捨てて女は出ていく'),
]:
    assert b.count(old)==1,old
    b=b.replace(old,new)
row(i,a,b,'he はアヒルを盗んでいた相手を受ける。原文 sister / brother は長幼を指定しないので反復全部を修正。')
row('chapter-03-p025','上演を見て第一幕を取り、','上演を見て第一幕を削り、','took away は削除。現訳「取り」は除いたと読みづらい。')
row('chapter-03-p030','educationaI','educational','Pennは大文字 I に誤読。同年原刊p100は l。','source_text',(100,))
row('chapter-03-p042','装置や衣装の仕事の大半を手がけた','装置や衣装の仕事の多くを手がけた','a great deal は多数・過半と断定しない。')
row('chapter-04-p002','note end a letter','note and a letter','同年原刊p111は and。既訳は意味を正しく回復している。','source_text',(111,))
row('chapter-04-p009','シャノンの西では、今から聖霊降臨祭までに連帯の声を上げない委員会も、委員会の開かれない会議室も、一つだってありませんよ。','シャノン川の西では、今から聖霊降臨祭までに、どの委員会からも、どの会議室からも連帯の声が上がりますよ。','board / board room の双方に「連帯の声を上げる」がかかる。会議を開催するかどうかの話ではない。')
row('chapter-05-p018','"x, I saw','"Dear Lady Gregory, I saw','紙面p127ではシモンズの宛名が Dear Lady Gregory。Pennの x はイニシャル・編集匿名化ではない。','source_text',(127,))
row('chapter-05-p018','「Xさん、昨日N氏に会い、','「グレゴリー夫人、昨日N氏に会い、','原刊127頁でシモンズの明示宛名を確認。',pages=(127,))
row('chapter-05-p022','イェイツがアイルランド人も魂を売るだろうと示唆したのも','イェイツがアイルランド人は魂を売るべきだとほのめかしたのも','ここは事務局員の非難としての suggest … should。単なる未来予測ではない。')
row('chapter-05-p027','今またこの男にかかって','今またこの芝居に取りかかって','him は詩人が擬人化している戯曲 The Playboy。日本語で「この男」だけでは作業対象を誤読しやすい。')
row('chapter-06-p015','inter- fered','interfered','同年原刊146–147頁のページ境界の分綴をつないだもの。','source_text',(146,147))
row('chapter-06-p015','sole Patentee of the: Theatre.','sole Patentee of the Theatre.','同年原刊p147に the 後のコロンなし。','source_text',(147,))
row('chapter-06-p017','彼は会員だけの上演にしてはどうかと提案しました。','彼は非公開上演にしてはどうかと提案しました。','private performance の audience を会員だけに限定するとは本文にない。')
row('chapter-06-p019','アデレード・テラス十番地','アデルフィ・テラス十番地','地点名 Adelphi Terrace。Adelaide ではない。')
row('chapter-06-p021','こっそり上演するぞと脅してはなりません。','許可なしに上演を強行すると言って脅してはなりません。','contraband は当局の許可・差止めに反することを指す。秘密裏かは限定しない。')
row('chapter-06-p025','そこで彼は会員だけの上演を提案し','そこで彼は非公開上演を提案し','p017と同じ private performance。')
row('chapter-06-p057','「不道徳と判断または解釈されるような一切の表現」を禁じた条項','「不道徳と判断または解釈される一切の上演」を禁じた条項','representation は特許が規制する劇場上演。個別表現全体に規制を拡げない。')
row('chapter-06-p057','ギニー金貨を出すと言われた。','数ギニー払うと申し出た人までいた。','金額・単位であり、金貨の現物が提示されたとは断定できない。')
for r in records:
    i=r['id']; field=r['field']; side='source' if field=='source_text' else 'translation'
    seg=segments[i]; origin=seg[field]; hit=origin.index(r['old']); span_key=f'{side}_span'
    impacts=[]
    for ref in d.get('references',[]):
        f=ref.get('from',{})
        if isinstance(f,dict) and f.get('segment_id')==i and span_key in f and f[span_key]['end']>hit:
            impacts.append(f"references:{ref['id']}:{side}:{f[span_key]['start']}-{f[span_key]['end']}")
    for j,ann in enumerate(seg.get('annotations',[])):
        sp=ann.get('span') or {}
        if ann.get('side')==side and sp.get('end',-1)>hit:
            impacts.append(f"annotations:{j}:{side}:{sp['start']}-{sp['end']}")
    if impacts:
        r['span_caution']=impacts
    if field=='source_text':
        r['span_caution_policy']='紙面読みはsource_variantsに追加するだけなら、Penn本文に対する既存spanは変更不要。'
out=base/'clark-gregory/gregory-review-ch3-ch6.json'
with out.open('x',encoding='utf-8',newline='\n') as f:json.dump(records,f,ensure_ascii=False,indent=2);f.write('\n')
assert len(json.loads(out.read_bytes()))==len(records) and path.read_bytes()==raw
print(len(records),'changes',collections.Counter(r['field'] for r in records),len({r['id'] for r in records}),'ids',hashlib.sha256(out.read_bytes()).hexdigest())
for r in records:
 if 'span_caution' in r: print(r['id'],r['field'],r['span_caution'])
