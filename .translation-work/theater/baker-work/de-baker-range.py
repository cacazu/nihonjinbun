import sys,pathlib,hashlib,re
d=pathlib.Path('.translation-work/theater/baker-work')
p=d/'theater-drama-36580.source'
b=p.read_bytes()
assert hashlib.sha256(b).hexdigest()=='c58bf6253b0f390ecf15208ceaf2cb518f0bd04102a8ba7b66db727b5c0907cb'
lines=b.decode('latin1').replace('\r','').split('\n')
a,z=map(int,sys.argv[1:3])
if len(sys.argv)>3:
 i=a
 while i<=z:
  if not lines[i-1].strip():i+=1;continue
  e=i
  while e<z and lines[e].strip():e+=1
  block=' '.join(t.strip() for t in lines[i-1:e])
  print(f'{i}–{e}: {block if len(sys.argv)>4 else block[:160]}')
  i=e+1
else:
 for i in range(a,z+1):print(f'{i}: {lines[i-1]}')
