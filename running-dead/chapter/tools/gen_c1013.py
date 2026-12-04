import pathlib, re
s = pathlib.Path('c1012.mjs').read_text()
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

# ── 스테이지 1 어려움 서브 미션: 보물상자 12 → 15개 ──
rep("n === 1 && d === 'h' ? 12 : 0,", "n === 1 && d === 'h' ? 15 /* c1013: 12 → 15 */ : 0,")

pathlib.Path('c1013_patch.py').write_text('C1013_R = ' + repr(R) + '\n')
print(len(R))
