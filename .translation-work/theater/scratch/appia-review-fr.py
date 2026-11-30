from pathlib import Path
import hashlib,yaml
from collections import Counter
e=Path.cwd().parent
p=e/'drafts'/'theatre'/'appia-oeuvre-art-vivant-1921-fr-ja.yaml'
before=p.read_bytes()
assert hashlib.sha256(before).hexdigest()=='8f0b09ada6bce35ddc91ac4f03fdb6e5a0eed3ef5533fb7870827cb5c016ee5b'
d=yaml.safe_load(before)
edits=[
 (39,'translation_ja','そう感じているし、もうわかってさえいるのに','そう感じているし、もう少しでそれをはっきり認めるところまで来ているのに'),
 (55,'translation_ja','描かれた投影','絵に描いた落ち影'),
 (166,'translation_ja','果てしない空間の中にすっかり取り残す','果てしない空間の中に切り離して置く'),
 (167,'translation_ja','言葉だけでも十分以上に表せる','言葉だけがとりわけよく表せる'),
 (171,'translation_ja','芸術家が大切にし、どんな芸術作品を前にしても、自ら進んで関わることを求めるような、鑑賞者一人ひとりの固有の働きは、ここではもう求められない。','芸術家にとっては大切で、どんな芸術作品を前にしても自分自身の分として求める、一人ひとりがその人なりに関わるという働きは、ここではもう私たちには求められない。'),
 (174,'translation_ja','この確信に、ほとんど支配されるようにして、本を書き、その形を与えた。','この確信にほとんど支配されるようにして本を書き、いまの形を与えた。'),
 (186,'translation_ja','私たちを結び、自由にするために引き受けることを求める、その深い感動を、みんなで支えることを学ぼう。','深い感動をともに受けとめることを学ぼう。その感動は、私たちを結び、私たちを自由にするために私たちに関わることを求める。'),
 (198,'translation_ja','身体という言葉を、精神の存在を危うくするほどの性向に動かされる有機体としか考えず、そのため身体と精神は厳しく線を引いて隔てるべきだ、と私たちを慣らしてきた。','私たちに、身体という言葉で、精神の存在を危うくするほどの性向に動かされる有機体しか思い浮かべないようにさせてきた。そういう身体と精神とを厳しく線引きして隔てねばならなかったのである。'),
 (212,'translation_ja','対立や反発にのみ込まれず、それらを扱わなければならない。','対立や反発を制さなければならない。'),
 (219,'source_text','la technique même est dépendante','la technique même, est dépendante'),
 (230,'translation_ja','その何にも従わない俳優の存在のために','そうした、何にもまして重要な俳優の存在のために'),
 (238,'translation_ja','夢のなかを行くように神の神殿へ','夢のなかを行くように聖なる神殿へ'),
 (255,'translation_ja','出来事の場所を示すのに','舞台上の出来事の状況を伝えるのに'),
 (257,'translation_ja','暗い中間色をした','暗く彩度を抑えた色の'),
 (259,'translation_ja','細工を凝らし、粗野な作業人夫が','まやかしでできた、粗野な作業人夫が'),
 (263,'source_text',r'\Waltraute','Waltraute'),
 (263,'translation_ja','装置から離れて見えなくてはならない','装置から浮き立って見えなければならない'),
 (271,'translation_ja','ナルキッソスが姿を映す泉には、その低いところに五人の水の精が一列につながるように横たわり、まっすぐ立つ岩に頭を向けて、生命を与えていた。','舞台の低いところでは、五人の水の精が一列につながるように横たわり、まっすぐ立つ岩へ頭を向けて、ナルキッソスが姿を映す泉に生命を与えていた。'),
]
# Validate proposed replacements and protect the exact frozen earlier ranges.
for n,field,old,new in edits:
 seg=d['segments'][n-1]
 assert seg['id']==f'appia-{n:04d}'
 assert seg[field].count(old)==1,(n,field,old)
 seg[field]=seg[field].replace(old,new)
old=yaml.safe_load(before)
changed=[n for n,(a,b) in enumerate(zip(old['segments'],d['segments']),1) if a!=b]
assert set(changed)=={x[0] for x in edits}
assert all(k=='segments' or old[k]==d[k] for k in old)
class D(yaml.SafeDumper):
 def ignore_aliases(self,x):return True
D.add_representer(str,lambda d,s:d.represent_scalar('tag:yaml.org,2002:str',s,style=('|' if '\n' in s else '"')))
content=yaml.dump(d,Dumper=D,sort_keys=False,allow_unicode=True,width=100000)
assert yaml.safe_load(content)==d
tmp=p.with_suffix('.yaml.pending')
assert p.read_bytes()==before
with tmp.open('x',encoding='utf-8',newline='\n') as f:f.write(content)
tmp.replace(p)
print('SHA',hashlib.sha256(p.read_bytes()).hexdigest(),'changed',changed,'total_chars',sum(len(x['translation_ja']) for x in d['segments']))
