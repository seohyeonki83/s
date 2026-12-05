import pathlib, re
s = pathlib.Path('c1035.mjs').read_text()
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

rep("obst(LX - 1.5, R1 - 4.6); obst(LX + 1.8, R1 - 4.6); obst(LX + 1.8, R1 - 9.8);",
    "obst(LX - 1.5, R1 - 4.6); obst(LX + 1.8, R1 - 4.6);   /* c1036: 철문 쪽 바리케이트 하나 더 뺌 (3 → 2) */")

pathlib.Path('c1036_patch.py').write_text('C1036_R = ' + repr(R) + '\n')
print(len(R))
