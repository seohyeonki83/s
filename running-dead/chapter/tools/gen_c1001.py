import pathlib, re
s = pathlib.Path('c1000.mjs').read_text()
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


# 특성 설명 칸: 글 길이에 맞추지 않고 위 제목부터 특성 목록 바로 위까지 남는 곳을 다 차지
L = line('#outg .gs .tr2 .tl{margin-top:auto;margin-bottom:0}')
rep(L, L + '\n/* c1001: 설명 칸이 남는 높이를 다 차지 */\n#outg .gs .tr2 .ds2{flex:1 1 auto;margin-bottom:6px}#outg .gs .tr2 .tl{margin-top:0}')
pathlib.Path('c1001_patch.py').write_text('C1001_R = ' + repr(R) + '\n')
print(len(R))
