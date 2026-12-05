import pathlib, re
s = pathlib.Path('c1060.mjs').read_text()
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

# c1061: 자폭 스위치 범위 — 처음 2칸 · 0.3칸씩 · 10단계 5칸
rep("1.7 + (CHAPTER ? 0.28 /* c1060: 10단계 4.5칸 */", "(CHAPTER ? 2 : 1.7) + (CHAPTER ? 0.3 /* c1061: 2칸 · 10단계 5칸 */")
rep("1.7 + 0.28 * Math.min(10, n) + 0.085 * chTrait('bomb')", "2 + 0.3 * Math.min(10, n) + 0.085 * chTrait('bomb')")
rep("1.7 + 0.28 * n + 0.085 * chTrait('bomb')", "2 + 0.3 * n + 0.085 * chTrait('bomb')", 2)

pathlib.Path('c1061_patch.py').write_text('C1061_R = ' + repr(R) + '\n')
print(len(R))
