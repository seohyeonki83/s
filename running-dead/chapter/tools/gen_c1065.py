import pathlib, re
s = pathlib.Path('c1064.mjs').read_text()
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

# c1065: 단락 열기 — 진압 로봇은 100%에 10명 중 5명 (출동 속도는 1.7배 그대로)
rep("const f = n ? d / n : 0; return (chHeatC = f < 0.7 ? 1 : 1 + 0.7 * Math.min(1, (f - 0.7) / 0.3)); }",
    "const f = n ? d / n : 0; chHeatT = f < 0.7 ? 0 : Math.min(1, (f - 0.7) / 0.3); return (chHeatC = 1 + 0.7 * chHeatT); }")
rep("  let chHeatC = 1, chHeatAt = -9;", "  let chHeatC = 1, chHeatAt = -9, chHeatT = 0;   /* c1065: 0 (70% 미만) ~ 1 (100%) */")
rep("(chPolN += 0.2 * chZoneHeat() /* c1063: 단락 열기 */", "(chPolN += (chZoneHeat(), 0.2 + 0.3 * chHeatT) /* c1065: 단락 열기 — 10명 중 2 → 5 */")

pathlib.Path('c1065_patch.py').write_text('C1065_R = ' + repr(R) + '\n')
print(len(R))
