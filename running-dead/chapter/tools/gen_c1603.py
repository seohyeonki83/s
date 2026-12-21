import pathlib
s = pathlib.Path('c1602.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
# 보통 · 어려움 — 지붕 터렛 2개 (변신 전부터 끝까지)
rep("    chTcRoofTur(M, -0.88, 0, 1);", "    for (const sd of (CH_DIF === 'e' ? [0] : [-1, 1]) /* c1603: 보통 · 어려움 = 지붕 터렛 2개 */) chTcRoofTur(M, -0.88, sd * 0.98, 1);")
rep("for (const sd of [0] /* c1597: 지붕 터렛은 처음부터 끝까지 1개 */)", "for (const sd of (CH_DIF === 'e' ? [0] : [-1, 1]) /* c1597: 쉬움 1개 · c1603: 보통 · 어려움 2개 */)")
rep("for (const sd of [0] /* c1597: 저격 터렛도 1개 */)", "for (const sd of (CH_DIF === 'e' ? [0] : [-1, 1]) /* c1597: 저격 터렛도 같은 수 · c1603 */)")
# 어려움 — 기관포 장갑 2겹
rep("    if (c.tcGd) chTcGdOff(c.tcGd);\n  }", """    if (c.tcGd) { const M = c.tcAn, t = c.tcGd;   /* c1603: 어려움 — 장갑 2겹 (첫 장갑이 터지면 바로 두 번째가 붙는다) */
      if (CH_DIF === 'h' && !c.tcGd2 && M && !M.dead && M.body && M.body.hp > 0 && !t.tcNoDr && t.kind === 'citizen' && t.hp > 0) { t.tcOut = false; const c2 = chTcGdMk(M, t); c2.tcGd2 = true; if (c2.tcGdG) { c2.tcGdG.scale.setScalar(1.1); chTc2Tint(c2.tcGdG, { 0x86a9c6: 0xc0d2e0 }); } }
      else chTcGdOff(t); }
  }""")
# 어려움 — 중간 보스 2단
rep("if (w.u === 'b') chBossSpawn({ at: [x, z] }, 'gtruck'); else if (w.u === 'j') chTcJack(x, z).mopHunt = true; else chTcHow(x, z);",
    "{ const h2 = CH_DIF === 'h' /* c1603: 어려움 = 2단 중간 보스 */; if (w.u === 'b') { chBossSpawn({ at: [x, z] }, 'gtruck'); if (h2) chTc2Gt(chTanks[chTanks.length - 1]); } else if (w.u === 'j') { const J = chTcJack(x, z); J.mopHunt = true; if (h2) chTc2Jk(J); } else { const H = chTcHow(x, z); if (h2) chTc2Hw(H); } }")
# 건잭2 기절 — 별이 돈다 (하양 깜빡 대신)
rep("    if (z.tbStun > 0) z.mesh.material.color.setHex(", "    if (z.tcDz) { if (z.tbStun > 0) chDizzy(z); else { z.tcDz = 0; z.tbCol0 = undefined; } } else if (z.tbStun > 0) z.mesh.material.color.setHex(")
rep("    a.splashing = false; chKnock(v, a.foot.x, a.foot.z, CH_TC_JK_KB);", """    if (a.tc2) { const HL = [v].concat(zombies.filter((z) => { if (z === v || !isZombie(z) || !(z === me || z.hp > 0)) return false; const dx = z.foot.x - a.foot.x, dz = z.foot.z - a.foot.z, d = Math.hypot(dx, dz); return d <= R && d >= 1e-3 && (dx * fx + dz * fz) / (d * fl) >= cs; }));   /* c1603: 건잭2 — 맞은 것 중 2~3명 0.7초 기절 */
      HL.sort(() => Math.random() - 0.5); for (const z of HL.slice(0, 2 + (Math.random() < 0.5 ? 1 : 0))) { if (z.tbStun > 0 || (z === me && CH_TBG)) continue; z.tbStun = 0.7; z.tbEnd = clock + 0.7; z.tcDz = 1; } }
    a.splashing = false; chKnock(v, a.foot.x, a.foot.z, CH_TC_JK_KB);""")
# 박격포2 — 착탄 자리 불길 5초
rep("const ring = chTbFlat(new THREE.RingGeometry(0.85, 1, 48).rotateX(-Math.PI / 2), 0xffe0a0, -0.18, 0.9);", "if (S.c && S.c.tc2) { const m = chTbFlat(new THREE.CircleGeometry(1, 36).rotateX(-Math.PI / 2), 0xff4a10, -0.21, 0.3); m.position.set(x, 0.04, z); m.scale.setScalar(r); scene.add(m); chC.fz.push({ x, z, r, t: 0, tk: 0, pf: 0, m }); }   /* c1603: 박격포2 — 불길 */\n    const ring = chTbFlat(new THREE.RingGeometry(0.85, 1, 48).rotateX(-Math.PI / 2), 0xffe0a0, -0.18, 0.9);")
rep("hw: [], sh2: [], fx: [], dr: [],", "hw: [], sh2: [], fx: [], dr: [], fz: [], t2: [], bolt: [] /* c1603 */,")
rep("    if (live) { C.T += dt; chB.actT += dt; }", """    if (live) { C.T += dt; chB.actT += dt; }
    chTc2Tick(C, dt, live);   /* c1603: 2단 중간 보스 — 불길 · 전기 */""")
rep("  function chTcJack(x, z) {", """  /* c1603: 2단 중간 보스 (어려움) — HP 15% ↑ · 공격 속도 그대로 · 특수 기능 하나씩 · 겉모습 업그레이드 */
  function chTc2Tint(root, map) { root.traverse((m) => { if (!m.isMesh || !m.material || !m.material.color) return; const h = map[m.material.color.getHex()]; if (h === undefined) return; m.material = m.material.clone(); m.material.color.setHex(h); }); }
  function chTc2Hp(c) { c.maxHp *= 1.15; c.hp = c.maxHp; if (c.hpBar) c.hpDisp = c.hp; }
  function chTc2Jk(c) {                         // 건잭2 — 붉게 달아오른 띠 · 동력로 · 눈 + 머리 뿔 2개 + 큰 주먹
    c.tc2 = true; chTc2Hp(c); const J = c.jk;
    chTc2Tint(J.G, { 0xf2c21c: 0xff4a1f, 0xff9a1f: 0xff2a2a, 0xffe6a8: 0xffd0c0, 0xffb020: 0xff2020, 0xfff0c0: 0xffe0e0 });
    for (const sx of [-1, 1]) for (const [p, col, o] of [[[[0.055, 0.448], [0.125, 0.43], [0.18, 0.545]], 0x14181c, 90], [[[0.075, 0.446], [0.12, 0.437], [0.16, 0.51]], 0xe8edf2, 91]]) { const q = p.map(([x0, y0]) => [x0 * sx, y0]); if (sx < 0) q.reverse(); chTcPart(J.Hd, chTcPoly(q), col, 0, 0, o); }
    for (const a of [J.aL, J.aR]) a.scale.setScalar(1.18);
  }
  function chTc2Hw(c) {                         // 박격포2 — 불에 그을린 붉은 몸 · 주황 불빛
    c.tc2 = true; chTc2Hp(c); chTc2Tint(c.mesh, { 0x5b6347: 0x8a3b24, 0xa3ab86: 0xe0a070, 0x2f3526: 0x4a2418, 0x23281c: 0x5a2414, 0x191d13: 0x3a140a, 0x161a11: 0x30120a, 0x15180f: 0x2a1008, 0xe2b21c: 0xff5a1f, 0xffb020: 0xff3a1a });
  }
  function chTc2Gt(car) {                       // 건트럭2 — 푸른 강철 몸 · 하늘빛 전기 코일 터렛
    if (!car) return; car.tc2 = true; car.hpK *= 1.15; if (car.obj) { car.obj.maxHp *= 1.15; car.obj.hp = car.obj.maxHp; }
    chTc2Tint(car.g, { 0x4b5a2c: 0x2c4f6e, 0x1b1d16: 0x0f1a26, 0xc9cdd2: 0x8fe6ff, 0xc23a2a: 0x3ad8ff, 0x8fc3dc: 0xbff2ff });
    car.zT = 5; if (chC) chC.t2.push(car);
  }
  function chTc2Bolt(x0, z0, x1, z1) {          // 전기 줄기 — 지그재그로 번쩍
    const P = [], n = 7; for (let i = 0; i <= n; i++) { const f = i / n, j = i && i < n ? 0.35 : 0; P.push(new THREE.Vector3(x0 + (x1 - x0) * f + rand(-j, j), 0.7, z0 + (z1 - z0) * f + rand(-j, j))); }
    const m = new THREE.Line(new THREE.BufferGeometry().setFromPoints(P), new THREE.LineBasicMaterial({ color: 0xbff4ff, transparent: true, opacity: 1, depthTest: false, depthWrite: false })); m.renderOrder = 6; scene.add(m); chC.bolt.push({ m, t: 0 });
    chSparks(x1, z1, 10, 0.5, 1.2);
  }
  function chTc2Tick(C, dt, live) {
    for (let i = C.bolt.length - 1; i >= 0; i--) { const B = C.bolt[i]; B.t += dt; B.m.material.opacity = Math.max(0, 1 - B.t / 0.3); if (B.t >= 0.3) { scene.remove(B.m); B.m.geometry.dispose(); B.m.material.dispose(); C.bolt.splice(i, 1); } }
    for (let i = C.fz.length - 1; i >= 0; i--) { const F = C.fz[i]; F.t += dt; if (F.t >= 5) { scene.remove(F.m); C.fz.splice(i, 1); continue; }   // 박격포2 불길 — 5초 · 안에 있으면 1초마다 화염 피해 3 (쉬움 기준)
      F.m.material.opacity = 0.22 + 0.1 * Math.sin(F.t * 9);
      if ((F.pf -= dt) <= 0) { F.pf = 0.09; for (let k = 0; k < 3; k++) { const a = Math.random() * 6.2832, d = Math.sqrt(Math.random()) * F.r; puff(F.x + Math.cos(a) * d, 0.3, F.z + Math.sin(a) * d, k % 2 ? 0xff5a10 : 0xffb020, 1.1, rand(1.2, 2.2), rand(0.4, 0.7), 0, rand(1.5, 3), 0, 0.9, 0); } }
      if (live && (F.tk += dt) >= 1) { F.tk -= 1; const A = { kind: 'citizen', foot: new THREE.Vector3(F.x, 0, F.z), hp: 1, tcFire: true };
        for (const q of zombies.slice()) { if (!chTcZOk(q) || Math.hypot(q.foot.x - F.x, q.foot.z - F.z) > F.r) continue; landHit(A, q, CH_TC_FZ_DMG); for (let k = 0; k < 4; k++) puff(q.foot.x + rand(-0.3, 0.3), 0.6, q.foot.z + rand(-0.3, 0.3), k % 2 ? 0xff4a10 : 0xffc040, 1, rand(0.8, 1.3), rand(0.35, 0.55), 0, rand(1.5, 2.5), 0, 0.9, k * 0.05); } } }
    if (!live) return;
    for (let i = C.t2.length - 1; i >= 0; i--) { const car = C.t2[i]; if (!car.gtP || !cars.includes(car)) { C.t2.splice(i, 1); continue; }   // 건트럭2 — 5초마다 사거리 안 2명에게 전기 2.5초
      if ((car.zT -= dt) > 0) continue; const t = car.gtP, R = t.sight || 12;
      const L = zombies.filter((z) => isZombie(z) && (z === me || z.hp > 0) && !(z.tbStun > 0) && !(z === me && CH_TBG) && Math.hypot(z.foot.x - car.x, z.foot.z - car.z) <= R).sort(() => Math.random() - 0.5).slice(0, 2);
      if (!L.length) { car.zT = 0.5; continue; } car.zT = 5;
      for (const z of L) { z.tbStun = 2.5; z.tbEnd = clock + 2.5; z.tcDz = 0; chTc2Bolt(car.x, car.z, z.foot.x, z.foot.z); } }
  }
  const CH_TC_FZ_DMG = 3 * HPK * CH_EK / CH_EMUL;   /* c1603: 불길 피해 3 (쉬움 기준 · 적 공격 배율을 곱하면 3) */
  function chTcJack(x, z) {""")
# 산성 자폭 — 보스 겉면(테두리)에 막히면 바로 터진다
rep("    if (d - (z.r || BODY) - (t.r || BODY) <= 0.15 + v * dt) { chBombBoom(z); return; }",
    "    if (d - (z.r || BODY) - (t.r || BODY) <= 0.15 + v * dt) { chBombBoom(z); return; }\n    if (CHAPTER && t.tcFac) { const pd = B.tcPd; B.tcPd = d; if (pd !== undefined && d <= (t.r || BODY) + 3.5 && pd - d < v * dt * 0.35) { chBombBoom(z); return; } }   /* c1603: 군수공장 — 몸통 테두리에 걸려 더 못 다가가면 그 자리에서 터진다 */")
pathlib.Path('c1603_patch.py').write_text('C1603_R = ' + repr(R) + '\n')
print('GEN_OK', len(R))
