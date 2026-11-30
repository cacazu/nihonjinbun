from pathlib import Path
import json,sys,hashlib
root=Path('.')
src=(root/'theater-drama-36580.source').read_bytes()
assert hashlib.sha256(src).hexdigest()=='c58bf6253b0f390ecf15208ceaf2cb518f0bd04102a8ba7b66db727b5c0907cb'
lines=src.decode('latin1').splitlines()
f=root/f'ch09-A-{int(sys.argv[1]):02}.json'; data=json.loads(f.read_bytes())
print(f,hashlib.sha256(f.read_bytes()).hexdigest(),len(data))
a,b=(int(n) for n in sys.argv[2:4]) if len(sys.argv)>2 else (1,len(data))
for p in data[a-1:b]:
 en=' '.join(l.strip() for l in lines[p['line_start']-1:p['line_end']] if l.strip())
 print(f"{p['id']} {p['line_start']}–{p['line_end']} {p['kind']}\n{en}\n→ {p['ja']}\n")
