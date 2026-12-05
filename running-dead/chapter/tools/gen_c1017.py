import pathlib, re
s = pathlib.Path('c1016.mjs').read_text()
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

# ── 건널목 수상함(1단계) 수비대에 진압 로봇 1대 ──
rep("const add = s === 1 ? { police: 2 } :", "const add = s === 1 ? (CHAPTER ? { police: 2, sg: 1 } /* c1017: 수상함 — 진압 로봇 1 */ : { police: 2 }) :")

pathlib.Path('c1017_patch.py').write_text('C1017_R = ' + repr(R) + '\n')
print(len(R))
