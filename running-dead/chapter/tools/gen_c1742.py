# c1742: 자동차 테스트 창고 — 처마 없애기 · 높이 3분의 1 줄이기 (벽 1.9 → 1.27, 지붕 1 → 0.67, 문 1.5 → 1). 낮아진 만큼 창 · 선반은 줄여 그리지 않고 단순하게
import io
S = io.open('c1741.mjs', encoding='utf-8').read(); R = []
def rep(o, n):
    global S
    assert S.count(o) == 1, (S.count(o), o[:110]); S = S.replace(o, n); R.append((o, n))
rep("h: 1.9, rise: 1, over: 0.28, fas: 0.24, door: 2.6, dh: 1.5,", "h: 1.27, rise: 0.67, over: 0, fas: 0.14 /* c1742 */, door: 2.6, dh: 1,")
rep("H.over + 0.16", "H.over + H.fas"); rep("H.rise + 0.16", "H.rise + H.fas")
rep("r(0, 0, D, 0.3, mix('trim', k));", "r(0, 0, D, 0.2, mix('trim', k));")
W = lambda k, g: "{ r(D / 2 + u - 0.55, 1.02, 1.1, 0.5, mix('trim', %s)); r(D / 2 + u - 0.47, 1.1, 0.94, 0.34, mix('glass', %s)); r(D / 2 + u - 0.03, 1.1, 0.06, 0.34, mix('trim', %s)); }" % (k, g, k)
for k, g in (('k', 'k'), ('ki', '1')): rep(W(k, g), W(k, g).replace('1.02, 1.1, 0.5', '0.56, 1.1, 0.46').replace('u - 0.47, 1.1, 0.94, 0.34', 'u - 0.47, 0.64, 0.94, 0.3').replace('u - 0.03, 1.1, 0.06, 0.34', 'u - 0.03, 0.64, 0.06, 0.3'))
rep("for (const y of [0.55, 1.2]) r(0.7, y,", "for (const y of [0.6]) r(0.7, y,")
rep("r(x, 0, 0.08, 1.5, mix('trim', ki));", "r(x, 0, 0.08, 1, mix('trim', ki));")
a = S.index("[1.2, 0.63, 0.55]"); b = S.index("[3.9, 1.28, 0.5]", a) + len("[3.9, 1.28, 0.5]")
rep(S[a:b], "[1.2, 0.68, 0.5], [3.05, 0.68, 0.42], [3.7, 0.68, 0.5]")
rep("crate(r, w - 0.29, 0.14, 0.58, k);", "crate(r, w - 0.22, 0.12, 0.44, k);")
io.open('c1742_patch.py', 'w', encoding='utf-8').write('C1742_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
