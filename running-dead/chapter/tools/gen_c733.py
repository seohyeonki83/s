import pathlib, re
s = pathlib.Path('c732.mjs').read_text()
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


# ══ c733: 강화제 자석 거리 2배 (장비 · 유전자 · 하트는 그대로) ══
sub("if (!p.mag && d <= CH_MAG_R * (p.snip ? 2 : 1) *", "CH_MAG_R * (p.snip ? 2 : 1) *", "CH_MAG_R * (p.snip || p.kind === 'enh' ? 2 : 1) /* c733: 강화제 2배 */ *")
pathlib.Path('c733_patch.py').write_text('C733_R = ' + repr(R) + '\n')
print(len(R))
