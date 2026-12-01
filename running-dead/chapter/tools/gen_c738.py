import pathlib, re
s = pathlib.Path('c737.mjs').read_text()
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


# ══ c738: 강화제 박스 수 3분의 1 늘림 (건물마다 뽑은 수 × 4/3, 소수는 확률로 올림) ══
sub("    for (const B of Bs) { B.bxPlan = []; const f = CH_EB_LM[B.type], n = B.type === 'store' ? Math.floor(Math.random() * 2) : 1 + Math.floor(Math.random() * 2);",
    "n = B.type === 'store' ? Math.floor(Math.random() * 2) : 1 + Math.floor(Math.random() * 2);",
    "n0 = B.type === 'store' ? Math.floor(Math.random() * 2) : 1 + Math.floor(Math.random() * 2), n = Math.floor(n0 * 4 / 3) + (Math.random() < (n0 * 4 / 3) % 1 ? 1 : 0);   /* c738: 3분의 1 더 */")
pathlib.Path('c738_patch.py').write_text('C738_R = ' + repr(R) + '\n')
print(len(R))
