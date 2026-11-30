from pathlib import Path
import hashlib,yaml
p=Path('../drafts/theatre/aubignac-pratique-du-theatre-1657-fr-ja.yaml')
old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='689e86803230d91765741887326adf65c181af0fdb53fc655625557fcfa18fc5'
d=yaml.safe_load(old)
s={v['id']:v for v in d['segments']}
def id(n):return f'aubignac-{n:04}'
base='https://books.google.com/books?id=ME0ek0FB0DYC'
d['sources'].append(dict(id='lyon-1657',role='comparison',title='La Pratique du Theatre',languages=['fr'],url=base,edition='Paris : Antoine de Sommaville, 1657, exemplaire imprimé de la Bibliothèque municipale de Lyon, cote 345107.',contributor_ids=['author'],work_rights=dict(status='public_domain',jurisdiction='US',evidence_url=base+'&pg=PP5'),description_ja='1657年の初版をリヨン市立図書館の別個体で参照する。主底本に欠葉、付箋等による被覆、墨消し等がある場合、手書きでない同年印刷本文をこの画像で確認し、採録した箇所を角括弧と出典で区別する。画像は転載せず、照合した本文を独自に翻刻。',transcription_rights=dict(status='licensed',license_id='CC0-1.0',license_url='https://creativecommons.org/publicdomain/zero/1.0/')))
def loc(page,end=None):
 x=dict(source_id='lyon-1657',precision='page',printed_page=str(page),url=base+f'&pg=PA{page}')
 if end:x['printed_page_end']=str(end)
 return x
fr275='L’autre exemple est dans toute la justesse que le Poëme Dramatique eût pû souhaiter, ce qui nous doit faire avoüer que quand M. Corneille a medité fortement sur la conduite d’un Incident, il n’y a point d’Autheur parmy les Anciens & les modernes, qui s’y gouverne avec plus d’adresse. En sa Theodore dont il y a cinq Incidens notables, sçavoir la mort de Flavie. La sortie de Theodore hors de l’infame lieu de sa condamnation. La mort de Dydime & de Theodore par les mains de Marcelle. La mort de Marcelle de sa propre main. Et la blessure de Placide voulant se faire mourir. Tous ces Incidens sont si bien preparez qu’il n’y en a pas un qui n’ait pû vray-semblablement arriver en suite de toutes les choses qui les ont precedés. Que Flavie meure ce jour-là, cela n’est pas estrange, puis qu’on a dit plusieurs fois qu’elle estoit malade à l’extremité ; Mais quand on le dit, c’est seulement pour donner prétexte à la fureur de Marcelle, & aux moyens violens qu’elle employe pour se vanger de Theodore, sans qu’on prévoie que sa fille doive mourir si tost.'
fr276='Que Didime s’expose luy-méme pour sauver Theodore en luy baillant ses habits, cela pouvoit bien estre, puis qu’il paroist assez qu’il en estoit passionné, & que Theodore ne se défendoit contre son amour que par la sainteté de la Religion ; mais quand on parle de cette passion, ce n’est que pour fomenter en apparence la jalousie dans le cœur de Placide, sans qu’on en puisse préjuger une action si extraordinaire. Que Marcelle tuë de sa main Didime & Theodore, cela n’est point contre la vray-semblance ; Elle sçavoit l’amour de Placide, & la resolution qu’il avoit faite de sauver ces deux Mal-heureux ; elle le voyoit les armes à la main & suivi d’un grand nombre de ses amys ; ce sont d’assez grandes préparations pour faire que cette femme vange la mort de sa fille, & tous les outrages qu’elle avoit reçeu par un coup de fureur dans une occasion si précipitée ; Et neantmoins on ne pouvoit pas de toutes ces choses attendre cét évenement, elles ont toutes leurs motifs & leurs couleurs necessaires quand elles se découvrent sur la Scéne. Il en est de méme de la mort de Marcelle, elle a persecuté Placide, elle l’a outragé en la personne qu’il aymoit le mieux, elle le voit devant elle les armes à la main, elle ne vouloit pas tomber sous la puissance de son ennemy, elle estoit lors échauffée de divers sentimens tous furieux ; De toutes ces circonstances il s’ensuit vray-semblablement qu’elle a pû se tuer, & que méme elle a esté pressée de faire ce coup de desespoir. Quant à Placide qui se frappe pour mourir aprés avoir veû sa Maistresse égorgée par la main de son Ennemie, c’est un Incident assez bien préparé à cause du grand amour qu’il avoit pour elle, & par les dispositions où on le voit, de mépriser toutes sortes de grandeurs, de biens & de contentemens pour la posseder, comme estant sa souveraine felicité ; Et neantmoins de toutes ces considerations on ne pouvoit présumer autre chose, sinon qu’il feroit tous ses efforts pour la sauver. Ainsi tant d’évenemens si divers naissent d’eux-mémes, & sans aucune precipitation du sein de la Fable, pour parler avec les Anciens, & de l’assemblage de toutes les autres parties du Poëme. Je ne sçay pas quels sentimens M. Corneille a de cette Piéce, mais je le repéte, c’est à mon jugement son Chef-d’œuvre ; car bien que dans le Sujet, comme je l’ay remarqué ailleurs, le supplice auquel Theodore est condamnée laisse de mauvaises imaginations au Spectateur, tout ce qui dépend de l’art & de la prudence du Poëte est dans la derniere regularité ; & si le choix de la matiere eût répondu à la conduite de l’Ouvrier, j’estime que nous pourrions proposer cette Piéce comme un exemplaire achevé.'
for n,start,end,fr in [(275,168,169,fr275),(276,169,171,fr276)]:
 u=s[id(n)];a=loc(start,end)
 u['source_text']='['+fr+']';u['source_locations'].insert(0,a)
 u['source_variants'][0]['description_ja']='初版の同年リヨン本を本文に採用した。1715年版は再刊の異同を残すための比較。主底本は原刊168頁末と171頁初めが覆われ、原刊169–170頁はPDFに含まれない。'
 u['source_variants'].append(dict(kind='comparison',text=fr,source_locations=[a],description_ja='Acting Archivesの主底本で白く覆われた前後の文と欠葉を、同年リヨン本の原刊紙面で補った。'))
