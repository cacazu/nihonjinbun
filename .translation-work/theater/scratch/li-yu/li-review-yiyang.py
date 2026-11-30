
from pathlib import Path
import json,yaml,hashlib,sys,copy
from yaml import SafeDumper
f=Path(sys.argv[1]); q=Path(sys.argv[2]); raw=f.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='8bed46c322300d096fbb441b519b082d7415566d382ae2d9df6c242483b6d5e5'
doc=yaml.safe_load(raw); before=copy.deepcopy(doc); by={x['id']:x for x in doc['segments']}
changes=json.loads(q.read_bytes())
for key,x,y in changes:
 a=by[key]['translation_ja']; assert a.count(x)==1,(key,x,a.count(x)); by[key]['translation_ja']=a.replace(x,y)
for x,y in zip(doc['segments'],before['segments'],strict=True):
 assert {k:v for k,v in x.items() if k!='translation_ja'}=={k:v for k,v in y.items() if k!='translation_ja'}
class D(SafeDumper):
 def ignore_aliases(self,data):return True
 def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,False)
def rep(d,s):return d.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s else '"')
D.add_representer(str,rep)
data=yaml.dump(doc,Dumper=D,allow_unicode=True,sort_keys=False,width=100000); assert yaml.safe_load(data)==doc
f.write_text(data,encoding='utf8',newline='\n'); print(hashlib.sha256(f.read_bytes()).hexdigest(),len(changes),len(set(a[0] for a in changes)))
