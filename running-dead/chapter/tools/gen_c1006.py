import pathlib, re
s = pathlib.Path('c1005.mjs').read_text()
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


# 스테이지 강화: 스테이지 1 = 0.90 · 스테이지마다 +17% (0.90 · 1.07 · 1.24 · 1.41)
sub("  const CH_SK = CH_RUN ?", "const CH_SK = CH_RUN ? 0.95 + 0.15 * (CH_STG - 1) : 1;   /* c1005: 스테이지 1은 5% 낮게 · 스테이지마다 +15% (0.95 · 1.10 · 1.25 · 1.40) */",
    "const CH_SK = CH_RUN ? 0.90 + 0.17 * (CH_STG - 1) : 1;   /* c1006: 스테이지 1은 10% 낮게 · 스테이지마다 +17% (0.90 · 1.07 · 1.24 · 1.41) */   /* c1005: 0.95 + 0.15씩 (0.95 · 1.10 · 1.25 · 1.40) */")
pathlib.Path('c1006_patch.py').write_text('C1006_R = ' + repr(R) + '\n')
print(len(R))
