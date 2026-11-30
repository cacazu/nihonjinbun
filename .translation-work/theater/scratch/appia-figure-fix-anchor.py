from pathlib import Path
p=Path('appia-integrate-figures.py')
s=p.read_text(encoding='utf-8')
s=s.replace("normalize(img['preceding_commentary']['last_words_fr'])","normalize(' '.join(img['preceding_commentary']['last_words_fr'].split()[-5:]))")
p.write_text(s,encoding='utf-8')
