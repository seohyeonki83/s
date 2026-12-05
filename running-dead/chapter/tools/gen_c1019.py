import pathlib, re
s = pathlib.Path('c1018.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b) if n == 1 else (a, b, n))
def line(anchor):
    assert s.count(anchor) == 1, (anchor[:90], s.count(anchor))
    i = s.index(anchor); a = s.rfind('\n', 0, i) + 1; b = s.find('\n', i); return s[a:b]
def subs(anchor, pairs):
    L = line(anchor); N = L
    for x, y in pairs:
        assert N.count(x) == 1, (anchor[:60], x[:80], N.count(x)); N = N.replace(x, y)
    rep(L, N)
def sub(anchor, x, y): subs(anchor, [(x, y)])

# ── 분노 흡혈 설명: '인간과 기계를' → '적을' ──
rep("분노 중에 인간과 기계를 때리면 체력을 회복합니다.", "분노 중에 적을 때리면 체력을 회복합니다.")

pathlib.Path('c1019_patch.py').write_text('C1019_R = ' + repr(R) + '\n')
print(len(R))
