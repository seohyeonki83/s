import pathlib, re
s = pathlib.Path('c748.mjs').read_text()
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


# ══ c749: 동료 감염 속도 4% 빠르게 (무는 시간 ÷ 1.04 · 나는 그대로) ══
sub("    z.biteT = z.biteLen = (z === me ? INFECT / MY_INFECT : INFECT) * biteK()", "(z === me ? 0.9 * 0.95 : 0.94 * 0.9)", "(z === me ? 0.9 * 0.95 : 0.94 * 0.9 / 1.04 /* c749: 동료 4% 빠르게 */)")
pathlib.Path('c749_patch.py').write_text('C749_R = ' + repr(R) + '\n')
print(len(R))
