import pathlib, re
s = pathlib.Path('c845.mjs').read_text()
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

# ══ c846: 튜토리얼 마지막 복도(주차장 바로 앞, 금고 있는 곳) 폭 1.3배 (2.4 → 3.12) · 끝 문 · 주차장 입구도 1.3배 (2.2 → 2.86) ══
subs("local: 918,", [("{ x: mx0 + MW + 8 + 1.2, z: ze + CW / 2 - 6, w: 2.4,", "{ x: mx0 + MW + 8 + 1.56, z: ze + CW / 2 - 6, w: 2.4 * 1.3 /* c846 */,"), ("lw: { n: 2.2 }", "lw: { n: 2.2 * 1.3 }")])
sub("const X9 = mx0 + MW + 8 + 1.2,", "const X9 = mx0 + MW + 8 + 1.2,", "const X9 = mx0 + MW + 8 + 1.56 /* c846 */,")
sub("local: 941,", "ow: { s: 2.2, n: RW }", "ow: { s: 2.2 * 1.3, n: RW }")
pathlib.Path('c846_patch.py').write_text('C846_R = ' + repr(R) + '\n')
print(len(R))
