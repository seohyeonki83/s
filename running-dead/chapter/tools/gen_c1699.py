# c1699: 장갑차 체력 10% 더 낮추기 (탱크는 그대로)
import io
S = io.open('c1698.mjs', encoding='utf-8').read(); R = []
def rep(o, n):
    global S
    assert S.count(o) == 1, (S.count(o), o[:110]); S = S.replace(o, n); R.append((o, n))
rep("0.9 * 0.9 /* c1698: 10% 더 ↓ */)", "0.9 * 0.9 /* c1698: 10% 더 ↓ */ * 0.9 /* c1699: 10% 더 ↓ */)")
io.open('c1699_patch.py', 'w', encoding='utf-8').write('C1699_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
