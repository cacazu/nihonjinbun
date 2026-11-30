from pathlib import Path
import hashlib
import json
import re
import sys

D = Path(__file__).resolve().parent
OCR = Path(r'[local-path]')
assert hashlib.sha1(OCR.read_bytes()).hexdigest() == '9c1098c9d107b22caf8ae92463e82b1d6b49b9b5'
L = OCR.read_text(encoding='utf-8').splitlines()
files = sys.argv[1:]
for file in files:
    f = D / file
    records = json.loads(f.read_text(encoding='utf-8-sig'))
    out = []
    prev = 0
    for r in records:
        x = r.get('de')
        if x is None:
            a, b = r['l']
            assert b >= a and (a > prev or r.get('k') == 'note_body')
            prev = max(prev, b)
            ll = [' '.join(L[i-1].split()) for i in range(a, b+1) if i not in r.get('drop', [])]
            ll = [s for s in ll if s and not re.fullmatch(r'\d{1,3}', s)]
            x = ''
            for s in ll:
                if not x:
                    x = s
                elif x.endswith('-') and not s.startswith(('und ', 'oder ')):
                    x = x[:-1] + s
                else:
                    x += ' ' + s
            x = x.replace('"', '“')
            for old, new in r.get('fix', []):
                assert x.count(old) == 1, (r['id'], old, x)
                x = x.replace(old, new, 1)
        p, q = r['p']
        out.append([r['id'], r.get('k', 'paragraph'), p, q, x, r['ja']])
    o = f.with_name(f.name.replace('.ranges.json', '.json'))
    assert o != f
    o.write_text(json.dumps(out, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    for r in out:
        print(r[0], r[2:4], r[4])
