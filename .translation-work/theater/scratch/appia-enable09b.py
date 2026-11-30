from pathlib import Path
p=Path('appia-append.py')
s=p.read_text(encoding='utf-8')
i=s.index(' assert fr and ja')
s=s[:i]+""" if section=='drawings' and pg.startswith('pdf:'):
  edits={'11 est impossible':'Il est impossible','PARSIFAL I "^ acte':'PARSIFAL Iᵉʳ acte','Klle':'Elle','SaintGraal':'Saint-Graal','forèl-temple':'forêt-temple','nos veux':'nos yeux','fùis':'fûts','PARSIFAL 11’"^ acte':'PARSIFAL IIᵐᵉ acte','a( construit':'a construit','cliàteau':'château','sonores. . .':'sonores...','PARSIFAL III’"^ acte':'PARSIFAL IIIᵐᵉ acte','Eneffet,Parsifal':'En effet, Parsifal','11 apparaît':'Il apparaît','TRISTAN Iir- acte':'TRISTAN IIIᵐᵉ acte','«Un biirg breton, livré à l’abandon»':'« Un burg breton, livré à l’abandon »','nuit,une':'nuit, une','l&voit':'la voit','la voile parait':'la voile paraît','arrivée d’isolde':'arrivée d’Isolde','« praticable»':'« praticable »','L’OR DU RHIN ; le Walhall.':'L’OR DU RHIN ; le Walhall.','W’otan':'Wotan','à droite^ conduit':'à droite, conduit','«praticable»':'« praticable »','La roche des "Walkiires.':'La roche des Walküres.','Brûnhilde':'Brünhilde','II a donc':'Il a donc','W’alkure':'Walküre','la Walkiire':'la Walküre','(W’alkure':'(Walküre','Walkure endormie':'Walküre endormie','III""':'IIIᵐᵉ','jMais':'Mais','le tête-à-tête':'le tête-à-tête','\\’altraute':'Waltraute','1’ acte':'Iᵉʳ acte','Il sont faits':'Il sont faits','linstitul JaquesDalcroze':'l’institut Jaques-Dalcroze','la tète':'la tête','rocher. . .—':'rocher... —','nvmphes':'nymphes','ORPHEE DE GLUCK':'ORPHÉE DE GLÜCK','Si Ton évoque':'Si l’on évoque','1939':'1909','stvie':'style','mise en valetir':'mise en valeur','forét':'forêt','dexenir':'devenir','Fauteur':'l’auteur','cvprès':'cyprès','ATAR S.A., GENÈVE':'ATAR S. A., GENÈVE'}
  for a,b in edits.items():fr=fr.replace(a,b)
  if ids==(495,496):fr='CLICHÉS ET IMPRESSION~ATAR S. A., GENÈVE~~IMPRIMÉ EN SUISSE'
"""+s[i:]
s=s.replace("gagner,","gagner,")
compile(s,str(p),'exec')
p.write_text(s,encoding='utf-8')
