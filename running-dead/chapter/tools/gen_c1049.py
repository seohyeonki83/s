import pathlib, re
s = pathlib.Path('c1048.mjs').read_text()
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

# c1049: 에너지 = 카피바라 고 방식 — 최대 30 · 24분마다 1 (0 → 30 = 12시간) · 최대치에서 시간 회복 멈춤 (보상 · 구매로는 최대치 넘게 가질 수 있다)
rep("CH_EN_MAX = 30, CH_EN_T = 360000, CH_EN_SW = 5;", "CH_EN_MAX = 30, CH_EN_T = 24 * 60000 /* c1049: 24분마다 1 */, CH_EN_SW = 5;")
rep("6분마다 에너지 1 회복", "24분마다 에너지 1 회복")

pathlib.Path('c1049_patch.py').write_text('C1049_R = ' + repr(R) + '\n')
print(len(R))
