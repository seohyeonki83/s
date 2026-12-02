import pathlib, re
s = pathlib.Path('c885.mjs').read_text()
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


# ══ c886: 특공대 사각 로봇 — 1번째 1 · 2번째 1 (2 → 1) · 3번째 2 (3 → 2) ══
rep("P[0][1].push('robot'); if (i === 1 || i === 2) for (let k = 0; k < i; k++) P[0][1].push('robot');   /* c804: 2번째 +1 · 3번째 +2 */",
    "P[0][1].push('robot'); if (i === 2) P[0][1].push('robot');   /* c886: 1 · 1 · 2 — c804: 1 · 2 · 3 */")
pathlib.Path('c886_patch.py').write_text('C886_R = ' + repr(R) + '\n')
print(len(R))
