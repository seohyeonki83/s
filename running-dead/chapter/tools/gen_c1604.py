import pathlib
s = pathlib.Path('c1603.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
# 보스 콜라이더 — 직사각형 길이 방향 끝도 밀어낸다 (빠른 거르기가 짧은 쪽 폭만 보던 것)
rep("if (Math.abs(dx) > HZ + r + 0.5 || Math.abs(dz) > HZ + r + 0.5) return;", "const HM = Math.max(HX, HZ) /* c1604: 직사각형 긴 쪽까지 */; if (Math.abs(dx) > HM + r + 0.5 || Math.abs(dz) > HM + r + 0.5) return;")
# 자폭 — 보스는 원이 아니라 직사각형 겉면으로만 판정 (c1603의 '못 다가가면 터짐' 보정은 뺀다)
rep("    if (d - (z.r || BODY) - (t.r || BODY) <= 0.15 + v * dt) { chBombBoom(z); return; }\n    if (CHAPTER && t.tcFac) { const pd = B.tcPd; B.tcPd = d; if (pd !== undefined && d <= (t.r || BODY) + 3.5 && pd - d < v * dt * 0.35) { chBombBoom(z); return; } }   /* c1603: 군수공장 — 몸통 테두리에 걸려 더 못 다가가면 그 자리에서 터진다 */",
    "    if ((CHAPTER && t.tcFac ? chTcFacD(t, z.foot.x, z.foot.z) /* c1604: 군수공장 = 직사각형 겉면까지 */ : d) - (z.r || BODY) - (t.r || BODY) <= 0.15 + v * dt) { chBombBoom(z); return; }")
# 건잭 — '못 다가가면 때림' 보정 빼고 공격 거리만 넓힌다
rep("+ 0.6 /* 커진 만큼 더 멀리서 닿는다 · c1602: +0.6 */", "+ 1.0 /* 커진 만큼 더 멀리서 닿는다 · c1604: 공격 거리 +1.0 */")
rep("(d > MELEE + (c.jkR || (c.tcSh ? c.r - BODY : 0)) && !(c.tcJack && chJkStk(c, z, d, MELEE + c.jkR, dt)))", "d > MELEE + (c.jkR || (c.tcSh ? c.r - BODY : 0))")
rep("""  /* c1602: 건잭이 1.5초 동안 더 못 다가가면 조금 먼 거리에서도 때린다 */
  function chJkStk(c, z, d, R, dt) {
    if (c.jkZ !== z || d < (c.jkBd || 1e9) - 0.2) { c.jkZ = z; c.jkBd = d; c.jkT = 0; return false; }
    c.jkT += dt; return c.jkT > 1.5 && d <= R + 1.2;
  }
""", "")
# 건잭2 — 머리 2배 · 주먹 1.2배 · 주먹 끝 노란 파장
rep("J.aL.scale.y = J.sx < 0 ? ext : 1", "J.aL.scale.y = (J.sx < 0 ? ext : 1) * (b.tc2 ? 1.2 : 1)")
rep("J.aR.scale.y = J.sx > 0 ? ext : 1", "J.aR.scale.y = (J.sx > 0 ? ext : 1) * (b.tc2 ? 1.2 : 1)")
rep("    for (const a of [J.aL, J.aR]) a.scale.setScalar(1.18);\n", """    for (const a of [J.aL, J.aR]) a.scale.x = 1.2;   /* c1604: 주먹 1.2배 */
    J.Hd.scale.setScalar(2); J.Hd.position.y = -0.41;   /* c1604: 머리 2배 (머리 가운데를 축으로) */
    c.fx2 = [J.aL, J.aR].map((a) => { const o = new THREE.Object3D(); o.position.set(0, 0.33, 0); a.add(o); return o; }); c.fx2T = 0; c.fx2K = 'j'; if (chC) chC.u2.push(c);
""")
# 박격포2 — 큰 포구 · 양옆 배기관 불꽃
rep("    c.tc2 = true; chTc2Hp(c); chTc2Tint(c.mesh, {", """    { const V = c.hv; V.TG.scale.x = 1.6; V.mz.scale.setScalar(1.5);   /* c1604: 발사관 · 포구 크게 */
      c.fx2 = [-1, 1].map((sx) => { chTcPart(V.HG, new THREE.PlaneGeometry(0.1, 0.2), 0x1a0c06, sx * 0.43, 0.12, 80); chTcPart(V.HG, new THREE.PlaneGeometry(0.12, 0.04), 0xff6a1a, sx * 0.43, 0.22, 81); const o = new THREE.Object3D(); o.position.set(sx * 0.43, 0.24, 0); V.HG.add(o); return o; }); c.fx2T = 0; c.fx2K = 'h'; if (chC) chC.u2.push(c); }   // 양옆 배기관
    c.tc2 = true; chTc2Hp(c); chTc2Tint(c.mesh, {""")
# 건트럭2 — 양옆 발전기 · 지지직
rep("    car.zT = 5; if (chC) chC.t2.push(car);", """    car.zT = 5; if (chC) chC.t2.push(car);
    { const Lb = CAR_L * 0.78 * 0.85, W = CAR_W; car.fx2 = [-1, 1].map((sd) => { const mk = (r, col, y) => { const m = new THREE.Mesh(new THREE.CircleGeometry(r, 20).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ color: col })); m.position.set(-0.18 * Lb, y, sd * W * 0.52); m.renderOrder = -0.42; car.g.add(m); return m; };
      mk(0.2, 0x0f1a26, 0.01); mk(0.15, 0x2c4f6e, 0.011); const core = mk(0.08, 0x9ff0ff, 0.012); const o = new THREE.Object3D(); o.position.set(-0.18 * Lb, 0.3, sd * W * 0.52); car.g.add(o); o.core = core; return o; }); car.fx2T = 0; }   /* c1604: 양옆 전기 발전기 */""")
rep("    if (!live) return;\n    for (let i = C.t2.length", """    { const w = new THREE.Vector3();   /* c1604: 2단 이펙트 — 건잭 주먹 끝 노란 파장 · 박격포 배기관 불꽃 · 건트럭 발전기 지지직 */
      for (let i = C.u2.length - 1; i >= 0; i--) { const c = C.u2[i]; if (c.kind !== 'citizen' || !(c.hp > 0) || !bodies.includes(c)) { C.u2.splice(i, 1); continue; } if ((c.fx2T -= dt) > 0 || !onView(c.foot.x, c.foot.z, 3)) continue; c.fx2T = c.fx2K === 'j' ? 0.09 : 0.06;
        for (const o of c.fx2) { o.getWorldPosition(w); if (c.fx2K === 'j') puff(w.x, w.y, w.z, Math.random() < 0.5 ? 0xffe14a : 0xfff4a8, 0.9, rand(0.5, 0.9), rand(0.3, 0.5), rand(-0.3, 0.3), rand(0.4, 0.9), rand(-0.3, 0.3), 0.85, 0); else puff(w.x, w.y, w.z, Math.random() < 0.5 ? 0xff5a10 : 0xffb020, 1, rand(0.6, 1.1), rand(0.3, 0.5), rand(-0.2, 0.2), rand(1.5, 2.6), rand(-0.2, 0.2), 0.9, 0); } }
      for (const car of C.t2) { if (!car.fx2 || (car.fx2T -= dt) > 0) continue; car.fx2T = 0.12; if (!onView(car.x, car.z, 3)) continue;
        for (const o of car.fx2) { o.core.material.color.setHex(Math.random() < 0.5 ? 0xffffff : 0x6fe0ff); if (Math.random() < 0.7) { o.getWorldPosition(w); const a = Math.random() * 6.2832, P = [], n = 4; for (let k = 0; k <= n; k++) { const f = k / n, j = k && k < n ? 0.12 : 0; P.push(new THREE.Vector3(w.x + Math.cos(a) * 0.7 * f + rand(-j, j), w.y + rand(-j, j), w.z + Math.sin(a) * 0.7 * f + rand(-j, j))); }
          const m = new THREE.Line(new THREE.BufferGeometry().setFromPoints(P), new THREE.LineBasicMaterial({ color: 0xbff4ff, transparent: true, opacity: 1, depthTest: false, depthWrite: false })); m.renderOrder = 6; scene.add(m); C.bolt.push({ m, t: 0.15 }); } } } }
    if (!live) return;
    for (let i = C.t2.length""")
rep("fz: [], t2: [], bolt: [] /* c1603 */,", "fz: [], t2: [], bolt: [], u2: [] /* c1603 · c1604 */,")
pathlib.Path('c1604_patch.py').write_text('C1604_R = ' + repr(R) + '\n')
print('GEN_OK', len(R))
