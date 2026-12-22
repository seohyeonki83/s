# c1687: 산성 강도 추가 도트 2.5 · 5 · 7.5 · 10 → 5 · 10 · 15 · 20
s = open('c1686.mjs').read(); R = []
def rep(o, n):
    global s
    assert s.count(o) == 1, (s.count(o), o[:110]); s = s.replace(o, n); R.append((o, n))
rep("acidp: 10 /* c1329: 산성 강도 최대 6 → 10 (2.5 · 5 · 7.5 · 10) */", "acidp: 20 /* c1687: 산성 강도 5 · 10 · 15 · 20 */")
open('c1687_patch.py', 'w').write('C1687_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
