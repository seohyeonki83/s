import pathlib
s = pathlib.Path('c1555.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
a = s.index("    if (car.gbike) {                           // c1555"); b = s.index("    if (car.gt && !car.gbike) {")
rep(s[a:b], """    if (car.gbike) {                           // c1556: 건바이크 — 작고 단순한 군용 차 (건트럭 색 · 몸통 하나 · 앞 창 · 위에 도는 총구)
      tg.visible = false; K[0].visible = false; const Lb = CAR_L * 0.78 * 0.85, W = CAR_W;
      const rr = (l, w, x, col, o) => { const c = 0.12, L = l * Lb, Wd = w * W, S = new THREE.Shape(); S.moveTo(-L / 2 + c, -Wd / 2); S.lineTo(L / 2 - c, -Wd / 2); S.lineTo(L / 2, -Wd / 2 + c); S.lineTo(L / 2, Wd / 2 - c); S.lineTo(L / 2 - c, Wd / 2); S.lineTo(-L / 2 + c, Wd / 2); S.lineTo(-L / 2, Wd / 2 - c); S.lineTo(-L / 2, -Wd / 2 + c); S.closePath(); const m = new THREE.Mesh(new THREE.ShapeGeometry(S).rotateX(-Math.PI / 2), carMat(col)); m.position.set(x * Lb, 0.004 + o * 0.0005, 0); m.renderOrder = -0.435 + o * 0.001; car.g.add(m); return m; };
      for (const sd of [-1, 1]) for (const wx of [-0.3, 0.3]) { const m = new THREE.Mesh(new THREE.PlaneGeometry(0.3 * Lb, 0.16).rotateX(-Math.PI / 2), carMat(0x111210)); m.position.set(wx * Lb, 0.0035, sd * W * 0.47); m.renderOrder = -0.437; car.g.add(m); }   // 바퀴 넷
      rr(0.92, 0.9, 0, 0x1b1d16, 0); rr(0.86, 0.82, 0, 0x4b5a2c, 1);   // 몸통 테 · 몸통
      rr(0.12, 0.66, 0.33, 0x8fc3dc, 2);   // 앞 창
      const vg = new THREE.Group(); vg.position.set(-0.12 * Lb, 0, 0); car.g.add(vg); car.vg = vg;   // 도는 총구
      const dk = (r, col, o) => { const m = new THREE.Mesh(new THREE.CircleGeometry(r, 22).rotateX(-Math.PI / 2), carMat(col)); m.position.y = 0.008 + o * 0.0005; m.renderOrder = -0.425 + o * 0.001; vg.add(m); };
      dk(0.22, 0x1b1d16, 0); dk(0.17, 0x6b7a44, 1); { const m = new THREE.Mesh(new THREE.PlaneGeometry(0.4, 0.1).rotateX(-Math.PI / 2), carMat(0x1b1d16)); m.position.set(0.3, 0.0095, 0); m.renderOrder = -0.422; vg.add(m); }   // 받침 · 총열
    }
""")
rep("0.75 * (car.gbike ? 0.8 : 1) /* c1205", "0.75 * (car.gbike ? 0.8 * 1.3 /* c1556: 1.3배 */ : 1) /* c1205", 2)
rep("B = CH_GT_BACK * (car.gbike ? 0.8 : 1)", "B = CH_GT_BACK * (car.gbike ? 0.8 * 1.3 : 1)")
rep("if (car.gbike) { car.kw *= 0.8; car.kl *= 0.8;", "if (car.gbike) { car.kw *= 0.8 * 1.3; car.kl *= 0.8 * 1.3;")
rep("if (CH_TYPEC) chTcSafes();", "if (CH_TYPEC) { chTcSafes(); chTcOutSafes(); }")
rep("  function chTcSafes() {", """  function chTcOutSafes() {                     // c1556: 구역마다 건물 밖 빈 땅에 보물상자 하나 — 무기나 장비 랜덤
    const W = CH_TC_W, Q = CH_TC_B;
    for (const sx of [-1, 1]) for (const sz of [-1, 1]) {
      const x0 = sx > 0 ? W : -Q, x1 = sx > 0 ? Q : -W, z0 = sz > 0 ? W : -Q, z1 = sz > 0 ? Q : -W;
      for (let t = 0; t < 900; t++) { const m = t < 300 ? 1.6 : t < 600 ? 1.1 : 0.7, x = rand(x0 + 1.4, x1 - 1.4), z = rand(z0 + 1.4, z1 - 1.4), ok = (dx, dz) => !spaceOf(x + dx, z + dz) && freeSpot(x + dx, z + dz, null);
        if (!ok(0, 0) || !ok(m, 0) || !ok(-m, 0) || !ok(0, m) || !ok(0, -m) || chSwNear(x, z, 2, chSwA).some((o) => Math.hypot(o.foot.x - x, o.foot.z - z) < 2)) continue;
        const S = { x0: x - 2, x1: x + 2, z0: z - 2, z1: z + 2, out: true }; addSafe(S); const s = S.safe; s.B = null; s.room = null; const P = CH_ITEMS.filter((k) => !chFull(k)); s.loot = P.length ? P[Math.floor(Math.random() * P.length)] : null; s.dud = !s.loot; break; }
    }
  }
  function chTcSafes() {""")
pathlib.Path('c1556_patch.py').write_text('C1556_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
