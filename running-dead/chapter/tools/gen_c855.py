import pathlib, re
s = pathlib.Path('c854.mjs').read_text()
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


# ══ c855: 오작동 확률 10 ~ 30% (카드 · 판 안 요약 · 실제 굴림 모두) ══
rep("`오작동 확률 ${chP(L, 5, 25)}%`", "`오작동 확률 ${chP(L, 10, 30)}%`")
rep("r = mL ? (5 + 20 * (mL - 1) / 9) / 100 : 0;", "r = mL ? (10 + 20 * (mL - 1) / 9) / 100 : 0;   /* c855: 10~30% */")
rep("${Math.round(5 + 20 * (chEu('taser_mal') - 1) / 9)}%", "${Math.round(10 + 20 * (chEu('taser_mal') - 1) / 9)}%")
pathlib.Path('c855_patch.py').write_text('C855_R = ' + repr(R) + '\n')
print(len(R))
