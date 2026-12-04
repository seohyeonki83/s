import pathlib, re
s = pathlib.Path('c1011.mjs').read_text()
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

# ── c1010의 5% 하향 취소 (0.90 · 1.07 · 1.24 · 1.41) ──
rep("const CH_SK = CH_RUN ? 0.85 + 0.17 * (CH_STG - 1) : 1;   /* c1010: 5% 더 낮게 (0.85 · 1.02 · 1.19 · 1.36) */",
    "const CH_SK = CH_RUN ? 0.90 + 0.17 * (CH_STG - 1) : 1;   /* c1012: c1010의 5% 하향 취소 (0.90 · 1.07 · 1.24 · 1.41) */")

pathlib.Path('c1012_patch.py').write_text('C1012_R = ' + repr(R) + '\n')
print(len(R))
