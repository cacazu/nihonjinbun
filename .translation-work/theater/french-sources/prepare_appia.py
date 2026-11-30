import re,json
from pathlib import Path
ocr=re.split(r'\n\s*\n',Path('appia_ocr.txt').read_text(encoding='utf8'))
def french(indices):
 b='\n'.join(ocr[i] for i in indices)
 b=re.sub(r'(?<=\w)-\s*\n\s*(?=\w)','',b)
 b=' '.join(b.split()).replace("'",'’')
 for a,z in {'httérature':'littérature','Hre':'lire','l^^peinture':'la peinture','da.ns':'dans','beauxarts':'beaux-arts','— ,':'—,','de cette façon':'de cette façon','l’ espace':'l’espace','r}^thme':'rythme','le peinture':'la peinture','l’ ordonnance':'l’ordonnance','poète ne saurait':'poète ne saurait'}.items():
  b=b.replace(a,z)
 for a,z in {'plastiq^ue':'plastique','élérpents ,':'éléments','impHque':'implique','\\dvant':'vivant','mise ea scène':'mise en scène','point de vue 011':'point de vue où','trompel’œil':'trompe-l’œil','d’ampHfier':'d’amplifier','mobiUté':'mobilité','quahté':'qualité','l’éloigné':'l’éloigne','vSa participation':'Sa participation','symboHque':'symbolique','l’actear':'l’acteur','11 faut':'Il faut','cpie cette':'que cette','s’afftrme':'s’affirme','temps noanal':'temps normal','quedité':'qualité','ne ressortant,':'ne ressortent,','dans^ le':'dans le'}.items():
  b=b.replace(a,z)
 if indices in ([101],[105],[108],[119],[123]):b=re.sub(r'^[•♦*]\s*','',b)
 if indices==[116,118]:b=b.split(' Pourquoi donc le temps')[0]
 for a,z in {'mobilité^ejcErime^':'mobilité exprime','dutemps ! j':'du temps !','m^ais':'mais','ou im chanteur':'ou un chanteur','temps ^ normal':'temps normal','réahté':'réalité','mobihté':'mobilité','il. est indirect':'il est indirect','musique. = Les':'musique. Les','musiciencompositeur':'musicien-compositeur','r’C’est':'C’est','temips':'temps','ijmmédiate':'immédiate','appropriés.’':'appropriés.','formelle^ pour':'formelle, pour','offrirontils':'offriront-ils'}.items():
  b=b.replace(a,z)
 if len(indices)>1 and indices[0]==118:b='Pourquoi donc le temps'+b.split(' Pourquoi donc le temps',1)[1]
 return b
if __name__=='__main__':
 for line in Path('appia-next.tsv').read_text(encoding='utf-8-sig').splitlines():
  if line.strip():
   ix,page,kind,ja=line.split('|',3)
   print(f"{page}|elements|{kind}|{french([int(i) for i in ix.split('+')])}|{ja}")
