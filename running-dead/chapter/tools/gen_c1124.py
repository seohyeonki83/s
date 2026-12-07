import pathlib
s = pathlib.Path('c1123.mjs').read_text()
R = []
def rep(a, b):
    assert s.count(a) == 1, a
    R.append((a, b))
# 1) 불도저 돌진 뒤 쉬는 시간 1/3 ↓
rep("car.dashAt = rand(10 * 2 / 3, 15 * 2 / 3) / (car.dozer ? 1.5 : 1); }",
    "car.dashAt = rand(10 * 2 / 3, 15 * 2 / 3) / (car.dozer ? 1.5 * 1.5 /* c1124: 불도저 돌진 뒤 쉬는 시간 1/3 ↓ */ : 1); }")
# 2) 불도저 증기 — 평소에도 부른다
rep("    if (car.tkPh) chTankSmoke(car, dt);   // c175",
    "    if (car.tkPh || car.dozer /* c1124: 불도저는 평소에도 증기 */) chTankSmoke(car, dt);   // c175")
rep("  function chTankSmoke(car, dt) {             // c175: 궤도 네 귀퉁이에서 연기 — 가는 반대쪽으로 흩어진다\n    const dash = car.tkPh === 'dash';\n",
    "  function chTankSmoke(car, dt) {             // c175: 궤도 네 귀퉁이에서 연기 — 가는 반대쪽으로 흩어진다\n    const dash = car.tkPh === 'dash';\n"
    "    if (car.dozer) { chDozerSteam(car, dt); if (!car.tkPh) return; }   // c1124\n")
