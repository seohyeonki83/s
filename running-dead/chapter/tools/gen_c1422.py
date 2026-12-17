import pathlib
s = pathlib.Path('c1421.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("b.hp = b.maxHp = MY_DAMAGE * 9.5 * chObjK() * 3;", "b.hp = b.maxHp = MY_DAMAGE * 9.5 * chObjK() * 3 * 2 /* c1422: 공장 체력 2배 */;")
rep("b.mesh.geometry = chREmpty; b.r = H * 1.05; b.halfH = 0.7;", "b.mesh.geometry = chREmpty; b.r = H * 1.05; b.halfH = 0.7; b.tbSg = true; chGunShape(b, 'shotgun'); b.aimGun.traverse((m) => { if (m.isMesh) m.material = chTbSgM.gun; }); { const T = new THREE.Group(), A = (geo, mat, ro, z = 0) => { const m = new THREE.Mesh(geo, mat); m.renderOrder = ro; m.position.z = z; T.add(m); return m; }; for (let i = 0; i < 4; i++) A(chTurLeg, chTbSgM.leg, 0.996, -0.002).rotation.z = Math.PI / 4 + i * Math.PI / 2; A(chTurGeo, chTbSgM.base, 0.997); A(chTurDome, chTbSgM.dome, 0.998, 0.006); b.mesh.add(T); b.tbSgB = T; }   /* c1422: 공장 위 진압 무기 — 회색 터렛 (다리 · 받침 · 돔) + 샷건 총열 */")
rep("if (CHAPTER && c.tbFac) { c.vel.set(0, 0); return; }", "if (CHAPTER && c.tbFac) { c.vel.set(0, 0); if (c.tbSg) chTbFacSg(c, dt); return; }   /* c1422: 공장 위 진압 무기가 쏜다 */")
rep("  const CH_TB_FAC_S = 3.4;", "  const chTbSgM = Object.fromEntries([['leg', 0x5f6974], ['base', 0x8a939c], ['dome', 0x4a535c], ['gun', 0x2f363d]].map(([k, col]) => [k, new THREE.MeshBasicMaterial({ color: col, transparent: true, depthTest: false, depthWrite: false })]));   /* c1422: 공장 위 진압 무기 — 공장 회색 톤 */\n  const CH_TB_FAC_S = 3.4;")
rep("  function chTbFacDie(c) {", """  function chTbFacSg(c, dt) {                 // c1422: 공장 위 진압 무기 — 진압 로봇과 같은 사거리 · 피해 · 공속 · 넉백 (공장 자체가 쏜다 · 공장이 커서 거리는 공장 겉면부터)
    if (c.atkT > 0) c.atkT -= dt * chDownA(c);
    const S0 = c.sight, K = 0.5 * 0.85 * 0.85 * 2 / 3 * 1.125 /* 진압 로봇이 쏘기 시작하는 거리 (시야 배수) */, range = SIGHT * K + c.r, ok = (z) => z && isZombie(z) && z.hp > 0 && z.space === c.space && Math.hypot(z.foot.x - c.foot.x, z.foot.z - c.foot.z) <= range && !fireBlocked(c.foot.x, c.foot.z, z.foot.x, z.foot.z);
    if (!ok(c.foe)) { c.foe = nearestZombie(c, range, true); if (!ok(c.foe)) c.foe = null; }
    c.inRange = !!c.foe; if (!c.foe || c.atkT > 0) return;
    const f = [c.robot, c.turret, c.police, c.sg];
    c.sight = SIGHT + c.r / (0.8 * 0.7 * 0.85 * 1.1 * 1.5 * 1.2 * (5 / 6.785856) * 2 / 3 * 1.125);   /* 맞는 거리 = 진압 로봇 것 + 공장 반지름 */
    c.robot = false; c.turret = false; c.police = true; c.sg = true;   /* 피해 계산을 진압 로봇과 똑같이 */
    try { chShotgun(c, c.foe); } finally { [c.robot, c.turret, c.police, c.sg] = f; c.sight = S0; }
    c.atkT = HIT_EVERY * (1 / HIT_EVERY / 0.75 / 1.2 / 0.75);
  }
  function chTbFacDie(c) {""")
rep("const M = c.tbM; if (!M || M.dead) return; M.dead = true; scene.remove(M.g);", "const M = c.tbM; if (!M || M.dead) return; M.dead = true; scene.remove(M.g); c.tbSg = false; if (c.aimGun) { c.mesh.remove(c.aimGun); c.aimGun = null; } if (c.tbSgB) { c.mesh.remove(c.tbSgB); c.tbSgB = null; }   /* c1422: 진압 무기도 같이 사라진다 */")
rep("for (const z of zombies) { if (z.mad || !(z.hp > 0) || z.tbStun > 0) continue; const d = Math.hypot(z.foot.x - c.foot.x, z.foot.z - c.foot.z); if (d <= R) L.push([d, z]); }", "for (const z of zombies) { if (z === me || z.mad || !(z.hp > 0) || z.tbStun > 0) continue; const d = Math.hypot(z.foot.x - c.foot.x, z.foot.z - c.foot.z); if (d <= R) L.push([d, z]); }\n    if (me && isZombie(me) && me.hp > 0 && !(me.tbStun > 0) && !CH_TBG && Math.hypot(me.foot.x - c.foot.x, me.foot.z - c.foot.z) <= R) { me.tbStun = CH_TB_TZ_T; me.tbStunFx = 0; me.vel.set(0, 0); if (me.mode === 'pounce') stopPounce(me); zaps.push({ to: me, t: 0.45, from: { x: c.foot.x, z: c.foot.z } }); chSparks(me.foot.x, me.foot.z, 8, 0.7, 0.7); }   /* c1422: 나도 감전 (피해 없음 · 2초 · 동료 6명과 별도) — 전엔 나는 목록에 없어서 안 걸렸다 */")
import pathlib; pathlib.Path('c1422_patch.py').write_text('C1422_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
