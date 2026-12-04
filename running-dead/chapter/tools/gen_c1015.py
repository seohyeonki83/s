import pathlib, re
s = pathlib.Path('c1014.mjs').read_text()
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

# ── 스테이지마다 난이도 상승 없음 — 타입별로 나열만 (모두 0.90) ──
rep("const CH_SK = CH_RUN ? 0.90 + 0.17 * (CH_STG - 1) : 1;", "const CH_SK = CH_RUN ? 0.90 /* c1015: 스테이지 상승 없음 — 타입(A · B · …)을 같은 조건에서 맞춘다 */ : 1;")
# ── 만든 타입(스테이지 1 = A · 2 = B)은 튜토리얼만 깨면 쉬움 · 보통 · 어려움 모두 바로 ──
rep("const chUnlocked = (st, d) => (st === 1 ||", "const chUnlocked = (st, d) => st <= 2 /* c1015: 만든 타입은 바로 */ || (st === 1 ||")

pathlib.Path('c1015_patch.py').write_text('C1015_R = ' + repr(R) + '\n')
print(len(R))
