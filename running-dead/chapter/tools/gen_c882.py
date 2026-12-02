import pathlib, re
s = pathlib.Path('c881.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b) if n == 1 else (a, b, n))
def line(anchor):                              # 그 글이 든 줄 전체 (한 줄뿐이어야 한다)
    assert s.count(anchor) == 1, (anchor[:90], s.count(anchor))
    i = s.index(anchor); a = s.rfind('\n', 0, i) + 1; b = s.find('\n', i); return s[a:b]
def subs(anchor, pairs):
    L = line(anchor); N = L
    for x, y in pairs:
        assert N.count(x) == 1, (anchor[:60], x[:80], N.count(x)); N = N.replace(x, y)
    rep(L, N)
def sub(anchor, x, y): subs(anchor, [(x, y)])
def cut(a, z):
    assert s.count(a) == 1 and s.count(z) == 1, (a[:60], s.count(a), z[:60], s.count(z))
    i = s.index(a); j = s.index(z); assert i < j; return s[i:j]


# ══ c882: 터렛 — 스테이지 1 체력 1500 → 1300 · 초당 피해 50 → 30 ══
rep("* 3 * 1.05 * 0.8160744632294774 /* c880: 1838.1 → 1500 */", "* 3 * 1.05 * 0.8160744632294774 * 1300 / 1500 /* c882: 1300 · c880: 1838.1 → 1500 */", 4)
rep("c.turret ? 1.1 * 0.5608785607732548 /* c880: 초당 89 → 50 · c768: 터렛 10% */", "c.turret ? 1.1 * 0.5608785607732548 * 30 / 50 /* c882: 초당 30 · c880: 89 → 50 · c768: 터렛 10% */", 2)
pathlib.Path('c882_patch.py').write_text('C882_R = ' + repr(R) + '\n')
print(len(R))
