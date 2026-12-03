import pathlib, re
s = pathlib.Path('c953.mjs').read_text()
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


rep("  const SG_ARC = Math.PI * 110 / 180;", "  const SG_KB_CS = Math.cos(Math.PI * (110 - 20) / 360);   /* c954: 진압 넉백 부채꼴 90° (공격 110° 그대로) */\n  const SG_ARC = Math.PI * 110 / 180;")
sub("const D = e > R / 1.2 * 2 / 3 /* c925", "const D = e > R / 1.2 * 2 / 3 ", "const D = (ex * ux + ez * uz) / e < SG_KB_CS /* c954 */ || e > R / 1.2 * 2 / 3 ")
pathlib.Path('c954_patch.py').write_text('C954_R = ' + repr(R) + '\n')
print(len(R))
