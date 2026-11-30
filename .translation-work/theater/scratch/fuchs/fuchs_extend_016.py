from pathlib import Path
import hashlib,sys,subprocess,yaml,re
d=Path(__file__).resolve().parent
root=d.parents[1]/'drafts/fuchs'
p=root/'fuchs-revolution-of-the-theatre-de-ja.yaml'
v=(Path(__file__).resolve().parents[5] / 'book-sources/translated-yaml/scripts/translation_yaml.py')
raw=p.read_bytes()
s=raw.decode('utf8')
old=yaml.safe_load(s)
o=old['segments'][-1]
assert o['id']=='chapter-03-p016' and o['source_locations'][0]['printed_page_end']=='78'
newde=" — Das Gegenteil hat zu geschehen: die bedingungslose Unmittelbarkeit des Ausdruckes, die jener Bauerntanz hat, ist eher noch zu steigern, und es wird auch in künftigen Fällen oft die Suggestion zu Hilfe genommen werden müssen, um Jünglinge und Mädchen von Hemmungen durch das konventionelle „Schamgefühl“ zu erlösen, damit sie sich fessellos dem Dämon Rhythmus dahingeben, der ihnen durch das edle Blut rast, wenn die zauberischen Wellen der dramatischen Poesie oder der Musik es berühren. Die Madeleine und nach ihr die Ruth St. Denis haben Stürme des Entzückens entfesselt, haben Tausende und Tausende in einen Rausch versetzt, dessen die moderne Menschheit gar nicht fähig schien. Auch diese Tatsache ist von allergrößter Bedeutsamkeit! Man darf nun nicht mehr sagen, daß wir noch nicht reif seien für diesen großen Stil, daß wir noch kein „Publikum“ dafür hätten."
newja=" むしろ、反対のことをしなければならない。あの農民の踊りがもつ、何の条件もつけずにまっすぐに表す力は、いっそう強めるべきだ。今後も若い男や女を、しきたりによる「羞恥心」の抑えから解き放つために、しばしば暗示の助けを借りねばならないだろう。そうして、劇詩や音楽の魔法のような波がその気高い血に触れるとき、血の中を駆けめぐる律動の魔に、何にも縛られず身をゆだねられるようにするのだ。マグドレーヌと、彼女のあとに続いたルース・セント・デニスとは、歓喜の嵐を巻き起こした。幾千もの人々を、近代の人間にはまったくできそうになかった、陶酔のなかへ誘った。この事実もまたきわめて重要である。私たちはこの偉大な様式を迎える段階にはまだ達していない、この様式にふさわしい「観客」はまだいない、とは、もう言えない。"
for k,text in [('source_text',newde),('translation_ja',newja)]:
    assert text.startswith(' ')
    assert s.count(o[k])==1
    s=s.replace(o[k],o[k]+text)
for pre in ('chapter-03-p016','chapter-03'):
    token='  - id: "'+pre+'"\n'
    off=s.index(token)+len(token)
    x=s.index('printed_page_end: "78"',off)
    assert x-off<4000
    s=s[:x]+s[x:].replace('printed_page_end: "78"','printed_page_end: "79"',1)
checks={'第3章原刊78頁末まで':'第3章原刊79頁途中まで','第3章の原刊79頁冒頭':'第3章の原刊79頁途中（Schon bei Goethe …）'}
for a,b in checks.items():
    assert s.count(a)==1
    s=s.replace(a,b)
n=yaml.safe_load(s)
assert n['segments'][:-1]==old['segments'][:-1]
assert all(old[k]==n[k] for k in old if k not in ('segments','sections','scope'))
tmp=d/'fuchs-validate-p016-continuation.yaml'
tmp.write_text(s,encoding='utf8',newline='\n')
subprocess.run([sys.executable,str(v),'--root',str(root),str(tmp)],check=True)
assert p.read_bytes()==raw
p.write_bytes(tmp.read_bytes())
print(hashlib.sha256(p.read_bytes()).hexdigest())
