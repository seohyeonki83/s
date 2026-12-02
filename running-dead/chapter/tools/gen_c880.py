import pathlib, re
s = pathlib.Path('c879.mjs').read_text()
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


# ══ c880: 터렛 (건널목 · 건물 안 · 거점) — 스테이지 1 체력 1500 · 초당 피해 50 (8발 연사 · 0.77초) · 군인 체력 조정은 안 물려받음 ══
rep("/ (t.hp110 ? 1.1 * 1.1 : 1) /* c754: 터렛은 그대로 */ * 3 * 1.05", "/ (t.hp110 ? 1.1 * 1.1 : 1) / (t.so865 ? 0.95 : 1) / (t.so879 ? 600 / 635.618314715161 : 1) /* c880 · c754: 터렛은 군인 체력 조정을 안 물려받음 */ * 3 * 1.05 * 0.8160744632294774 /* c880: 1838.1 → 1500 */", 4)
rep("c.turret ? 1.1 /* c768: 터렛 10% */", "c.turret ? 1.1 * 0.5608785607732548 /* c880: 초당 89 → 50 · c768: 터렛 10% */", 2)
pathlib.Path('c880_patch.py').write_text('C880_R = ' + repr(R) + '\n')
print(len(R))
