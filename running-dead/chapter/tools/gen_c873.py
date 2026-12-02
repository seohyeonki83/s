import pathlib, re
s = pathlib.Path('c872.mjs').read_text()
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


# ══ c873: 처음 발견 보정 — 각 4명 · 확률 80 · 60 · 40 · 20% (4명이 바뀌면 끝) ══
rep("const CH_DISC_N = 5, CH_DISC_P = 5, CH_DISC_O = 5;   /* c871: 셋 다 5", "const CH_DISC_N = 4, CH_DISC_P = 4, CH_DISC_O = 4;   /* c873: 셋 다 4 · c871: 셋 다 5")
rep("const CH_DISC_PR = [0.8, 0.7, 0.6, 0.5, 0.4];   /* c872: 80%부터", "const CH_DISC_PR = [0.8, 0.6, 0.4, 0.2];   /* c873: 80 · 60 · 40 · 20 · c872: 80%부터")
pathlib.Path('c873_patch.py').write_text('C873_R = ' + repr(R) + '\n')
print(len(R))
