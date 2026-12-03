import pathlib, re
s = pathlib.Path('c967.mjs').read_text()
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


rep("    const rvx = car.vx - b.vel.x, rvz = car.vz - b.vel.y, rn = rvx * nX + rvz * nZ, vn = Math.max(0, rn);",
    "    const cvn = Math.max(0, vcn), bvn = Math.max(0, -(b.vel.x * nX + b.vel.y * nZ)), vn = cvn < CH_VN_MIN ? 0 : cvn + Math.min(bvn, cvn), rvx = car.vx, rvz = car.vz, rn = vcn;   /* c968: 세기는 차가 밀고 드는 빠르기로만 — 몸이 달려든 몫은 차 빠르기까지만 더한다 (서 있다시피 한 차에 달려들면 튕기던 것) */")
pathlib.Path('c968_patch.py').write_text('C968_R = ' + repr(R) + '\n')
print(len(R))
