import pathlib, re
s = pathlib.Path('c859.mjs').read_text()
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


# ══ c860: 뽑기 — 일반 99.45 · 고급 0.5 · 전설 0.05 ══
rep("CH_GC_P = [98.9, 1, 0.1, 0, 0] /* c857 · c859: 고급 1 · 전설 0.1 */,", "CH_GC_P = [99.45, 0.5, 0.05, 0, 0] /* c860: 고급 0.5 · 전설 0.05 */,")
pathlib.Path('c860_patch.py').write_text('C860_R = ' + repr(R) + '\n')
print(len(R))
