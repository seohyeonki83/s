import pathlib, re
s = pathlib.Path('c763.mjs').read_text()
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


# ══ c764: 현금 알아채는 거리 — 최소(0단계) 5.18칸 그대로 · 최대(10단계) 20칸 (사이는 고르게) ══
L = line("  const chCashR = (n) =>")
rep(L, "  const chCashR = (n) => SIGHT * 0.5 * 1.2 * 1.2 + (20 - SIGHT * 0.5 * 1.2 * 1.2) * Math.max(0, Math.min(10, n)) / 10;   /* c764: 최대 20칸 (c713: 최소 5.18칸) */")
pathlib.Path('c764_patch.py').write_text('C764_R = ' + repr(R) + '\n')
print(len(R))