NEW_FX = r"""
  function chDozerSteam(car, dt) {             // c1124: 불도저 — 스팀펑크 증기. 굴뚝에서 푹 · 푹 · 푹 (돌진 때 빠르고 굵게) · 돌진 시작에 양옆으로 증기 분사
    const ph = car.tkPh, fx = Math.cos(car.h), fz = Math.sin(car.h), rx = -fz, rz = fx, hl = CAR_L * CH_TK_KL / 2;
    if (ph === 'dash' && car.dzPh !== 'dash') {   // 돌진 시작 — 양옆 증기 분사 + 바닥 먼지
      for (const sd of [-1, 1]) for (let i = 0; i < 6; i++) { const sp = rand(4, 7), j = rand(-0.35, 0.35), vx = (rx * sd + fx * (j - 0.3)) * sp, vz = (rz * sd + fz * (j - 0.3)) * sp; const f = puff(car.x + rx * sd * 0.6 - fx * hl * 0.3, 0.5, car.z + rz * sd * 0.6 - fz * hl * 0.3, i % 2 ? 0xf4f1ea : 0xd9d5cc, rand(0.6, 0.8), rand(3, 4.2), rand(0.5, 0.8), vx, rand(0.6, 1.4), vz, 0.95, i * 0.015); f.s.renderOrder = 5.5; }
      dust(car.x - fx * hl * 0.8, car.z - fz * hl * 0.8, 10, 1.8);
    }
    car.dzPh = ph;
    const every = ph === 'dash' ? 0.085 : ph === 'back' ? 0.16 : 0.5;
    if ((car.dzSt = (car.dzSt || 0) - dt) > 0) return; car.dzSt = every * rand(0.85, 1.15);
    const big = ph === 'dash', sx = car.x - fx * hl * 0.45 + rx * 0.28, sz = car.z - fz * hl * 0.45 + rz * 0.28;   // 굴뚝 — 운전석 뒤 한쪽
    const n = big ? 4 : ph ? 3 : 2;
    for (let i = 0; i < n; i++) { const dr = big ? rand(1.5, 3) : rand(0.4, 1), f = puff(sx + rand(-0.1, 0.1), 0.9, sz + rand(-0.1, 0.1), Math.random() < 0.75 ? 0xf2efe6 : 0xc9c4b8, rand(0.45, 0.6) * (big ? 1.4 : 1), rand(2.4, 3.2) * (big ? 1.7 : 1), rand(0.7, 1.05), -fx * dr + rand(-0.4, 0.4), rand(1.6, 2.6), -fz * dr + rand(-0.4, 0.4), big ? 0.95 : 0.85, i * 0.03); f.s.renderOrder = 5.5; }
    if (big || Math.random() < 0.35) { const f = puff(sx, 0.95, sz, 0x2f2b27, rand(0.3, 0.4), rand(1.4, 2), rand(0.5, 0.8), -fx * rand(0.5, 1.5), rand(1.2, 2), -fz * rand(0.5, 1.5), 0.6, 0.02); f.s.renderOrder = 5.4; }   // 그을음
    if (big) for (let i = 0; i < 2; i++) { const a = Math.random() * Math.PI * 2, sp = rand(1, 3), e = puffA(sx, 1, sz, Math.random() < 0.5 ? 0xff9a2e : 0xffd36a, 0.1, 0.04, rand(0.25, 0.45), Math.cos(a) * sp - fx * 2, rand(2, 4), Math.sin(a) * sp - fz * 2, 1); e.s.material.map = flashTex; e.s.renderOrder = UI - 0.5; e.peak = true; }   // 불티
  }
  const CH_ARM_BITS = [0x4a412a, 0x6b6146, 0x2b2516, 0x9a9a92];
  function chArmorHitFx(a, v) {                // c1124: 장갑차 — 맞으면 쇳조각 · 불티가 튄다 (차마다 0.07초에 한 번)
    const car = v.car; if (clock - (car.armFxT ?? -9) < 0.07) return; car.armFxT = clock;
    const p = objPoint(v, a), x = p[0], z = p[1], ux = a.foot.x - x, uz = a.foot.z - z, l = Math.hypot(ux, uz) || 1;
    debris(x, z, 4, CH_ARM_BITS, 0.22, 5, 0.6);
    const f = puffA(x, 0.5, z, 0xfff1b8, 0.4, rand(0.9, 1.2), 0.06, 0, 0, 0, 1); f.s.material.map = flashTex; f.s.renderOrder = UI - 0.5; f.peak = true; f.blink = true;
    for (let k = 0; k < 7; k++) { const g = Math.atan2(uz / l, ux / l) + rand(-1.2, 1.2), sp = rand(5, 10), s = puffA(x, 0.45, z, Math.random() < 0.5 ? 0xffb02e : 0xfff2a0, rand(0.1, 0.16), 0.04, rand(0.12, 0.25), Math.cos(g) * sp, rand(1, 3), Math.sin(g) * sp, 1); s.s.material.map = flashTex; s.s.renderOrder = UI - 0.5; s.peak = true; }
  }
  function chHeavyImpact(x, z, ux, uz, hit) { // c1124: 기관포 착탄 — 바바박: 큰 섬광 · 불티 폭발 · 흙 조각 · 먼지 기둥
    const f = puffA(x, 0.35, z, hit ? 0xffffff : 0xfff2b0, 0.8, rand(1.7, 2.2), 0.08, 0, 0, 0, 1); f.s.material.map = flashTex; f.s.renderOrder = UI - 0.5; f.peak = true; f.blink = true;
    const o = puffA(x, 0.3, z, 0xff8a1e, 0.6, rand(1.2, 1.6), 0.13, 0, 0, 0, 0.85); o.s.material.map = flashTex; o.s.renderOrder = UI - 0.6; o.peak = true;
    for (let k = 0; k < 10; k++) { const back = Math.random() < 0.55, a = back ? Math.atan2(-uz, -ux) + rand(-1.2, 1.2) : Math.random() * Math.PI * 2, sp = rand(7, 14); const s = puffA(x, 0.3, z, Math.random() < 0.5 ? 0xffb02e : 0xfff7c0, rand(0.13, 0.22), 0.04, rand(0.12, 0.24), Math.cos(a) * sp, rand(1, 4), Math.sin(a) * sp, 1); s.s.material.map = flashTex; s.s.renderOrder = UI - 0.5; s.peak = true; }
    if (!hit && Math.random() < 0.6) debris(x, z, 2, [0x6e6656, 0x4b4538, 0x8a8170], 0.16, 4, 0.3);
    for (let k = 0; k < 2; k++) { const d = puff(x + rand(-0.2, 0.2), 0.15, z + rand(-0.2, 0.2), Math.random() < 0.5 ? 0x8a8a84 : 0x5e5e58, rand(0.35, 0.5), rand(1.3, 1.9), rand(0.35, 0.55), rand(-0.8, 0.8), rand(0.6, 1.2), rand(-0.8, 0.8), 0.65, k * 0.03); d.s.renderOrder = -0.4; }
  }
"""
rep("  function chTankDrive(car, dt) {", NEW_FX.lstrip('\n') + "  function chTankDrive(car, dt) {")
# 3) 장갑차 기관포 착탄 → 큰 착탄
rep("    if (ends.length) chSpImpact(...ends[ends.length - 1]); if (ends.length > 1) chSpImpact(...ends[0]);   // c202",
    "    if (ends.length) chHeavyImpact(...ends[ends.length - 1].slice(0, 2), ends[ends.length - 1][3], ends[ends.length - 1][4], ends[ends.length - 1][2]); if (ends.length > 1) chHeavyImpact(ends[0][0], ends[0][1], ends[0][3], ends[0][4], ends[0][2]);   // c202 · c1124: 바바박")
# 4) 장갑차 맞을 때 파편
rep("    if (CHAPTER && a && isZombie(a) && (v.kind === 'obj' || (v.kind === 'safe' && !v.dead))) chHitDust(a, v);",
    "    if (CHAPTER && a && isZombie(a) && (v.kind === 'obj' || (v.kind === 'safe' && !v.dead))) chHitDust(a, v);\n    if (CHAPTER && a && isZombie(a) && v.kind === 'obj' && v.type === 'car' && !v.dead && v.car && v.car.dzl) chArmorHitFx(a, v);   // c1124: 장갑차 파편")
# 5) 건트럭 터렛 착탄
rep("    if (z && bodies.includes(z) && isZombie(z) && z.hp > 0) { shoot(c, z); c.burstX = z.foot.x; c.burstZz = z.foot.z; }",
    "    if (z && bodies.includes(z) && isZombie(z) && z.hp > 0) { shoot(c, z); c.burstX = z.foot.x; c.burstZz = z.foot.z; if (CHAPTER && c.gtCar) { const dx = z.foot.x - c.foot.x, dz = z.foot.z - c.foot.z, l = Math.hypot(dx, dz) || 1; chHeavyImpact(z.foot.x - dx / l * 0.2, z.foot.z - dz / l * 0.2, dx / l, dz / l, true); } }   /* c1124: 건트럭 기관포 착탄 */")
pathlib.Path('c1124_patch.py').write_text('C1124_R = ' + repr(R) + '\n'); print('GEN_OK')
