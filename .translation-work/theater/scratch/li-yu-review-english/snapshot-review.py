from pathlib import Path
import yaml,json,hashlib,re,sys,collections
H=lambda x: hashlib.sha256(x).hexdigest()
draft=Path('../../drafts/li-yu/xianqing-ouji-zh-ja.yaml')
src=Path('../li-yu/25471-0.txt')
a=draft.read_bytes(); b=src.read_bytes()
d=yaml.safe_load(a); lines=b.decode('utf-8-sig').splitlines()
lo,hi=map(int,sys.argv[1:3]); begin,end=map(int,sys.argv[3:5])
ids=[f's{i:04}' for i in range(lo,hi+1)]
sel=[x for x in d['segments'] if x['id'] in ids]
assert [x['id'] for x in sel]==ids
tidy=lambda s: re.sub(r'\s+','',s)
covered=set()
for x in sel:
    loc=x['source_locations'][0]
    l0,l1=loc['line_start'],loc['line_end']
    assert begin<=l0<=l1<=end, (x['id'],loc)
    pg='\n'.join(lines[l0-1:l1])
    assert tidy(pg)==tidy(x['source_text']), (x['id'], pg, x['source_text'])
    seq=set(range(l0,l1+1)); assert not(covered&seq),(x['id'],covered&seq); covered|=seq
assert not [n for n in range(begin,end+1) if lines[n-1].strip() and n not in covered]
path=Path(f'{ids[0]}-{ids[-1]}-pairs.json')
path.write_bytes((json.dumps(dict(sha256=H(a),source_sha256=H(b),pairs=sel),ensure_ascii=False,indent=2)+'\n').encode())
print(path.resolve(),H(a),H(b),H(path.read_bytes()),len(d['segments']),len(sel),sum(len(x['source_text']) for x in sel),sum(len(x['translation_ja']) for x in sel),dict(collections.Counter(x['kind'] for x in sel)),min(covered),max(covered))