import pathlib, re
s = pathlib.Path('c853.mjs').read_text()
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


# ══ c854: 방전 범위 표시 — "내 공격 거리의 70%" 대신 칸 (1단계 = 1칸 · 같은 비율로 넓어져 10단계 = 3칸) · 실제 범위는 그대로 ══
rep("v: (L) => L ? `범위 = 내 공격 거리의 ${Math.round(70 * (1 + 2 * (L - 1) / 9))}%` : '방전 없음' }",
    "v: (L) => L ? `범위 ${chEuF(1 + 2 * (L - 1) / 9)}칸` : '방전 없음' }")
pathlib.Path('c854_patch.py').write_text('C854_R = ' + repr(R) + '\n')
print(len(R))
