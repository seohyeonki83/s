import pathlib, re
s = pathlib.Path('c1028.mjs').read_text()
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

# ── c1029: 가속 바이러스(장비) 아이콘 = 주황 — 분노 바이러스(빨강)와 구분 ──
L0 = line("  IC.rage = svgI('<circle cx=\"12\" cy=\"12\" r=\"6\" fill=\"#d8342c\"/>")
L1 = L0.replace('#d8342c', '#ff8a1f').replace('#ffd9d4', '#fff0d6')
assert L1 != L0
rep(L0, L1 + '   /* c1029: 주황 (분노 바이러스와 구분) */')

pathlib.Path('c1029_patch.py').write_text('C1029_R = ' + repr(R) + '\n')
print(len(R))
