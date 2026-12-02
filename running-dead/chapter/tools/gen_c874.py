import pathlib, re
s = pathlib.Path('c873.mjs').read_text()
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


# ══ c874: 처음 발견 보정 — 주황만 2명 (80 · 60%) · 빨강 · 경찰은 4명 그대로 ══
rep("const CH_DISC_N = 4, CH_DISC_P = 4, CH_DISC_O = 4;   /* c873: 셋 다 4", "const CH_DISC_N = 4, CH_DISC_P = 4, CH_DISC_O = 2;   /* c874: 주황 2 · c873: 셋 다 4")
pathlib.Path('c874_patch.py').write_text('C874_R = ' + repr(R) + '\n')
print(len(R))
