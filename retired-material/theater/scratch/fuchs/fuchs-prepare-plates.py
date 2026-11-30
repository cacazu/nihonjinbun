from pathlib import Path
from PIL import Image
from io import BytesIO
import hashlib,subprocess,sys,yaml
d=Path(__file__).resolve().parent
repo=d.parents[3]
root=repo/'theater/drafts/fuchs'
p=root/'fuchs-revolution-of-the-theatre-de-ja.yaml'
val=(Path(__file__).resolve().parents[5] / 'book-sources/translated-yaml/scripts/translation_yaml.py')
raw=p.read_bytes()
s=raw.decode('utf8')
data=yaml.safe_load(s)
assert data['segments'][-1]['id']=='chapter-01-p034'
assert [a['status'] for a in data['assets']]==['planned','planned']
class L(str): pass
class Q(str): pass
class D(yaml.SafeDumper):
    def ignore_aliases(self,data): return True
    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,False)
D.add_representer(L,lambda d,v:d.represent_scalar('tag:yaml.org,2002:str',v,style='|'))
D.add_representer(Q,lambda d,v:d.represent_scalar('tag:yaml.org,2002:str',v,style='"'))
def q(x):
    if isinstance(x,L):return x
    if isinstance(x,str):return Q(x)
    if isinstance(x,list):return list(map(q,x))
    if isinstance(x,dict):return {k:q(v) for k,v in x.items()}
    return x
def dump(k,v):
    return yaml.dump(q({k:v}),Dumper=D,allow_unicode=True,width=99999,sort_keys=False,line_break='\n')
photos=[
 (17,(103,570,1341,2391),'plate-lauchstaedt',
  'e525898ea7b5f21847f6c781cbbb88c5e51c32264785df7fd18cefb7ab72adc2',
  {'status':'public_domain','jurisdiction':'JP / DE / US','attribution':'撮影者名の表示なし。Georg Fuchs, Die Revolution des Theaters, Georg Müller, 1909, 序文直後の図版。トロント大学所蔵本のInternet Archiveスキャン。',
  'evidence_url':'https://archive.org/details/dierevolutiondes00fuchuoft/page/n17/mode/1up',
  'note_ja':'頁全体と題字を照合。1909年のミュンヘン・ライプツィヒ刊本で無署名の外観写真として公表。独1907年美術・写真著作権法26条の公刊後10年、現行UrhGの無名公表66・69条、写真72条、復活の経過規定137f条および日本の旧法23条、現行52・58条と不復活の経過措置に照らして保護期間満了と判断。米国は外国作品の復活がある場合も当初から存在したと仮定した残存期間に限る（米著作権局Circular 38B）。画像は既刊図版の忠実なデジタル複製を回転・裁ち出ししたもの。新たな写真作品・現代の修復写真は使用しない。'}),
 (51,(305,625,1129,2459),'wolff-lauchstaedt-section',
  '2ef1bc2c4d6980e8e1e9f2476025a4e6a79b6e9d708ed6e9997d06ef1a2cd9c8',
  {'status':'public_domain','jurisdiction':'JP / DE / US','attribution':'ブリーゼン、ラウフシュテット劇場の断面図（1816年）。Gustav Wolff『Das Goethe-Theater in Lauchstädt』（1908年刊）を出典とするGeorg Fuchs 1909年刊本の図版。トロント大学所蔵本のInternet Archiveスキャン。',
  'evidence_url':'https://www.bvpi.de/bvpi/downloads/der-pruefingenieur/Pruefingenieur_62.pdf#page=42',
  'note_ja':'紙面にはヴォルフの刊本からの転載とある。Landesarchiv Sachsen-Anhalt, Lith.K. Nr.36（横断面および縦断面）の縦断面を掲載した上記比較資料42頁図4と、書き込み・窓・筋交い・客席・右上から弧を描く屋根線を照合し、同一原図の一部と特定した。劇場公式の沿革が当該断面図をブリーゼンの1816年のものとする。ヴォルフ（1930年没）は1908年の出典書の著者で、原図作者ではない。1909年以前に公刊された古図および忠実な複製の保護期間は満了。現代の比較資料の画像は転載しない。'}),
]
for (n,(x0,y0,x1,y1),name,before,rights),a in zip(photos,data['assets'],strict=True):
    dst=root/a['path']
    assert dst.name==name+'.jpg'
    assert hashlib.sha256(dst.read_bytes()).hexdigest()==before
    im=Image.open(d/f'fuchs-plate-iiif-{n}.jpg').convert('RGB')
    w,h=im.size
    assert (w,h)==(1800,3000)
    out=im.crop((x0,y0,x1,y1)).transpose(Image.Transpose.ROTATE_270)
    buf=BytesIO();out.save(buf,format='JPEG',quality=95,subsampling=0,optimize=True)
    bb=buf.getvalue()
    loc={'source_id':'uoft-1909','precision':'page','url':f'https://iiif.archive.org/iiif/dierevolutiondes00fuchuoft%24{n}/full/1800,/0/default.jpg'}
    a.update(status='available',rights=rights,source_locations=[loc],sha256=hashlib.sha256(bb).hexdigest(),
        bytes=len(bb),width=out.width,height=out.height,processing=[
            {'kind':'crop','description_ja':'1909年版の図版の画像枠全体を裁ち出した。枠外の活字題字は別途翻刻・翻訳した。','crop':{'unit':'pixel','x':x0,'y':y0,'width':x1-x0,'height':y1-y0},'coordinate_image_width':w,'coordinate_image_height':h},
            {'kind':'rotate','description_ja':'本来の横向きで読めるよう、時計回りに90度回転した。'}])
    dst.write_bytes(bb)
    print(name,out.size,a['sha256'])