u=s[id(277)];u['source_locations'].insert(1,loc(171))
u['source_variants'].append(dict(kind='comparison',text='Qui',source_locations=[loc(171)],description_ja='同年リヨン本の印刷「Qui」を確認。主底本の手書き「Mais qui」は採らない。'))
u=s[id(344)]
old_span=u['source_text'].split('[')[1].split(']')[0]
fr='Aussi ne voyons-nous point que M. Corneille, que je propose toûjours pour le Maistre de la Scéne, ny aucun autre de nos Modernes, ayent jamais employé ce mauvais artifice, ayant fort bien reconnu qu’au Theatre il faut que toute l’Histoire s’explique par la suite des actions, & non par ce secours estranger ;'
u['source_text']=u['source_text'].replace(old_span,fr)
u['source_locations'].insert(1,loc(208))
u['source_variants'][0]['description_ja']='後代の1715年版147頁も同趣旨だが、本文は1657年リヨン本の綴字を採る。'
u['source_variants'].append(dict(kind='comparison',text=fr,source_locations=[loc(208)],description_ja='主底本の原刊208頁で白い貼紙状のものに覆われたコルネイユ評を、同年リヨン本の可読印刷から採録した。'))
for scope in d['scope']['included']:
 x=scope['description_ja']
 if scope['source_id']=='amsterdam-1715':
  x=x.replace('原刊168頁から171頁へ飛ぶ欠葉と前後の空白に相当する『テオドール』評は、出典を1715年版119–120頁だけとして節中に角括弧で収録した。','原刊168–171頁の『テオドール』評と原刊208頁の覆われたコルネイユ評は、後代1715年版の文も比較したが、採録した本文は同年リヨン本に拠る。').replace('原刊208頁の覆われたコルネイユ評も1715年版147頁から比較補足した。','')
 elif scope['source_id']=='print':
  x=x.replace('『パンテー』評','『パンテイア』評')
 scope['description_ja']=x
d['scope']['included'].append(dict(source_id='lyon-1657',description_ja='As the main facsimile has omissions, it is completed solely where needed using separately cited pages of another physical copy of the 1657 printing. 当面、原刊168–171頁の『テオドール』評（主底本の欠葉と前後の被覆）と、原刊208頁で被覆されたコルネイユ評の採録に用いた。'))
d['scope']['included'][-1]['description_ja']=d['scope']['included'][-1]['description_ja'].split('printing. ')[1]
class D(yaml.SafeDumper):
 def ignore_aliases(self,x):return True
D.add_representer(str,lambda d,s:d.represent_scalar('tag:yaml.org,2002:str',s,style=('|' if '\n' in s else '"')))
b=yaml.dump(d,Dumper=D,sort_keys=False,allow_unicode=True,width=100000)
assert yaml.safe_load(b)==d
q=p.with_suffix('.yaml.pending');assert p.read_bytes()==old
with q.open('x',encoding='utf-8',newline='\n') as f:f.write(b)
q.replace(p)
print(len(d['segments']),sum(len(v['translation_ja']) for v in d['segments']),hashlib.sha256(p.read_bytes()).hexdigest())
