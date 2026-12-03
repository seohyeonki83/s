import pathlib, re
s = pathlib.Path('c918.mjs').read_text()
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


# ══ c919: 판 안 무기 설명(돋보기 · 획득창)에서 '강화제 효과' 줄 없앰 ══
rep("    return t ? `<br><span style=\"color:#7fdca6\">강화제 효과: ${t}</span>` : ''; };", "    return '';   /* c919: 강화제 효과 줄 없앰 */ };")
pathlib.Path('c919_patch.py').write_text('C919_R = ' + repr(R) + '\n')
print(len(R))
