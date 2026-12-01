import pathlib, re
s = pathlib.Path('c783.mjs').read_text()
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


# ══ c784: 현금 유혹 시간도 판 안에서 큰다 — 0단계 +0초 … 10단계 +2초 (기본 3초 → 5초, 아웃게임 '강한 유혹' 위에 더한다) ══
rep("  const chLureK = (c) =>", "  const chLureT = () => chEuLin('cash_str', 3, 8) + 0.2 * Math.min(10, CHAPTER ? lv('cash') : 0);   /* c784: 판 안 현금 단계마다 +0.2초 (10단계 +2초) */\n  const chLureK = (c) =>")
rep("chEuLin('cash_str', 3, 8) * chLingK() : Math.max(CASH_LIFE", "chLureT() * chLingK() : Math.max(CASH_LIFE")
rep("(c.robot ? 1 : chEuLin('cash_str', 3, 8) * chLingK())", "(c.robot ? 1 : chLureT() * chLingK())")
rep("    cash: (n) => `알아채는 거리 ${(chCashR(n)).toFixed(1)}칸`,   /* c673 */", "    cash: (n) => `알아채는 거리 ${(chCashR(n)).toFixed(1)}칸 · 유혹 ${chEuF(chEuLin('cash_str', 3, 8) + 0.2 * Math.min(10, n))}초`,   /* c784 · c673 */")
subs("    bomb: ['범위', (n) =>", [("cash: ['거리', (n) => `${(chCashR(n)).toFixed(1)}칸`]", "cash: ['거리', (n) => `${(chCashR(n)).toFixed(1)}칸 · ${chEuF(chEuLin('cash_str', 3, 8) + 0.2 * Math.min(10, n))}초`]")])
subs("      cash: ['적들의 정신을 흔듭니다.',", [("(n) => `알아채는 거리 ${chEuF(chCashR(Math.min(10, n)))}칸`", "(n) => `알아채는 거리 ${chEuF(chCashR(Math.min(10, n)))}칸 · 유혹 ${chEuF(chEuLin('cash_str', 3, 8) + 0.2 * Math.min(10, n))}초`")])
pathlib.Path('c784_patch.py').write_text('C784_R = ' + repr(R) + '\n')
print(len(R))
