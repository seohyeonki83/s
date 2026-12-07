import pathlib
s = pathlib.Path('c1133.mjs').read_text()
OLD_START = "    if (car.gt) {                              // c617: 건트럭"
i = s.index(OLD_START); j = s.index("\n    }\n", i) + len("\n    }\n")
old = s[i:j]; assert s.count(old) == 1
new = r"""    if (car.gt) {                              // c1134: 건트럭 새 디자인 — 군용 트럭 · 앞 운전석(보닛 · 그릴 · 전조등 · 창 보호대) · 뒤 짐칸(모래주머니로 둘러싼 터렛 자리 · 탄약 상자) · 굵은 바퀴 6개 · 위장 무늬
      tg.visible = false; const Lb = CAR_L * 0.78 * 0.85, W = CAR_W, tz = -CH_GT_BACK / (CH_TK_K * 0.8 * 0.9);   // tz = 터렛 자리 (짐칸 가운데)
      const mc = (r, x, z, col, o, sx = 1, sz = 1) => { const m = new THREE.Mesh(new THREE.CircleGeometry(r, 18).rotateX(-Math.PI / 2), carMat(col)); m.scale.set(sx, 1, sz); m.position.set(x, 0.004 + o * 0.0005, z); m.renderOrder = -0.435 + o * 0.001; return m; };
      for (const sd of [-1, 1]) for (const wx of [-0.4, -0.12, 0.36]) {   // 바퀴 — 타이어 · 홈 · 휠
        car.g.add(mg(0.31, 0.2, wx * Lb, sd * (W / 2 + 0.01), 0x111210, -12));
        for (const k of [-1, 0, 1]) car.g.add(mg(0.035, 0.2, wx * Lb + k * 0.09, sd * (W / 2 + 0.01), 0x2a2b27, -11));
        car.g.add(mg(0.1, 0.05, wx * Lb, sd * (W / 2 + 0.06), 0x6b6f5e, -10));
      }
      car.g.add(mg(Lb * 0.98, W * 0.98, 0, 0, 0x22251a, -8));   // 차대 그림자
      // 짐칸 (뒤)
      const bx = -Lb * 0.17, bl = Lb * 0.62;
      car.g.add(mg(bl, W * 0.94, bx, 0, 0x2f3a1d, 0), mg(bl - 0.08, W * 0.94 - 0.08, bx, 0, 0x4b5a2c, 1));   // 짐칸 테 · 바닥
      for (let k = -3; k <= 3; k++) car.g.add(mg(bl - 0.1, 0.018, bx, k * W * 0.12, 0x3e4b24, 2));   // 바닥 골
      car.g.add(mg(0.05, W * 0.94, bx - bl / 2 + 0.025, 0, 0x2a3319, 3), mg(0.05, W * 0.94, bx + bl / 2 - 0.025, 0, 0x2a3319, 3));   // 앞뒤 판
      for (let k = 0; k < 10; k++) { const a = k / 10 * Math.PI * 2; car.g.add(mc(0.075, tz + Math.cos(a) * 0.26, Math.sin(a) * 0.26, k % 2 ? 0xb5a37a : 0xa8956a, 4, 1.25, 0.85)); }   // 모래주머니 고리
      car.g.add(mc(0.21, tz, 0, 0x2b3019, 5));   // 터렛 받침
      car.g.add(mg(0.13, 0.17, bx - bl / 2 + 0.13, -W * 0.3, 0x6d5a2e, 4), mg(0.11, 0.15, bx - bl / 2 + 0.13, -W * 0.3, 0x8a7440, 5), mg(0.13, 0.17, bx - bl / 2 + 0.13, W * 0.3, 0x6d5a2e, 4), mg(0.11, 0.15, bx - bl / 2 + 0.13, W * 0.3, 0x8a7440, 5));   // 탄약 상자
      car.g.add(mc(0.1, bx - bl / 2 - 0.02, 0, 0x111210, 3), mc(0.05, bx - bl / 2 - 0.02, 0, 0x4a4d40, 4));   // 뒤 스페어 타이어
      // 운전석 (앞)
      const cx = Lb * 0.27, cl = Lb * 0.24;
      car.g.add(mg(cl, W * 0.9, cx, 0, 0x3b4723, 0), mg(cl - 0.06, W * 0.9 - 0.06, cx - 0.01, 0, 0x5a6b33, 1));   // 지붕
      car.g.add(mg(0.06, W * 0.7, cx + cl / 2 - 0.05, 0, 0x8fc3dc, 2), mg(0.012, W * 0.7, cx + cl / 2 - 0.05, 0, 0x1b1d16, 3));   // 앞 창 · 보호대
      car.g.add(mg(0.06, 0.012, cx + cl / 2 - 0.05, -W * 0.18, 0x1b1d16, 3), mg(0.06, 0.012, cx + cl / 2 - 0.05, W * 0.18, 0x1b1d16, 3));
      car.g.add(mg(0.05, 0.05, cx - cl / 2 + 0.06, -W * 0.36, 0x1b1d16, 2), mc(0.03, cx - cl / 2 + 0.06, -W * 0.36, 0x555a4a, 3));   // 배기통
      const hx = Lb * 0.43, hl = Lb * 0.14;
      car.g.add(mg(hl, W * 0.82, hx, 0, 0x4d5c2b, 0));   // 보닛
      for (let k = -2; k <= 2; k++) car.g.add(mg(hl * 0.7, 0.02, hx - 0.01, k * 0.08, 0x2f3a1d, 1));   // 보닛 통풍구
      car.g.add(mg(0.035, W * 0.86, Lb / 2 + 0.005, 0, 0x151612, 2));   // 범퍼 · 그릴
      for (const sd of [-1, 1]) car.g.add(mc(0.045, Lb / 2 - 0.01, sd * W * 0.34, 0xfff1b0, 3), mc(0.022, Lb / 2 - 0.01, sd * W * 0.34, 0xffffff, 4));   // 전조등
      // 위장 무늬 · 표식
      for (const [x, z, sx, sz, col] of [[-0.42, -0.28, 0.2, 0.12, 0x3a4520], [-0.05, 0.33, 0.16, 0.1, 0x6b6a3e], [0.3, -0.3, 0.12, 0.08, 0x3a4520], [0.46, 0.22, 0.1, 0.07, 0x6b6a3e]]) car.g.add(mc(1, x * Lb, z * W, col, 6, sx, sz));
      { const st = new THREE.Shape(), R0 = 0.11, R1 = 0.045; for (let k = 0; k < 10; k++) { const a = -Math.PI / 2 + k * Math.PI / 5, r = k % 2 ? R1 : R0; k ? st.lineTo(Math.cos(a) * r, Math.sin(a) * r) : st.moveTo(Math.cos(a) * r, Math.sin(a) * r); } const m = new THREE.Mesh(new THREE.ShapeGeometry(st).rotateX(-Math.PI / 2), carMat(0xe8e4d0)); m.rotation.y = Math.PI / 2; m.position.set(cx, 0.0075, 0); m.renderOrder = -0.42; car.g.add(m); }   // 지붕 흰 별
    }
"""
R = [(old, new)]
pathlib.Path('c1134_patch.py').write_text('C1134_R = ' + repr(R) + '\n'); print('GEN_OK')
