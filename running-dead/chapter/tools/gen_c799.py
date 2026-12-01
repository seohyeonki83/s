import pathlib, re
s = pathlib.Path('c798.mjs').read_text()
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

# ══ c799: 현금 알아채는 거리 — 시작 1.2배 (5.18 → 6.22) · 끝 20 그대로 · 사이는 10등분 ══
rep("const chCashR = (n) => SIGHT * 0.5 * 1.2 * 1.2 + (20 - SIGHT * 0.5 * 1.2 * 1.2) * Math.max(0, Math.min(10, n)) / 10;", "const chCashR = (n) => SIGHT * 0.5 * 1.2 * 1.2 * 1.2 + (20 - SIGHT * 0.5 * 1.2 * 1.2 * 1.2) * Math.max(0, Math.min(10, n)) / 10;   /* c799: 시작 1.2배 */")
pathlib.Path('c799_patch.py').write_text('C799_R = ' + repr(R) + '\n')
print(len(R))
