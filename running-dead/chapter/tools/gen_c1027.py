import pathlib, re
s = pathlib.Path('c1026.mjs').read_text()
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

# ── c1027: 기본 난이도 3% 더 ↑ ──
rep("const CH_SK = CH_RUN ? 0.90 * 1.03 /* c1025: 3% ↑ */", "const CH_SK = CH_RUN ? 0.90 * 1.03 /* c1025: 3% ↑ */ * 1.03 /* c1027: 3% 더 */")

pathlib.Path('c1027_patch.py').write_text('C1027_R = ' + repr(R) + '\n')
print(len(R))
