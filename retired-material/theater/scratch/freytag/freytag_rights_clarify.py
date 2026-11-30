from pathlib import Path
import pathlib,sys,hashlib,subprocess,yaml
d=Path(__file__).resolve().parent
repo=d.parents[3]
root=repo/'theater/drafts/freytag'
p=root/'freytag-technique-of-drama-de-ja.yaml'
v=(Path(__file__).resolve().parents[5] / 'book-sources/translated-yaml/scripts/translation_yaml.py')
raw=p.read_bytes()
s=raw.decode('utf8')
old=yaml.safe_load(s)
changes={
'原著者は1895年没。標題紙裏の翻訳権留保は刊行時の表示として収録する。':'原著者は1895年没。標題紙裏の翻訳権留保は1863年刊行時の表示として収録する。作品自体の保護期間と、所蔵機関による紙面デジタル複製の表示を区別する。標題紙の出版者名は S. Hirzel。e-rara の書誌欄は G. Hirzel とするが、初版標題紙 https://www.e-rara.ch/zuz/content/zoom/28070994 の表記を採る。',
'紙面画像は e-rara の Public Domain Mark 表示に従う。翻刻は同館の機械OCRを補助に、1863年版紙面を直接照合したもの。':'紙面画像には書誌ページが Public Domain Mark 1.0 を表示する。e-rara 共通利用案内 https://www.e-rara.ch/wiki/termsOfUse は著作権の満了した公開資料を商用・非商用を含め無制限で利用可とし、再利用時に正確な出典表記を求める。共通案内の見本提供（should）、書誌ページの見本送付・掲載先通知（asks）は協力の依頼として記載され、商用制限や事前許諾の条件とはされていない。新しい翻刻は同館の機械OCRを補助に、1863年版紙面を直接照合したもの。',
'フライタークが1863年初版に載せた図。e-raraでPublic Domain Mark。所蔵機関の参照表記（著者・刊行地・所蔵請求記号・永続識別子）と原刊頁を記録。忠実な原寸切り出し。':'フライタークが1863年初版に載せた図。原図とe-rara紙面デジタル複製を区別し、原寸切り出しのみ使用。所蔵・公有表示 https://www.e-rara.ch/zuz/content/titleinfo/28070988 、案内 https://www.e-rara.ch/wiki/termsOfUse 。商用を含む利用可。正確な出典を表記し、見本・URLの提供は書誌の依頼と区別する。',
'Zentralbibliothek Zürich, CFM K 65, p. 100 / e-rara':'Gustav Freytag, Die Technik des Dramas. Leipzig: S. Hirzel, 1863, p. 100. Zentralbibliothek Zürich, CFM K 65 / e-rara, https://doi.org/10.3931/e-rara-101698',
}
for a,b in changes.items():
    assert s.count(a)==1,a
    s=s.replace(a,b)
new=yaml.safe_load(s)
assert all(old[k]==new[k] for k in old if k not in ('sources','assets'))
tmp=d/'freytag-validate-rights.yaml'
tmp.write_text(s,encoding='utf8',newline='\n')
subprocess.run([sys.executable,str(v),'--root',str(root),str(tmp)],check=True)
assert p.read_bytes()==raw
p.write_bytes(tmp.read_bytes())
print(hashlib.sha256(p.read_bytes()).hexdigest())
