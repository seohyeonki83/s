# c1676: 타입 E 보스전 저격수도 잔당 처리 대상 (타입 A 보스전 군인과 똑같이 tk)
s = open('c1675.mjs').read(); R = []
def rep(o, n):
    global s
    assert s.count(o) == 1, (s.count(o), o[:110]); s = s.replace(o, n); R.append((o, n))
rep("fill(S_), t: 0, first: false, seg: teamSeg() });", "fill(S_), t: 0, first: false, seg: teamSeg(), tk: true /* c1676: 잔당 처리 대상 */ });")
open('c1676_patch.py', 'w').write('C1676_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
