from pathlib import Path
import hashlib,yaml
p=Path('../drafts/theatre/aubignac-pratique-du-theatre-1657-fr-ja.yaml')
raw=p.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='fe6bf18c9cb238158bc12bd6c4527d6abee882aeace5c8e9fbe8b57fed03a4b6'
d=yaml.safe_load(raw)
d['scope']['included'][0]['description_ja']='1657年初版の標題紙、出版特許状、本文全四巻、巻末の三篇（ソポクレス『アイアス』の分析、『パンテー』評、フランス演劇再建案）と原刊目次を翻訳対象とする。印刷された欄外注を含む。'
d['scope']['excluded'][0]['description_ja']='所蔵印、字のない装飾、本文と重複する折丁記号と柱、および帰属の確認できない底本冊子の後筆は独立した翻訳対象としない。後筆が印刷字を覆う場合は、判読の留保または補読を記す。'
s=next(s for s in d['segments'] if '[meilleurs]' in (s['source_text'] or ''))
s['source_variants']=[dict(kind='corrected',text='meilleurs',source_locations=[dict(source_id='print',precision='page',printed_page='33',pdf_page=36)],description_ja='この一語は原刊33頁の印刷字を後筆の抹消が覆う。欄外に同じ箇所への追記 meilleurs が明瞭に残るので、括弧で区別して補った。')]
s=next(s for s in d['segments'] if s['id']=='aubignac-0063')
s['source_variants']=[dict(kind='diplomatic',text='Par exemple, [illisible] Euripide',source_locations=[dict(source_id='print',precision='page',printed_page='29',pdf_page=32)],description_ja='原刊29頁、後筆で「Par exemple,」と「Euripide」の間の短い字群が塗りつぶされており、本文では補わない。')]
s=next(s for s in d['segments'] if s['id']=='aubignac-0039')
s['translation_ja']=s['translation_ja'].replace('掘り出し物の死体','掘り出された死体')
class D(yaml.SafeDumper):
 def ignore_aliases(self,x):return True
D.add_representer(str,lambda d,s:d.represent_scalar('tag:yaml.org,2002:str',s,style=('|' if '\n' in s else '"')))
payload=yaml.dump(d,Dumper=D,sort_keys=False,allow_unicode=True,width=100000)
assert p.read_bytes()==raw and yaml.safe_load(payload)==d
t=p.with_suffix('.yaml.pending')
with t.open('x',encoding='utf-8',newline='\n') as f:f.write(payload)
t.replace(p)
print(hashlib.sha256(p.read_bytes()).hexdigest(),len(d['segments']),sum(len(s['translation_ja']) for s in d['segments']))
