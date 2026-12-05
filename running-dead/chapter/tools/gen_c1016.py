import pathlib, re
s = pathlib.Path('c1015.mjs').read_text()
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

# ── 건널목 바리케이트(경찰차 포함)는 경계(2단계)까지만 깔린다 — 비상부터는 수비대만 는다 ──
rep("for (const e of (s <= STAR_MAX ? [0, 1] : [])) {", "for (const e of (s <= (CHAPTER ? 2 : STAR_MAX) /* c1016: 바리케이트는 경계까지 */ ? [0, 1] : [])) {")

pathlib.Path('c1016_patch.py').write_text('C1016_R = ' + repr(R) + '\n')
print(len(R))
