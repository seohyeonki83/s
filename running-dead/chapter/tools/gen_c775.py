import pathlib, re
s = pathlib.Path('c774.mjs').read_text()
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


# ══ c775: 틀니 — 10단계에 한 번 물 때 30% 회복 · 감염 속도 3배 ══
rep("1 + 0.25 * (1 + lvE('teeth')) : 1) /* c774: 틀니 10단계 25% */", "1 + (1 + lvE('teeth')) / 3 : 1) /* c775: 틀니 10단계 30% */")
rep("1 / (1 + 1 / 6 * (1 + lvE('teeth')) /* c774: 10단계 2배 */)", "1 / (1 + 1 / 3 * (1 + lvE('teeth')) /* c775: 10단계 3배 */)")
rep("`감염 속도 ${Math.round(100 + 100 / 6 * (1 + n))}% · 한 번 물 때 회복 ${chEuF(10 * (1 + 0.25 * (1 + n)))}%`", "`감염 속도 ${Math.round(100 + 100 / 3 * (1 + n))}% · 한 번 물 때 회복 ${chEuF(10 * (1 + (1 + n) / 3))}%`")
rep("`${Math.round(100 + 100 / 6 * (1 + n))}%`]", "`${Math.round(100 + 100 / 3 * (1 + n))}%`]")
rep("`감염 속도 +${Math.round(100 / 6 * (1 + n / 2))}% · 한 번 물 때 회복 ${chEuF(10 * (1 + 0.25 * (1 + n / 2)))}%`", "`감염 속도 +${Math.round(100 / 3 * (1 + n / 2))}% · 한 번 물 때 회복 ${chEuF(10 * (1 + (1 + n / 2) / 3))}%`")
pathlib.Path('c775_patch.py').write_text('C775_R = ' + repr(R) + '\n')
print(len(R))
