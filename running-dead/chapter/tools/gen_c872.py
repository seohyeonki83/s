import pathlib, re
s = pathlib.Path('c871.mjs').read_text()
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


# ══ c872: 처음 발견 보정 확률 80 · 70 · 60 · 50 · 40% (각 5명이 바뀌면 끝) ══
rep("const CH_DISC_PR = [0.9, 0.8, 0.7, 0.6, 0.5];   /* c871: 한 번 바뀔 때마다 10%씩 낮아진다 */", "const CH_DISC_PR = [0.8, 0.7, 0.6, 0.5, 0.4];   /* c872: 80%부터 · c871: 90%부터 — 한 번 바뀔 때마다 10%씩 낮아진다 */")
pathlib.Path('c872_patch.py').write_text('C872_R = ' + repr(R) + '\n')
print(len(R))
