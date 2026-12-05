import pathlib, re
s = pathlib.Path('c1025.mjs').read_text()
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

# ── c1026: 진압 로봇 체력 15% ↑ ──
rep("c.sg = true; c.hp = c.maxHp = c.maxHp * CH_SG_HPK * 1.15 /* c965: 15% ↑ */", "c.sg = true; c.hp = c.maxHp = c.maxHp * CH_SG_HPK * 1.15 /* c965: 15% ↑ */ * 1.15 /* c1026: 15% ↑ */")

pathlib.Path('c1026_patch.py').write_text('C1026_R = ' + repr(R) + '\n')
print(len(R))
