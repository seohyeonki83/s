# c1686: 산성 도트 기본 — 산성 폭발 1 → 3 · 산성 자폭 4 → 10
s = open('c1685.mjs').read(); R = []
def rep(o, n):
    global s
    assert s.count(o) == 1, (s.count(o), o[:110]); s = s.replace(o, n); R.append((o, n))
rep("const CH_GOO_DOT = 4;", "const CH_GOO_DOT = 10;   /* c1686: 4 → 10 */")
rep("const CH_ACID_DOT = 1;", "const CH_ACID_DOT = 3;   /* c1686: 1 → 3 */")
open('c1686_patch.py', 'w').write('C1686_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
