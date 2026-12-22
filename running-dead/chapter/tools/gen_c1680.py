# c1680: 탱크 체력 15% 줄임 · 타입 E 보스전 저격수 2 → 1명
import re
s = open('c1679.mjs').read(); R = []
def rep(o, n):
    global s
    assert s.count(o) == 1, (s.count(o), o[:110]); s = s.replace(o, n); R.append((o, n))
o = re.search(r"CH_BTK = \{.*?\bhp: 2\b", s).group(0); rep(o, o + " * 0.85 /* c1680: 15% 줄임 */")
rep("sn: [50, 15, 2]", "sn: [50, 15, 1 /* c1680: 2 → 1 */]")
open('c1680_patch.py', 'w').write('C1680_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
