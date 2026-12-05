import pathlib, re
s = pathlib.Path('c1024.mjs').read_text()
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

# ── c1025: 분노 지속 = 처음 5초 · 강화마다 0.5초 (10단계 10초) ──
rep("const chFuryDur = () => 3 + chEu('fury_dur');", "const chFuryDur = () => 5 + 0.5 * chEu('fury_dur');   /* c1025: 5초 · 0.5초씩 */")
rep("v: (L) => `지속 ${3 + L}초` },", "v: (L) => `지속 ${chEuF(5 + 0.5 * L)}초` },   /* c1025 */")
# ── 기본 난이도 3% ↑ ──
rep("const CH_SK = CH_RUN ? 0.90 /* c1015:", "const CH_SK = CH_RUN ? 0.90 * 1.03 /* c1025: 3% ↑ */ /* c1015:")
# ── 진압 로봇 공격력 20% ↑ ──
rep("* 1.05 /* c982: 5% ↑ */ / (CH_EMUL * CH_E7);", "* 1.05 /* c982: 5% ↑ */ * 1.2 /* c1025: 진압 로봇 20% ↑ */ / (CH_EMUL * CH_E7);")

pathlib.Path('c1025_patch.py').write_text('C1025_R = ' + repr(R) + '\n')
print(len(R))
