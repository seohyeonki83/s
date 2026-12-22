# c1677: 타입 E 두 번째 불도저 군단 (195초) — 박격포 2 → 1
import re
s = open('c1676.mjs').read(); R = []
def rep(o, n):
    global s
    assert s.count(o) == 1, (s.count(o), o[:110]); s = s.replace(o, n); R.append((o, n))
m = re.search(r"wav: \[.*?\{ ?d: ?2, ?h: ?2 ?\}", s); o = m.group(0); i = o.rindex('2')
rep(o, o[:i] + '1' + o[i+1:])
open('c1677_patch.py', 'w').write('C1677_R = ' + repr(R) + '\n'); print('GEN_OK', R)
