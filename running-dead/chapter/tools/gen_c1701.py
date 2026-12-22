# c1701: 탱크 체력 15% 낮추기 (장갑차 · 불도저는 그대로)
import io
S = io.open('c1700.mjs', encoding='utf-8').read(); R = []
def rep(o, n):
    global S
    assert S.count(o) == 1, (S.count(o), o[:110]); S = S.replace(o, n); R.append((o, n))
rep("* 0.95 /* c1682: 5% 더 */, rate:", "* 0.95 /* c1682: 5% 더 */ * 0.85 /* c1701: 15% 더 */, rate:")
io.open('c1701_patch.py', 'w', encoding='utf-8').write('C1701_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
