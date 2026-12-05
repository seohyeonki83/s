import pathlib, re
s = pathlib.Path('c1061.mjs').read_text()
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

# c1062: 자폭 스위치 — 판 안 강화마다 쿨타임 2% ↓ (10단계 20%)
rep("k === 'bomb' ? 40 * 1.15 * 1.1 * 0.75", "k === 'bomb' ? 40 * 1.15 * 1.1 * 0.75 * (CHAPTER ? 1 - 0.02 * Math.min(10, lv('bomb')) : 1) /* c1062: 10단계 20% ↓ */")
rep("bomb: (n) => `터지는 범위 ${chEuF(2 + 0.3 * n + 0.085 * chTrait('bomb'))}칸`,", "bomb: (n) => `터지는 범위 ${chEuF(2 + 0.3 * n + 0.085 * chTrait('bomb'))}칸${n ? ` · 쿨타임 -${2 * Math.min(10, n)}%` : ''}`,")
rep("(n) => `폭발 범위 ${chEuF(2 + 0.3 * Math.min(10, n) + 0.085 * chTrait('bomb'))}칸`]", "(n) => `폭발 범위 ${chEuF(2 + 0.3 * Math.min(10, n) + 0.085 * chTrait('bomb'))}칸${n ? ` · 쿨타임 -${2 * Math.min(10, n)}%` : ''}`]")

pathlib.Path('c1062_patch.py').write_text('C1062_R = ' + repr(R) + '\n')
print(len(R))
