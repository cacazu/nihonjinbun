from pathlib import Path
import hashlib, importlib.util, yaml, re, os, sys
work=Path(__file__).resolve().parent.parent
src=work/'french-sources'
out=work/'drafts'/'theatre'/'appia-oeuvre-art-vivant-1921-fr-ja.yaml'
batch,section,next_note,count = sys.argv[1:5]
count=int(count)
before=out.read_bytes()
doc=yaml.safe_load(before)
assert hashlib.sha256((src/'appia.pdf').read_bytes()).hexdigest()==doc['sources'][0]['sha256']
assert len(doc['segments'])==count
assert doc['workflow']['stage']=='translating'
os.chdir(src)
spec=importlib.util.spec_from_file_location('prepare_appia',src/'prepare_appia.py')
mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
rows=[]
for line in (work/'scratch'/batch).read_text(encoding='utf-8-sig').splitlines():
 if not line.strip(): continue
 ix,pg,kind,ja=line.split('|',3)
 raw_ids, sep, part=ix.partition(':')
 ids=tuple(int(i) for i in raw_ids.split('+'))
 fr=mod.french(ids).strip()
 if part in ('a','b'):
  a,b=fr.split(' f- Le corps humain,',1)
  fr=a if part=='a' else 'Le corps humain,'+b
 elif part in ('c','d'):
  a,b=fr.split(' Ce phénomène hiérarchique',1)
  fr=a if part=='c' else 'Ce phénomène hiérarchique'+b
 elif part in ('e','f'):
  a,b=fr.split(' Pourtant une action dramatique',1)
  fr=a if part=='e' else 'Pourtant une action dramatique'+b
 elif part in ('g','h'):
  a,b=fr.split(' ^ En renonçant',1)
  fr=a if part=='g' else 'En renonçant'+b
 elif part in ('i','j'):
  a,b=fr.split(' <» Vouloir représenter',1)
  fr=a if part=='i' else 'Vouloir représenter'+b
 elif part in ('k','l'):
  a,b=fr.split(' fRobinson Crusoë',1)
  fr=a if part=='k' else 'Robinson Crusoë'+b
 elif part in ('m','n'):
  a,b=fr.split(' J Nous avons mentionné',1)
  fr=a if part=='m' else 'Nous avons mentionné'+b
 elif part in ('o','p'):
  a,b=fr.split(' Pour la grande majorité',1)
  fr=a if part=='o' else 'Pour la grande majorité'+b
 elif part in ('q','r'):
  a,b=fr.split(' 1"’ L’Expérience de la beauté',1)
  fr=a if part=='q' else 'L’Expérience de la beauté'+b
 elif part in ('u','v'):
  a,b=fr.split(' r’ Telle a été',1)
  fr=a if part=='u' else 'Telle a été'+b
 elif part:
  start,end=part.split(',')
  fr=fr[int(start) if start else None:int(end) if end else None].strip()
 fr=fr.replace('f( Quand','« Quand').replace('prophétie. . Qui','prophétie. Qui').replace('pi ennent','prennent').replace('ellemême','elle-même').replace('modifica- ^ tions','modifications').replace('imxpose','impose').replace('viej normale','vie normale')
 fr=fr.replace('S\'il existait','S’il existait')
 if section=='space':
  for a,b in {'aUiés':'alliés','parles mouvements':'par les mouvements','plus Umités':'plus limités','’Je m’explique':'Je m’explique','imphcitement':'implicitement','reUgieuse':'religieuse','attachej Pour':'attache. Pour','parfaite. j':'parfaite.','piHer':'pilier','L’opposition .':'L’opposition','devenu vivant !j':'devenu vivant !','donc/ les':'donc les','inanimées.* Sans':'inanimées. Sans',r'notre \ imagination':'notre imagination','complètement J fourvoyé':'complètement fourvoyé'}.items():
   fr=fr.replace(a,b)
 if section=='color':
  for a,b in {'n’avonsnous':'n’avons-nous','peutêtre':'peut-être','^Avec':'Avec','décor peintjLa':'décor peint. La','l’eSet pénible':'l’effet pénible',r'à \ expression':'à l’expression','Hgne':'ligne'}.items():
   fr=fr.replace(a,b)
 if section=='fusion':
  for a,b in {'Ubératrice':'libératrice','à cejeu':'à ce jeu','accommo4er':'accommoder','ateher':'atelier','singuHères':'singulières','oubHe':'oublie','consentàs’enaccommoder;il':'consent à s’en accommoder; il','confUt':'conflit','obhgent':'obligent','hmité':'limité','pour r auteur':'pour l’auteur','apparition. ÎLe':'apparition. Le','récit ,et':'récit, et','rien changer^':'rien changer.','etc.^Ç—':'etc… —','cet artist£jEn':'cet artiste. En','appelle un- titre':'appelle un titre'}.items():
   fr=fr.replace(a,b)
 if section=='fusion':
  for a,b in {'question: u Qu’est-ce':'question : « Qu’est-ce','représente?»':'représente ? »','etc.. le':'etc... le','rehgieux':'religieux','bibhques':'bibliques','possibiHtés':'possibilités','œuvre d’art,’ S’il':'œuvre d’art. S’il','humanitéJSi':'humanité. Si','p Ceci nous ramène':'Ceci nous ramène','du ’ choix':'du choix','intelhgibles':'intelligibles','pénétrerat-elle':'pénétrera-t-elle','cette vielà':'cette vie-là','xix™« siècle':'XIXᵐᵉ siècle','Pour, lui':'Pour, lui','n’avaientils':'n’avaient-ils','seras’ riche':'seras riche','et toi. Toi':'et toi, Toi','ma i fresque':'ma fresque','Je suis l’art)).':'Je suis l’art ».','intellectuahsé':'intellectualisé'}.items():
   fr=fr.replace(a,b)
 if section=='fusion':
  for a,b in {'nousmêmes':'nous-mêmes','conduits. fCe':'conduits. Ce','notre corps rexprimer?Pour':'notre corps l’exprime. Pour','étendue. «Notre':'étendue. Notre','drajimatique':'dramatique','r L’œuvre vit':'L’œuvre vit','destinées^jf':'destinées.','nous-même^ et':'nous-même, et','sève.îL’Etre':'sève. L’Etre','vivantjl et':'vivant; et','il inchne':'il incline','contexte. « Ou bien':'contexte. » Ou bien','une appUcation':'une application','désirer la parole. )>':'désirer la parole. »','art.[I^a vue':'art. La vue','qu’immobihser':'qu’immobiliser','celle de V expérience':'celle de l’expérience','d’immobiHté':'d’immobilité'}.items():
   fr=fr.replace(a,b)
 if section=='collaboration':
  for a,b in {'vivant. ’L’art':'vivant. L’art','sera. le résultat':'sera le résultat','corps - —':'corps —','précieux. ’En':'précieux. En','particuhèrement':'particulièrement','supérieurement/Tette':'supérieurement. Cette','donner,et':'donner, et','accompHe':'accomplie','etc.. lui':'etc... lui','possible^] Et':'possible. Et','l’équihbre':'l’équilibre','l’appUcation':'l’application','une apphcation':'une application','La vie de l’œuvre se l’Expression':'La vie de l’œuvre se manifeste aussi dans cette oscillation entre le Signe et l’Expression','l’histoire.’ A Genève':'l’histoire. A Genève','principes. |Le':'principes. Le','réahsation':'réalisation','coUaborittion':'collaboration'}.items():
   fr=fr.replace(a,b)
 if section=='unknown':
  for a,b in {'l’anomahe':'l’anomalie','« moralité «':'« moralité »','parceque':'parce que','confusion .’Etre':'confusion. Etre','animé, j':'animé.','responsabihtés':'responsabilités','à luimême':'à lui-même','corps.tLe':'corps. Le','Nous le pouvons. ;':'Nous le pouvons.','etc.. est':'etc... est','son travail Un':'son travail Un','nous nous, maintenons':'nous nous maintenons','que lui..,':'que lui...,'}.items():
   fr=fr.replace(a,b)
 if section=='unknown':
  for a,b in {'nos maijjs':'nos mains','nous «Bsure':'nous assure','et, Hbérés':'et, libérés','personnaUté':'personnalité','des Umitations':'des limitations','nouvelles..^':'nouvelles...','de l’afftrmer':'de l’affirmer','position socia’e':'position sociale','Le moindre geste la révèle':'Le moindre geste la révèle.','concerts, etc.. se':'concerts, etc... se','etc., etc.. deviendront':'etc..., etc... deviendront'}.items():
   fr=fr.replace(a,b)
 if section=='flame':
  for a,b in {r'\ds-à-vis':'vis-à-vis','nousmêmei,et':'nous-mêmes et','réaUsation':'réalisation','iL’art vivant':'L’art vivant','artistiquej Ce':'artistique. Ce','interdite.':'interdite.'}.items():
   fr=fr.replace(a,b)
 if section=='drawings':
  for a,b in {'DE55IN5':'DESSINS','étemelles':'éternelles','rm fragment':'un fragment','et U n’y':'et il n’y','technique même, est':'technique même est','Théoriquement,,':'Théoriquement,','Wa.gneT-musîcien':'Wagner-musicien','Wagner-rfratnaturge':'Wagner-dramaturge','admirable. d’agir':'admirable, d’agir','sang- froid':'sang-froid','trouvant ^ dans':'trouvant dans','quelquesuns':'quelques-uns','dimensions „et':'dimensions et','wagnérienne . et':'wagnérienne et','techni- ’ ques':'techniques','vm idéal':'un idéal','etc.. Jaques':'etc... Jaques'}.items():
   fr=fr.replace(a,b)
 if section=='drawings' and pg.startswith('pdf:'):
  edits={'11 est impossible':'Il est impossible','PARSIFAL I "^ acte':'PARSIFAL Iᵉʳ acte','Klle':'Elle','SaintGraal':'Saint-Graal','forèl-temple':'forêt-temple','nos veux':'nos yeux','fùis':'fûts','PARSIFAL 11’"^ acte':'PARSIFAL IIᵐᵉ acte','a( construit':'a construit','cliàteau':'château','sonores. . .':'sonores...','PARSIFAL III’"^ acte':'PARSIFAL IIIᵐᵉ acte','Eneffet,Parsifal':'En effet, Parsifal','11 apparaît':'Il apparaît','TRISTAN Iir- acte':'TRISTAN IIIᵐᵉ acte','«Un biirg breton, livré à l’abandon»':'« Un burg breton, livré à l’abandon »','nuit,une':'nuit, une','l&voit':'la voit','la voile parait':'la voile paraît','arrivée d’isolde':'arrivée d’Isolde','« praticable»':'« praticable »','L’OR DU RHIN ; le Walhall.':'L’OR DU RHIN ; le Walhall.','W’otan':'Wotan','à droite^ conduit':'à droite, conduit','«praticable»':'« praticable »','La roche des "Walkiires.':'La roche des Walküres.','Brûnhilde':'Brünhilde','II a donc':'Il a donc','W’alkure':'Walküre','la Walkiire':'la Walküre','(W’alkure':'(Walküre','Walkure endormie':'Walküre endormie','III""':'IIIᵐᵉ','jMais':'Mais','le tête-à-tête':'le tête-à-tête','\’altraute':'Waltraute','1’ acte':'Iᵉʳ acte','Il sont faits':'Il sont faits','linstitul JaquesDalcroze':'l’institut Jaques-Dalcroze','la tète':'la tête','rocher. . .—':'rocher... —','nvmphes':'nymphes','ORPHEE DE GLUCK':'ORPHÉE DE GLÜCK','Si Ton évoque':'Si l’on évoque','1939':'1909','stvie':'style','mise en valetir':'mise en valeur','forét':'forêt','dexenir':'devenir','Fauteur':'l’auteur','cvprès':'cyprès','ATAR S.A., GENÈVE':'ATAR S. A., GENÈVE'}
  for a,b in edits.items():fr=fr.replace(a,b)
  if ids==(495,496):fr='CLICHÉS ET IMPRESSION~ATAR S. A., GENÈVE~~IMPRIMÉ EN SUISSE'
 assert fr and ja
 if pg.startswith('pdf:'):
  page,*end=map(int,pg[4:].split('-'))
  P=dict(source_id='print',precision='page',pdf_page=page)
  if end:P['pdf_page_end']=end[0]
 else:
  page,*end=map(int,pg.split('-'))
  P=dict(source_id='print',precision='page',pdf_page=page+6)
  if end:P['pdf_page_end']=end[0]+6
  P['printed_page']=str(page)
  if end:P['printed_page_end']=str(end[0])
 sid=f'appia-{count+len(rows)+1:04d}'
 row=dict(id=sid,section_id=section,kind=kind,origin='source',source_text=fr.replace('~','\n'),source_languages=['fr'],source_locations=[P],translation_ja=ja.replace('~','\n'),translation_status='draft')
 if kind=='note_body':
  assert rows
  prev=len(rows)-1
  while rows[prev]['kind']=='note_body':prev-=1
  owner=rows[prev];idx=len(rows)-prev-1
  a=[m.start() for m in re.finditer(r'\*',owner['source_text'])]
  b=[m.start() for m in re.finditer(r'\*',owner['translation_ja'])]
  assert len(a)==len(b) and idx<len(a),(sid,owner['id'])
  notes=doc.setdefault('notes',[]);refs=doc.setdefault('references',[])
  nn=len(notes)+1;nid=f'appia-note-{nn:02}'
  notes.append(dict(id=nid,origin='author',label='*',form='footnote',body=[dict(segment_id=sid)],source_locations=[P]))
  refs.append(dict(id=f'appia-ref-{nn:02}',kind='note',origin='source',status='verified',**{'from':dict(segment_id=owner['id'],source_span=dict(start=a[idx],end=a[idx]+1,exact='*'),translation_span=dict(start=b[idx],end=b[idx]+1,exact='*')),'to':dict(type='note',id=nid)}))
 rows.append(row)
