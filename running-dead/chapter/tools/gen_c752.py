import pathlib, re
s = pathlib.Path('c751.mjs').read_text()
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


# ══ c752: 불도저 체력 = 6000 (스테이지 1 기준 · 7682 → 6000) ══
rep("car.hpK *= 0.8 * 0.8 * 0.75 * 0.85 * 1.05 * 0.9 * 0.8   /* c751: 20% 더 · c711: 10% 깎음 */", "car.hpK *= 0.8 * 0.8 * 0.75 * 0.85 * 1.05 * 0.9 * 0.8 * (6000 / 7682.125)   /* c752: 체력 6000 · c751: 20% 더 · c711: 10% 깎음 */")
pathlib.Path('c752_patch.py').write_text('C752_R = ' + repr(R) + '\n')
print(len(R))
