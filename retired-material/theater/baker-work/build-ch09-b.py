import pathlib,hashlib,json,sys,re
from lxml import html,etree
from html import unescape
b=pathlib.Path('theater/baker-work')
tag=sys.argv[1]
raw=(b/'theater-drama-36580.source').read_bytes(); h=(b/'theater-drama-36580.htm').read_bytes()
assert hashlib.sha256(raw).hexdigest()=='c58bf6253b0f390ecf15208ceaf2cb518f0bd04102a8ba7b66db727b5c0907cb'
assert hashlib.sha256(h).hexdigest()=='a9f11f2017a23c2f5b267f3743f549f8aee224383c473642e337f880fbbe4625'
lines=raw.decode('latin1').splitlines()
d=json.loads((b/f'ch09-B-{tag}-authoring.json').read_bytes())
t=html.parse(str(b/'theater-drama-36580.htm'))
out=[]
for k,(lo,hi,xp,kind,ja,p,other) in enumerate(d['fixed'],1):
 ns=t.xpath(xp);assert len(ns)==1,xp
 u=ns[0];s=etree.tostring(u,encoding='unicode',method='html',with_tail=False)
 s=re.sub(r'<span class="pagenum">.*?</span>','',s,flags=re.S)
 s=re.sub(r'<a\b[^>]*href="#ft[^"]+"[^>]*>\s*<span class="sp">\s*(\d+)\s*</span>\s*</a>',r'[\1]',s,flags=re.S)
 s=re.sub(r'<br[^>]*>','\f',s); s=unescape(re.sub(r'<[^>]+>','',s))
 s='\n'.join(' '.join(r.split()) for r in re.split(r'\f\s*|\n\s*\n',s.strip()) if r.strip())
 pg=p or int(u.xpath('preceding::span[@class="pagenum"][1]')[0].text_content().strip())
 ep=max([pg]+[int(z.text_content().strip()) for z in u.xpath('.//span[@class="pagenum"]')])
 q=dict(id=f'dt-c09b-{tag}-{k:03}',section_id='dt-c09',line_start=lo,line_end=hi,ja=ja,kind=kind,xpath=xp,source_text=s,printed_page=str(pg),printed_page_end=str(ep),primary_authority='https://archive.org/details/dramatictechniqu00bake/page/'+str(pg)+'/mode/1up')
 q.update(other)
 if q.get('source_redact_regex'):
  x,n=re.subn(q.pop('source_redact_regex'),q.pop('source_redact_replacement'),q['source_text'],flags=re.S);assert n==1,(q['id'],s)
  q['source_text']=x;q['source_transcription_status']='editorial_redaction'
 nc=re.findall(r'\[(\d+)\]',q['source_text'])
 if nc: q['note_numbers']=list(map(int,nc))
 assert nc==re.findall(r'［(\d+)］',ja),(q['id'],nc,ja)
 assert q['source_text'] and q['ja']
 out.append(q)
assert len({x['xpath'] for x in out})==len(out)
l,h=out[0]['line_start'],max(x['line_end'] for x in out)
assert not [n for n in range(l,h+1) if lines[n-1].strip() and not any(x['line_start']<=n<=x['line_end'] for x in out)]
p=b/f'ch09-B-{tag}.json';p.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(p.name,len(out),sum(len(x['ja']) for x in out),l,h,hashlib.sha256(p.read_bytes()).hexdigest())
