from pathlib import Path
p=Path('appia-append.py')
s=p.read_text(encoding='utf-8')
i=s.index(' assert fr and ja')
s=s[:i]+""" if section=='flame':
  for a,b in {r'\ds-à-vis':'vis-à-vis','nousmêmei,et':'nous-mêmes et','réaUsation':'réalisation','iL’art vivant':'L’art vivant','artistiquej Ce':'artistique. Ce','interdite.':'interdite.'}.items():
   fr=fr.replace(a,b)
"""+s[i:]
i=s.index('class D(')
s=s[:i]+"""if section=='flame':
 doc['scope'].setdefault('excluded',[]).append(dict(source_id='print',description_ja='第8節の原刊103頁（PDF109頁）に載るジャック・シュヌヴィエール署名の詩は、権利確認が済むまで原文と日本語訳を収録しない。アッピア自身の章題・本文は収録する。'))
"""+s[i:]
compile(s,str(p),'exec')
p.write_text(s,encoding='utf-8')
