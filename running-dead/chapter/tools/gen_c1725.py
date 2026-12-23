# c1725: 장갑차 HP 15% 낮춤 (탱크 · 불도저 · 건트럭은 그대로)
import io
S = io.open('c1724.mjs', encoding='utf-8').read(); R = []
def rep(o, n):
    global S
    assert S.count(o) == 1, (S.count(o), o[:110]); S = S.replace(o, n); R.append((o, n))
rep("* 0.9 /* c1700: 10% 더 ↓ */)", "* 0.9 /* c1700: 10% 더 ↓ */ * 0.85 /* c1725: 15% 더 ↓ */)")
io.open('c1725_patch.py', 'w', encoding='utf-8').write('C1725_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
