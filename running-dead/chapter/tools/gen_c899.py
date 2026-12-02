import pathlib, re
s = pathlib.Path('c898.mjs').read_text()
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


# ══ c899: 샷건 경찰 체력 1.2배 (스테이지 1: 420 → 504) ══
rep("* 420 / 449.9495426249999 /* c895: 샷건 경찰 체력 420 */", "* 420 / 449.9495426249999 /* c895: 샷건 경찰 체력 420 */ * 1.2 /* c899: 504 */")
pathlib.Path('c899_patch.py').write_text('C899_R = ' + repr(R) + '\n')
print(len(R))
