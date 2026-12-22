# c1684: 타입 E 중간 보스 — 보통: 불도저 1 / 불도저 1 · 박격포 1 — 어려움: 불도저 1 · 건트럭 2 / 불도저 1 · 박격포 2 (최종 보스 그대로)
s = open('c1683.mjs').read(); R = []
def rep(o, n):
    global s
    assert s.count(o) == 1, (s.count(o), o[:110]); s = s.replace(o, n); R.append((o, n))
rep("wav: { n: [{ d: 1, g: 2 } /* c1663 */, { d: 2, h: 1 }], h: [{ d: 2 }, { d: 2, h: 2 }] }", "wav: { n: [{ d: 1 }, { d: 1, h: 1 }], h: [{ d: 1, g: 2 }, { d: 1, h: 2 }] /* c1684 */ }")
open('c1684_patch.py', 'w').write('C1684_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
