import pathlib, re
s = pathlib.Path('c1037.mjs').read_text()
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

rep("const CH_GEM_CLR = { e: 50, n: 50, h: 50 } /* c1032: 첫 클리어 보석 모두 50 */", "const CH_GEM_CLR = { e: 30, n: 40, h: 50 } /* c1038: 첫 클리어 보석 30 · 40 · 50 */")

pathlib.Path('c1038_patch.py').write_text('C1038_R = ' + repr(R) + '\n')
print(len(R))
