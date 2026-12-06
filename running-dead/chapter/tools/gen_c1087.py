import pathlib, re
s = pathlib.Path('c1086.mjs').read_text()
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

# c1087: 현금 알아채는 거리 = 내 인지거리의 70% (0단계, 처음 얻었을 때) → 150% (10단계), 단계마다 같은 폭으로
rep(line("  const chCashR = (n) => ") + "\n",
    "  const chCashR = (n) => ((me && me.sense) || SIGHT) * (0.7 + 0.8 * Math.max(0, Math.min(10, n)) / 10);   /* c1087: 내 인지거리의 70% (0단계) → 150% (10단계) */   /* c799 · c764 · c713: 예전 6.2 → 20칸 */\n")

pathlib.Path('c1087_patch.py').write_text('C1087_R = ' + repr(R) + '\n')