assert rows
if section not in {x['id'] for x in doc['sections']}:
 assert rows[0]['kind']=='heading'
 doc['sections'].append(dict(id=section,parent_id=None,kind='section',heading_segment_ids=[rows[0]['id']],origin='source'))
doc['segments'].extend(rows)
end=len(doc['segments'])
doc['scope']['known_gaps']=[dict(source_id='print',description_ja=f'初稿は {rows[-1]["id"]} まで。次の対訳ID appia-{end+1:04d} から未訳。{next_note}')]
if section=='flame':
 doc['scope'].setdefault('excluded',[]).append(dict(source_id='print',description_ja='第8節の原刊103頁（PDF109頁）に載るジャック・シュヌヴィエール署名の詩は、権利確認が済むまで原文と日本語訳を収録しない。アッピア自身の章題・本文は収録する。'))
class D(yaml.SafeDumper):
 def ignore_aliases(self,data):return True
D.add_representer(str,lambda d,s:d.represent_scalar('tag:yaml.org,2002:str',s,style=('|' if '\n' in s else '"')))
txt=yaml.dump(doc,Dumper=D,sort_keys=False,allow_unicode=True,width=100000)
check=yaml.safe_load(txt)
assert check['segments'][:count]==yaml.safe_load(before)['segments']
assert [s['id'] for s in check['segments']]==[f'appia-{i:04d}' for i in range(1,end+1)]
assert out.read_bytes()==before
tmp=out.with_suffix('.yaml.pending')
with tmp.open('x',encoding='utf-8',newline='\n') as f:f.write(txt)
tmp.replace(out)
print(rows[0]['id'],rows[-1]['id'],len(rows),sum(len(x['translation_ja']) for x in rows),'total',end,sum(len(x['translation_ja']) for x in check['segments']))
