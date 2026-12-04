import pathlib, re
s = pathlib.Path('c998.mjs').read_text()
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


# 성장 화면: 설명은 위 · 특성 목록은 강화 버튼 바로 위 (빈 곳은 설명과 목록 사이)
L = line('#outg .gs .tr2{display:contents}')
rep(L, L + '\n/* c999: 특성 목록도 아래 정렬 — 빈 곳은 설명 아래로 */\n#outg .gs .tr2 .tl{margin-top:auto;margin-bottom:0}#outg .gs .tr2 .up{margin-top:8px}')
pathlib.Path('c999_patch.py').write_text('C999_R = ' + repr(R) + '\n')
print(len(R))
