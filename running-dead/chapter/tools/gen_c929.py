import pathlib, re
s = pathlib.Path('c928.mjs').read_text()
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

ZK = "(z.kind === 'me' || z.kind === 'ally')"
# chBloodHit: 좀비면 녹색 (t 안 주면 좀비로 본다)
subs("  function chBloodHit(hx, hz, ang, m) {", [("function chBloodHit(hx, hz, ang, m) {", "function chBloodHit(hx, hz, ang, m, t) {   /* c929: 좀비 피 = 녹색 */ const G = !t || t.kind === 'me' || t.kind === 'ally';")])
sub("const a = ang + rand(-1.1, 1.1), sp = rand(1.5, 3.5) * pk;", "i % 3 ? 0xd91e1e : 0xff4a3a", "(G ? (i % 3 ? 0x3fae2a : 0x7fe04a) : (i % 3 ? 0xd91e1e : 0xff4a3a))")
sub("chBloodHit(hx, hz, Math.atan2(uz, ux), c.sniper ? 2", "(c.soldier || c.robot || c.turret || c.gtCar) ? 0.5 : 1);", "(c.soldier || c.robot || c.turret || c.gtCar) ? 0.5 : 1, z);")
sub("chBloodHit(hx, hz, Math.atan2(nz, nx), 0.5); }", "Math.atan2(nz, nx), 0.5)", "Math.atan2(nz, nx), 0.5, t)")
# bloodBurst: 색 선택 (g = 좀비 녹색)
sub("  function bloodBurst(x, z, n, sp0, sp1) {", "bloodBurst(x, z, n, sp0, sp1) {", "bloodBurst(x, z, n, sp0, sp1, g) {   /* c929: g = 좀비 녹색 */")
sub("const f = puff(x, 0.6, z, i % 3 ? 0xd91e1e : 0xff4a3a, rand(0.24, 0.44)", "i % 3 ? 0xd91e1e : 0xff4a3a", "(g ? (i % 3 ? 0x3fae2a : 0x7fe04a) : (i % 3 ? 0xd91e1e : 0xff4a3a))")
sub("if (z.hp <= 0) { bloodBurst(z.foot.x, z.foot.z, 30, 2, 5);", "{ bloodBurst(z.foot.x, z.foot.z, 30, 2, 5); bloodBurst(z.foot.x, z.foot.z, 14, 0.5, 1.5); return; }", "{ const g = " + ZK + "; bloodBurst(z.foot.x, z.foot.z, 30, 2, 5, g); bloodBurst(z.foot.x, z.foot.z, 14, 0.5, 1.5, g); return; }   /* c929 */")
# 저격 연출 피 안개 · 뭉치
sub("rand(-0.25, 0.25), 0.7, z.foot.z + rand(-0.25, 0.25), i ? 0xa8101a : 0xd01c24", "i ? 0xa8101a : 0xd01c24", "(" + ZK + " ? (i ? 0x2a7a1a : 0x3c9e24) : (i ? 0xa8101a : 0xd01c24))")
sub("const f = puff(z.foot.x, 0.6, z.foot.z, i % 2 ? 0xb5121b : 0xd91e1e", "i % 2 ? 0xb5121b : 0xd91e1e", "(" + ZK + " ? (i % 2 ? 0x2f8f1f : 0x3fae2a) : (i % 2 ? 0xb5121b : 0xd91e1e))")
pathlib.Path('c929_patch.py').write_text('C929_R = ' + repr(R) + '\n')
print(len(R))
