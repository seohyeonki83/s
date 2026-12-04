import pathlib, re
s = pathlib.Path('c1013.mjs').read_text()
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

# ── 스테이지 1 어려움 서브 미션: 동료 모으기 100 → 80마리 ──
rep("n === 1 && d === 'h' ? 100 : CH_MIS_T[d][1];", "n === 1 && d === 'h' ? 80 /* c1014: 100 → 80 */ : CH_MIS_T[d][1];")

pathlib.Path('c1014_patch.py').write_text('C1014_R = ' + repr(R) + '\n')
print(len(R))