sd=data['scope']
assert sorted(i for gap in sd['known_gaps'] for i in gap.get('figure_ids',[]))==['figure-lauchstaedt','figure-wolff-lauchstaedt-section']
sd['known_gaps']=[g for g in sd['known_gaps'] if not g.get('figure_ids')]
sd['included'][0]['description_ja']=sd['included'][0]['description_ja'].replace('序文直後の図版の題字','序文直後の写真と題字').replace('ヴォルフ出典の図版の題字','ヴォルフ出典の断面図・題字・図中文字')
fig=data['figures'][1]
fig['text_segment_ids']=['chapter-01-wolff-section-label']
source_loc=data['segments'][next(i for i,a in enumerate(data['segments']) if a['id']=='chapter-01-wolff-section-caption')]['source_locations']
label={'id':'chapter-01-wolff-section-label','section_id':'chapter-01','kind':'figure_text','origin':'source','source_text':L('Längen Profil nach der Linie A. B.\nRhein. Fuß'),'source_languages':['de'],'source_locations':source_loc,'translation_ja':L('A–B線に沿った縦断面図\nラインラントのフィート（尺度）'),'translation_status':'draft'}
scope_at=s.index('\nscope:\n')+1
scope_end=s.index('\nsections:\n',scope_at)+1
fig_at=s.index('\nassets:\n')+1
fig_end=s.index('\nworkflow:\n',fig_at)+1
s=s[:fig_at]+dump('assets',data['assets'])+dump('figures',data['figures'])+s[fig_end:]
s=s[:scope_at]+dump('scope',sd)+s[scope_end:]
anchor='  - id: "chapter-01-p029"\n'
assert s.count(anchor)==1
s=s.replace(anchor,dump('segments',[label]).split('\n',1)[1]+anchor)
check=yaml.safe_load(s)
assert len(check['segments'])==len(data['segments'])+1
assert [sg for sg in check['segments'] if sg['id']!=label['id']]==data['segments']
tmp=d/'fuchs-validate-plates-01.yaml'
tmp.write_text(s,encoding='utf8',newline='\n')
subprocess.run([sys.executable,str(val),'--root',str(root),str(tmp)],check=True)
assert p.read_bytes()==raw
p.write_bytes(tmp.read_bytes())
print('SOURCE YAML sha256',hashlib.sha256(p.read_bytes()).hexdigest())
