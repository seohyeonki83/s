import pathlib
s = pathlib.Path('c1556.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
a = s.index("    if (car.gbike) {                           // c1556"); b = s.index("    if (car.gt && !car.gbike) {"); c = s.index("    car.hpK *= CH_SK * 1.15", b)
blk = s[a:b]
rep(blk, blk.replace("    if (car.gbike) {                           // c1556", "    if (car.gt) {                              // c1557: 건트럭도 건바이크와 같은 그림 (크기만 건트럭) · 가운데 터렛만 크고 또렷하게 · c1556").replace(
 "dk(0.22, 0x1b1d16, 0); dk(0.17, 0x6b7a44, 1); { const m = new THREE.Mesh(new THREE.PlaneGeometry(0.4, 0.1)",
 "const tk = car.gbike ? 1 : 1.5; vg.scale.setScalar(tk); dk(0.22, 0x1b1d16, 0); dk(0.17, car.gbike ? 0x6b7a44 : 0xc9cdd2, 1); if (!car.gbike) dk(0.07, 0xc23a2a, 3); { const m = new THREE.Mesh(new THREE.PlaneGeometry(0.4, car.gbike ? 0.1 : 0.12)"))
rep(s[b:c], "")
rep("    t.mesh.visible = car.g.visible !== false && !car.gbike /* c1555: 건바이크는 몸에 그린 총구만 */;", "    t.mesh.visible = car.g.visible !== false && !car.vg /* c1557: 건트럭 · 건바이크는 몸에 그린 총구만 */;")
rep("    if (t.atkT <= 0 && t.burstN <= 0) { const z = nearestZombie(t, t.sight, true); t.foe = z; if (z) { t.burstN = 8;", "    if (car.vg) { const q = t.burstN > 0 && t.burstZ ? t.burstZ : t.foe; if (q && q.foot) car.vg.rotation.y = -(Math.atan2(q.foot.z - t.foot.z, q.foot.x - t.foot.x) - car.h); }   /* c1557: 건트럭 총구도 돌아 노린다 */\n    if (t.atkT <= 0 && t.burstN <= 0) { const z = nearestZombie(t, t.sight, true); t.foe = z; if (z) { t.burstN = 8;")
pathlib.Path('c1557_patch.py').write_text('C1557_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
