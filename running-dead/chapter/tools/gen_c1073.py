import pathlib, re
s = pathlib.Path('c1072.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b) if n == 1 else (a, b, n))
def line(anchor):
    assert s.count(anchor) == 1, (anchor[:90], s.count(anchor))
    i = s.index(anchor); a = s.rfind('\n', 0, i) + 1; b = s.find('\n', i); return s[a:b]
def subs(anchor, pairs):
    L = line(anchor); N = L
    for x, y in pairs:
        assert N.count(x) == 1, (anchor[:60], x[:80], N.count(x)); N = N.replace(x, y)
    rep(L, N)
def sub(anchor, x, y): subs(anchor, [(x, y)])

# c1073: 에너지 — 탕탕특공대 기준 (최대 60 · 12분마다 1 · 한 판 5)
rep("const CH_EN_MAX = 30, CH_EN_T = 24 * 60000 /* c1049: 24분마다 1 */,", "const CH_EN_MAX = 60 /* c1073: 30 → 60 */, CH_EN_T = 12 * 60000 /* c1073: 12분마다 1 (c1049: 24분) */,")

pathlib.Path('c1073_patch.py').write_text('C1073_R = ' + repr(R) + '\n')
print(len(R))
