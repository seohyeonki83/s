import pathlib, re
s = pathlib.Path('c974.mjs').read_text()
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

sub("    const [lo, hi] = CH_DISP_N[", "(lo + Math.floor(Math.random() * (hi - lo + 1))) /* c972", "(lo + Math.floor(Math.random() * (hi - lo + 1))) * (CH_DIF === 'n' ? 1.2 : CH_DIF === 'h' ? 1.3 : 1) /* c975: 쉬움 기준 · 보통 1.2배 · 어려움 1.3배 (소수점은 확률로) */ /* c972")
pathlib.Path('c975_patch.py').write_text('C975_R = ' + repr(R) + '\n')
print(len(R))
