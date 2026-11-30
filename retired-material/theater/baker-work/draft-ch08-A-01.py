import json,re,hashlib
from pathlib import Path
from lxml import html,etree
from html import unescape
base=Path('theater/baker-work')
data=json.loads(open(base/'ch08-A-01-authoring.json',encoding='utf8').read())
src=(base/'theater-drama-36580.source').read_bytes()
assert hashlib.sha256(src).hexdigest()=='c58bf6253b0f390ecf15208ceaf2cb518f0bd04102a8ba7b66db727b5c0907cb'
h=(base/'theater-drama-36580.htm').read_bytes()
assert hashlib.sha256(h).hexdigest()=='a9f11f2017a23c2f5b267f3743f549f8aee224383c473642e337f880fbbe4625'
t=html.parse(str(base/'theater-drama-36580.htm'))
result=[]
for n,(lo,hi,xpath,kind,ja,pg) in enumerate(data,1):
 e=t.xpath(xpath); assert len(e)==1; e=e[0]
 pages=[int(''.join(q.itertext())) for q in e.xpath('.//span[@class="pagenum"]')]
 s=etree.tostring(e,encoding='unicode',method='html',with_tail=False)
 s=re.sub(r'<span class="pagenum">.*?</span>','',s,flags=re.S)
 s=re.sub(r'<br[^>]*>\r?\n?','\n',s)
 s=unescape(re.sub(r'<[^>]+>','',s))
 parts=[' '.join(r.split()) for r in re.split(r'\n\s*\n',s.strip())]
 if xpath=='/html/body/table[19]/tr/td[2]':
  for prefix in ['Brown. (Strong in his compposture.)','Brown. The delay was my']:
   j=parts.index(prefix); parts[j:j+2]=[' '.join(parts[j:j+2])]
 x=dict(id=f'dt-c08a-01-{n:03}',section_id='dt-c08',line_start=lo,line_end=hi,ja=ja,kind=kind,xpath=xpath,source_text='\n'.join(parts),printed_page=str(pg),printed_page_end=str(313 if 12577==lo else max([pg]+pages)),primary_authority='https://archive.org/details/dramatictechniqu00bake/page/'+str(pg)+'/mode/1up')
 if kind=='table_cell':
  table=int(re.search(r'table\[(\d+)\]',xpath)[1]); row=re.search(r'/tr\[(\d+)\]',xpath); col=int(re.search(r'/td\[(\d+)\]',xpath)[1]);
  x.update(table_id={19:'dt-c08-john-brown-comparison',20:'dt-c08-elise-serena-comparison'}[table],row=int(row[1]) if row else 1,column=col)
  if lo in [12577,12807]:
   aa=ja.splitlines(); assert len(aa)==len(parts),(n,len(aa),len(parts),parts); x['cell_blocks']=[dict(order=i+1,kind='stage_direction' if j.startswith('（') else 'dialogue',source_text=en,ja=j) for i,(en,j) in enumerate(zip(parts,aa))]
  if lo==12577: x.update(quote_id='john-brown-unidentified',source_author=None,source_title=None,publication_status='hold_author_identity',source_identity_note_ja='ベイカー自身が「ジョン・ブラウンとその運命を扱う戯曲の初期稿」とする。仕事名・作者を示していない。左は初稿、右は台詞の並べ替え。PG右欄 compposture は写像照合を別記。')
  elif lo==12807: x.update(quote_id='elise-serena-unidentified',source_author=None,source_title=None,publication_status='hold_author_identity',source_identity_note_ja='無記名の実例。原稿・改稿の見出しは別行。')
 result.append(x)
out=base/'ch08-A-01.json'; out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf8'); print(len(result),sum(len(d.get('cell_blocks',[])) for d in result),sum(len(x['ja']) for x in result),hashlib.sha256(out.read_bytes()).hexdigest())

