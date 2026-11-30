from pathlib import Path
p=Path('appia-append.py')
s=p.read_text(encoding='utf-8')
i=s.index(' elif part:')
s=s[:i]+""" elif part in ('u','v'):
  a,b=fr.split(' r’ Telle a été',1)
  fr=a if part=='u' else 'Telle a été'+b
"""+s[i:]
i=s.index(' assert fr and ja')
s=s[:i]+""" if section=='drawings':
  for a,b in {'DE55IN5':'DESSINS','étemelles':'éternelles','rm fragment':'un fragment','et U n’y':'et il n’y','technique même, est':'technique même est','Théoriquement,,':'Théoriquement,','Wa.gneT-musîcien':'Wagner-musicien','Wagner-rfratnaturge':'Wagner-dramaturge','admirable. d’agir':'admirable, d’agir','sang- froid':'sang-froid','trouvant ^ dans':'trouvant dans','quelquesuns':'quelques-uns','dimensions „et':'dimensions et','wagnérienne . et':'wagnérienne et','techni- ’ ques':'techniques','vm idéal':'un idéal','etc.. Jaques':'etc... Jaques'}.items():
   fr=fr.replace(a,b)
"""+s[i:]
i=s.index(" page,*end=")
j=s.index(" sid=f'",i)
s=s[:i]+""" if pg.startswith('pdf:'):
  page,*end=map(int,pg[4:].split('-'))
  P=dict(source_id='print',precision='page',pdf_page=page)
  if end:P['pdf_page_end']=end[0]
 else:
  page,*end=map(int,pg.split('-'))
  P=dict(source_id='print',precision='page',pdf_page=page+6)
  if end:P['pdf_page_end']=end[0]+6
  P['printed_page']=str(page)
  if end:P['printed_page_end']=str(end[0])
"""+s[j:]
compile(s,str(p),'exec')
p.write_text(s,encoding='utf-8')
