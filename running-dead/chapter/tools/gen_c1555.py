import pathlib
s = pathlib.Path('c1554.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
old = s[s.index("    if (car.gbike) {                           // c1515"):s.index("    if (car.gt && !car.gbike) {")]
rep(old, """    if (car.gbike) {                           // c1555: 건바이크 새 디자인 — 떠서 달리는 호버 바이크 (뾰족한 앞코 · 양옆 엔진 포드 · 뒤 분사구 불빛 · 위에 도는 총구)
      tg.visible = false; K[0].visible = false; const Lb = CAR_L * 0.78 * 0.85, W = CAR_W;
      const sh = (P, col, o) => { const S = new THREE.Shape(); P.forEach(([x, z], i) => i ? S.lineTo(x * Lb, z * W) : S.moveTo(x * Lb, z * W)); S.closePath(); const m = new THREE.Mesh(new THREE.ShapeGeometry(S).rotateX(-Math.PI / 2), carMat(col)); m.position.y = 0.004 + o * 0.0005; m.renderOrder = -0.435 + o * 0.001; car.g.add(m); return m; };
      const mc = (r, x, z, col, o, sx = 1, sz = 1) => { const m = new THREE.Mesh(new THREE.CircleGeometry(r, 20).rotateX(-Math.PI / 2), carMat(col)); m.scale.set(sx, 1, sz); m.position.set(x, 0.004 + o * 0.0005, z); m.renderOrder = -0.435 + o * 0.001; car.g.add(m); return m; };
      mc(1, -0.02 * Lb, 0, 0x3a3d40, -10, Lb * 0.5, W * 0.5);   // 떠 있는 그림자
      for (const sd of [-1, 1]) { mc(1, -0.14 * Lb, sd * W * 0.4, 0x101215, -2, Lb * 0.33, W * 0.2); mc(1, -0.14 * Lb, sd * W * 0.4, 0x9c7a4e, -1, Lb * 0.3, W * 0.16); mc(1, -0.06 * Lb, sd * W * 0.4, 0xc9a46a, 0, Lb * 0.14, W * 0.08); mc(0.11, -0.45 * Lb, sd * W * 0.4, 0xff8a2a, 1); mc(0.06, -0.45 * Lb, sd * W * 0.4, 0xfff0b0, 2); }   // 양옆 엔진 포드 · 뒤 분사구
      sh([[0.54, 0], [0.18, -0.28], [-0.3, -0.32], [-0.42, -0.16], [-0.42, 0.16], [-0.3, 0.32], [0.18, 0.28]], 0x101215, 3);   // 몸통 테
      sh([[0.5, 0], [0.16, -0.24], [-0.28, -0.28], [-0.38, -0.13], [-0.38, 0.13], [-0.28, 0.28], [0.16, 0.24]], 0xb08a55, 4);   // 몸통
      sh([[0.5, 0], [0.3, -0.1], [0.3, 0.1]], 0xc23a2a, 5);   // 빨간 앞코
      for (const sd of [-1, 1]) sh([[0.05, sd * 0.22], [-0.16, sd * 0.46], [-0.3, sd * 0.46], [-0.22, sd * 0.24]], 0x101215, 2);   // 포드를 잇는 날개
      mc(1, 0.2 * Lb, 0, 0x101215, 6, Lb * 0.1, W * 0.1); mc(1, 0.2 * Lb, 0, 0x6fb3d8, 7, Lb * 0.075, W * 0.075);   // 조종석 유리
      const vg = new THREE.Group(); vg.position.set(-0.1 * Lb, 0, 0); car.g.add(vg); car.vg = vg;   // 도는 총구
      const vm = (m) => { vg.add(m); return m; }, vr = (w, h, x, z, col, o) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h).rotateX(-Math.PI / 2), carMat(col)); m.position.set(x, 0.008 + o * 0.0005, z); m.renderOrder = -0.425 + o * 0.001; return vm(m); };
      { const m = new THREE.Mesh(new THREE.CircleGeometry(0.2, 22).rotateX(-Math.PI / 2), carMat(0x101215)); m.position.y = 0.008; m.renderOrder = -0.426; vm(m); const n = new THREE.Mesh(new THREE.CircleGeometry(0.15, 22).rotateX(-Math.PI / 2), carMat(0xc9cdd2)); n.position.y = 0.0085; n.renderOrder = -0.4255; vm(n); }
      vr(0.42, 0.11, 0.26, 0, 0x101215, 1); vr(0.08, 0.15, 0.46, 0, 0x101215, 2); vr(0.1, 0.06, 0.02, 0, 0xc23a2a, 3);   // 총열 · 소염기 · 빨간 표식
    }
""")
rep("if (car.gbike) { car.kw *= 0.7; car.kl *= 0.7; car.hpK *= 0.5; }", "if (car.gbike) { car.kw *= 0.8; car.kl *= 0.8; car.hpK *= 3000 / 2828.157818744237 / 4 /* c1555: 건트럭의 4분의 1 · 크기 80% */; }")
rep("(car.gbike ? 0.7 : 1)", "(car.gbike ? 0.8 : 1)", 4)   # 크기 · 자리 · 속도 (건트럭의 80%)
rep("    const t = addCitizen(car.x, car.z, square(car.x, car.z), 'soldier');\n    chSfTag = sv; chNoMix = false;", "    const t = addCitizen(car.x, car.z, square(car.x, car.z), car.gbike ? 'police' : 'soldier' /* c1555: 건바이크 = 경찰 한 발 · 경찰 사거리 */);\n    chSfTag = sv; chNoMix = false;")
rep("if (car.gbike) t.mesh.scale.multiplyScalar(0.7);", "if (car.gbike) { t.mesh.visible = false; t.vHide = true; }")
rep("    if (t.atkT <= 0 && t.burstN <= 0) { const z = nearestZombie(t, t.sight, true); t.foe = z; if (z) { t.burstN = 8;", """    if (car.gbike) { if (car.vg && t.foe && t.foe.foot) car.vg.rotation.y = -(Math.atan2(t.foe.foot.z - t.foot.z, t.foe.foot.x - t.foot.x) - car.h);   /* c1555: 총구가 돌아 노린다 */
      if (t.atkT <= 0) { const z = nearestZombie(t, t.sight, true); t.foe = z; if (z) { shoot(t, z); t.atkT = HIT_EVERY; } } return; }   /* c1555: 경찰처럼 한 마리씩 한 발 */
    if (t.atkT <= 0 && t.burstN <= 0) { const z = nearestZombie(t, t.sight, true); t.foe = z; if (z) { t.burstN = 8;""")
rep("    const t = car.gtP; car.gtP = null; if (!t) return;", "    const t = car.gtP; car.gtP = null; if (car.gbike && CH_TYPEC && chC) chTcDrop(car.x, car.z, false) /* c1555: 건바이크 — 무기나 장비 하나 */; if (!t) return;")
rep("    if (live) { const L = C.fac.filter((M) => !M.dead);", """    if (live && C.T >= 10) { C.vt = (C.vt === undefined ? 0 : C.vt) - dt; if (C.vt <= 0) { C.vt += 30; const L = C.fac.filter((q) => !q.dead); if (L.length) { const Q = L[Math.floor(Math.random() * L.length)], [x, z] = chTcW(Q, Q.hx + 3.6, 0); chBossSpawn({ at: [x, z] }, 'gbike'); Q.pop = 0.6; } } }   /* c1555: 10초부터 30초마다 건바이크 — 살아 있는 공장 중 랜덤 */
    if (live) { const L = C.fac.filter((M) => !M.dead);""")
rep("    t.mesh.visible = car.g.visible !== false;", "    t.mesh.visible = car.g.visible !== false && !car.gbike /* c1555: 건바이크는 몸에 그린 총구만 */;")
pathlib.Path('c1555_patch.py').write_text('C1555_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
