import pathlib
s = pathlib.Path('c1214.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
# ── 건트럭 기관포: 8발을 0.07초 간격으로 · 쏘고 나면 1~2초 쉰다 · 한 발 피해 2배
rep("c.burstN--; c.burstT += BURST_GAP;", "c.burstN--; c.burstT += CHAPTER && c.gtCar ? 0.07 /* c1215: 건트럭 0.07초 */ : BURST_GAP;")
rep("t.burstZz = z.foot.z; t.atkT = HIT_EVERY; } }", "t.burstZz = z.foot.z; t.atkT = 7 * 0.07 + rand(1, 2) /* c1215: 8발 (0.49초) 쏘고 1~2초 쉰다 */; } }")
rep("* (c.gtCar ? 0.8 : 1) /* c740: 건트럭 20% */", "* (c.gtCar ? 0.8 * 2 /* c1215: 한 발 2배 */ : 1) /* c740: 건트럭 20% */")
rep("* (c.gtCar ? 0.8 : 1) /* c740: 건트럭 포탑 20% 낮춤 */", "* (c.gtCar ? 0.8 * 2 /* c1215: 한 발 2배 */ : 1) /* c740: 건트럭 포탑 20% 낮춤 */")
# ── 총구 불꽃은 건트럭 총구 끝에서 · 맞은 자리는 작은 조각만 (흰 섬광 · 먼지 기둥 없음)
rep("""      const f1 = puffA(mx, 0, mz, 0xfff23a, 1.0, 1.0, 0.07, 0, 0, 0, 0.7);   // v255: 살짝 반투명 (70%)   // v254: 뿌연 번짐 없이 아주 밝은 노란 원이 딱 깜빡 (크기 2/3)
      f1.s.material.map = flashTex; f1.s.position.addScaledVector(UP, RADIUS); f1.s.renderOrder = UI - 0.5; f1.s.material.opacity = 0.7; f1.peak = true; f1.blink = true;""",
"""      if (CHAPTER && c.gtCar) chGtMuzzle(c, ux, uz); else {   /* c1215: 건트럭은 총구 끝에서 */
      const f1 = puffA(mx, 0, mz, 0xfff23a, 1.0, 1.0, 0.07, 0, 0, 0, 0.7);   // v255: 살짝 반투명 (70%)   // v254: 뿌연 번짐 없이 아주 밝은 노란 원이 딱 깜빡 (크기 2/3)
      f1.s.material.map = flashTex; f1.s.position.addScaledVector(UP, RADIUS); f1.s.renderOrder = UI - 0.5; f1.s.material.opacity = 0.7; f1.peak = true; f1.blink = true; }""")
rep("chHeavyImpact(z.foot.x - dx / l * 0.2, z.foot.z - dz / l * 0.2, dx / l, dz / l, true); } }   /* c1124: 건트럭 기관포 착탄 */",
    "chGtHitFx(z.foot.x - dx / l * 0.25, z.foot.z - dz / l * 0.25, dx / l, dz / l); } }   /* c1215: 작은 조각만 · c1124: 건트럭 기관포 착탄 */")
rep("muzzleFlash(c, c.burstX, c.burstZz); }   // v430",
    "if (CHAPTER && c.gtCar) { const dx = c.burstX - c.foot.x, dz = c.burstZz - c.foot.z, l = Math.hypot(dx, dz) || 1; chGtMuzzle(c, dx / l, dz / l); c.recoilT = 0; c.recoilX = -dx / l; c.recoilZ = -dz / l; } else muzzleFlash(c, c.burstX, c.burstZz); }   // v430")
rep("  function chTankDrive(car, dt) {",
"""  const chGtTipV = new THREE.Vector3();
  function chGtMuzzle(t, ux, uz) {             // c1215: 건트럭 총구 불꽃 — 총열 끝에서 짧게 번쩍 + 앞으로 불티 두 점 + 옅은 연기
    const g0 = t.aimGun; let x, y, z; if (g0) { g0.updateWorldMatrix(true, false); const v = g0.localToWorld(chGtTipV.set(0.72, 0, 0)); x = v.x; y = v.y; z = v.z; } else { x = t.foot.x + ux * 0.7 * t.mesh.scale.x; y = 0.08; z = t.foot.z + uz * 0.7 * t.mesh.scale.x; }   // 총열 끝 (화면에 그려진 총 그대로)
    const f = puffA(x, y, z, 0xffc84a, 0.42, 0.62, 0.05, 0, 0, 0, 0.95); f.s.material.map = flashTex; f.s.renderOrder = UI - 0.5; f.peak = true; f.blink = true;
    const g = puffA(x + ux * 0.16, y, z + uz * 0.16, 0xfff0a0, 0.22, 0.3, 0.04, 0, 0, 0, 0.9); g.s.material.map = flashTex; g.s.renderOrder = UI - 0.5; g.peak = true;
    for (let i = 0; i < 2; i++) { const a = Math.atan2(uz, ux) + rand(-0.35, 0.35), sp = rand(6, 10), s = puffA(x, y, z, 0xffb340, 0.07, 0.02, rand(0.06, 0.1), Math.cos(a) * sp, rand(0, 1), Math.sin(a) * sp, 1); s.s.material.map = flashTex; s.s.renderOrder = UI - 0.5; s.peak = true; }
    if (Math.random() < 0.5) { const m = puff(x + ux * 0.15, y, z + uz * 0.15, 0x9a968e, 0.18, 0.5, rand(0.25, 0.35), ux * 1.2, rand(0.6, 1), uz * 1.2, 0.35); m.s.renderOrder = 5.5; }
  }
  function chGtHitFx(x, z, ux, uz) {           // c1215: 건트럭 착탄 — 섬광 없이 작은 조각들이 맞은 쪽으로 튄다 + 아주 작은 불티 한두 점
    const C = [0x5c1010, 0x3a2418, 0x7a2a1c, 0x2a2622], b = Math.atan2(-uz, -ux);
    for (let k = 0; k < 5; k++) { const a = b + rand(-1.1, 1.1), sp = rand(3, 6.5), s = puff(x, 0.35, z, C[k % C.length], rand(0.07, 0.12), 0.03, rand(0.18, 0.3), Math.cos(a) * sp, rand(1, 3), Math.sin(a) * sp, 1); s.s.renderOrder = 6; }
    const n = Math.random() < 0.5 ? 1 : 2;
    for (let k = 0; k < n; k++) { const a = b + rand(-0.9, 0.9), sp = rand(4, 7), s = puffA(x, 0.35, z, 0xffa63a, rand(0.06, 0.09), 0.02, rand(0.06, 0.1), Math.cos(a) * sp, rand(0.5, 2), Math.sin(a) * sp, 0.9); s.s.material.map = flashTex; s.s.renderOrder = UI - 0.5; s.peak = true; }
  }
  function chTankDrive(car, dt) {""")
pathlib.Path('c1215_patch.py').write_text('C1215_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
