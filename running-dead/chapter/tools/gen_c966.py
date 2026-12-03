import pathlib, re
s = pathlib.Path('c965.mjs').read_text()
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


sub("if (CHAPTER) { c.r *= 1.3; c.snR = true;", "c.r *= 1.3; c.snR = true;", "c.snR0 = c.r; c.r = 0.83 /* c966: 저격수 콜라이더 반지름 0.83 · c942: 1.3배 */; c.snR = true;")
rep("    if (b.snR) { b.r /= 1.3; b.snR = false; }", "    if (b.snR) { b.r = b.snR0; b.snR = false; }   /* c966 */")
sub("c.r = Math.max(c.r || 0, CH_TUR_EDGE * c.mesh.scale.x * 1.2 /* c821 */);", "* 1.2 /* c821 */)", "* 1.2 /* c821 */ * 1.15 /* c966: 터렛 콜라이더 15% ↑ */)")
pathlib.Path('c966_patch.py').write_text('C966_R = ' + repr(R) + '\n')
print(len(R))
