import pathlib, re
s = pathlib.Path('c736.mjs').read_text()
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


# ══ c737: 군부대 안 — 군인 2 · 사각 로봇 1 · 터렛 1 (모두 고정) ══
rep("    army: [['robot', 1, 1],   /* c505: 저격수 → 사각 로봇 */ ['soldier', 2, 4]],", "    army: [['soldier', 2, 2]],   /* c737: 군인 2 고정 · 사각 로봇 1 · 터렛 1은 아래 고정 (c505의 배치표 로봇 1은 뺐다) */")
pathlib.Path('c737_patch.py').write_text('C737_R = ' + repr(R) + '\n')
print(len(R))
