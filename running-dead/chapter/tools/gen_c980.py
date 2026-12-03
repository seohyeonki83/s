import pathlib, re
s = pathlib.Path('c979.mjs').read_text()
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

a = "    { const f = puffA(c.foot.x + ux * RADIUS, 0, c.foot.z + uz * RADIUS, 0xfff23a, 1.4, 1.6, 0.09, 0, 0, 0, 0.8);"
assert s.count(a) == 1
rep(a, "    let gpx = c.foot.x + ux * RADIUS, gpz = c.foot.z + uz * RADIUS;   /* c980: 이펙트는 총구 살짝 뒤(나팔 시작)에서 */\n    if (c.aimGun) { c.aimGun.updateMatrixWorld(true); const v = c.aimGun.localToWorld(new THREE.Vector3(0.77, 0, 0)); gpx = v.x; gpz = v.z; }\n    { const f = puffA(gpx, 0, gpz, 0xfff23a, 1.4, 1.6, 0.09, 0, 0, 0, 0.8);")
sub("      const a0 = Math.atan2(uz, ux), mx = c.foot.x + ux * 0.55, mz = c.foot.z + uz * 0.55;", "mx = c.foot.x + ux * 0.55, mz = c.foot.z + uz * 0.55;", "mx = gpx, mz = gpz;   /* c980: 총구 */")
sub("      for (let k = -2; k <= 2; k++) { const a = a0 + k * 0.21 * 4 / 3 /* c801 */, d = 0.75 + (2 - Math.abs(k)) * 0.2;", "d = 0.75 + (2 - Math.abs(k)) * 0.2;", "d = 0.2 + (2 - Math.abs(k)) * 0.2 /* c980: 총구에서 바로 */;")
sub("      chFanAdd(c.foot.x, c.foot.z, a0, R / 2", "chFanAdd(c.foot.x, c.foot.z,", "chFanAdd(gpx, gpz /* c980: 총구에서 */,")
pathlib.Path('c980_patch.py').write_text('C980_R = ' + repr(R) + '\n')
print(len(R))
