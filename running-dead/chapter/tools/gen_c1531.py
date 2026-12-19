import pathlib
s = pathlib.Path('c1530.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
def between(a, b, new):
    assert s.count(a) == 1 and s.count(b) == 1, (s.count(a), s.count(b), a[:60])
    i = s.index(a); j = s.index(b, i); rep(s[i:j], new)

# ── 1. 중간 보스 — 건바이크 대신 건트럭 (능력치 건트럭 그대로 · 건바이크 코드는 남겨 둔다)
rep("if (u === 'b') chBossSpawn({ at: [x, z] }, 'gbike'); else if (u === 'j')",
    "if (u === 'b') chBossSpawn({ at: [x, z] }, 'gtruck') /* c1531: 건바이크 → 건트럭 (건바이크는 다른 데 쓴다) */; else if (u === 'j')")
rep("1 · 2 · 3번째에 중간 보스 하나 (건바이크 · 건잭 · 곡사포, 순서는 판마다 랜덤)", "1 · 2 · 3번째에 중간 보스 하나 (건트럭 · 건잭 · 박격포, 순서는 판마다 랜덤)")
rep("공장 1 · 2 · 3번째가 부서질 때 건바이크 · 건잭 · 곡사포가 랜덤 순서로 하나씩", "공장 1 · 2 · 3번째가 부서질 때 건트럭 · 건잭 · 박격포가 랜덤 순서로 하나씩")

# ── 2. 건잭 · 박격포 로봇 체력 = 건트럭과 같게
rep("const chTcBigHp = () => 0.7 * MY_DAMAGE * 9.5 * chGtHpK();   // 건잭 · 곡사포 로봇 체력 = 건트럭의 70%",
    "const chTcBigHp = () => MY_DAMAGE * 9.5 * chGtHpK();   // c1531: 건잭 · 박격포 로봇 체력 = 건트럭과 같게 (전: 70%)")

# ── 3. 건잭 새 디자인 (2배 크기)
JACK = r'''  // c1531: 건잭 새 디자인 — 전의 2.4배 크기 (몸 배율 1.5 → 3.6 = 2배 × 1.2) · 넓은 어깨에 큰 주먹을 늘어뜨린 격투 로봇. 체력 = 건트럭 · 미는 힘 = 불도저 · 속도 = 군인
  const CH_TC_JK_K = 3.6, CH_TC_JK_H = 0.78 /* 그림 키 (배율 전) */, CH_TC_JK_A = Math.PI - 0.16 /* 팔을 늘어뜨린 각 */;
  const chTcPoly = (P) => { const S = new THREE.Shape(); P.forEach(([x, y], i) => i ? S.lineTo(x, y) : S.moveTo(x, y)); S.closePath(); return new THREE.ShapeGeometry(S); };
  function chTcPart(par, geo, mat, x, y, o) { const m = new THREE.Mesh(geo, typeof mat === 'number' ? chTcRmat(mat) : mat); m.position.set(x, y, o * 0.0002); par.add(m); return m; }   // 층은 깊이로 쌓는다 (그리는 순서는 몸과 같은 0 — 앞에 선 좀비가 로봇 전체를 가린다)
  function chTcJack(x, z) {
    const nm = chNoMix; chNoMix = true; const c = addCitizen(x, z, square(x, z), 'attacker'); chNoMix = nm;
    chVig(c); c.robot = true; chRobotAny = true; c.tcJack = true; if (chC) chC.dr.push({ c, w: true }) /* c1519: 죽으면 무기 */; c.hp = c.maxHp = chTcBigHp(); c.tcSpd = CH_TB_LD_SPD; c.dmgK = 1.5 / 0.759 / 3 /* 로봇이라 빠지는 배수를 되돌린다 · c1531: 데미지 3분의 1 — 실제 한 방 = 빨강 × 0.5 */;
    const K = CH_TC_JK_K, R = (w, h) => new THREE.PlaneGeometry(w, h), Ci = (r, n = 20) => new THREE.CircleGeometry(r, n);
    c.mesh.geometry = chREmpty; c.mesh.material.color.setHex(0x566371); c.baseCol = 0x566371; c.mesh.scale.setScalar(1);
    c.r = Math.min(1.5, BODY * K * CH_UK) /* 몸끼리 부딪히는 반지름 */; c.wr = BODY * 1.5 * CH_UK /* 벽 · 문은 예전 크기로 지난다 — 집 문(2.3칸)에 끼지 않게 */; c.jkR = c.r - BODY * 1.5 * CH_UK /* 커진 만큼 더 멀리서 닿는다 */; c.halfH = CH_TC_JK_H * K / 2;
    if (c.stick) { c.mesh.remove(c.stick); c.stick = null; }
    const G = new THREE.Group(); G.scale.setScalar(K); G.position.y = -c.halfH; c.mesh.add(G);   // 원점 = 발
    const B = new THREE.Group(); let o = 0; const P = (par, geo, mat, x0, y0) => chTcPart(par, geo, mat, x0, y0, o++);
    { const sh = P(G, Ci(1, 28), new THREE.MeshBasicMaterial({ color: 0x000000, transparent: true, opacity: 0.22, depthTest: false, depthWrite: false }), 0, 0.015); sh.scale.set(0.46, 0.09, 1); }   // 그림자
    const foot = (sx) => { const g = new THREE.Group(); g.position.set(sx * 0.14, 0, 0); G.add(g);
      P(g, R(0.11, 0.15), 0x2a3138, 0, 0.125); P(g, chTcPoly([[-0.1, 0], [0.1, 0], [0.085, 0.07], [-0.085, 0.07]]), 0x14181c, 0, 0); P(g, R(0.13, 0.02), 0x3d4752, 0, 0.055); return g; };
    const fL = foot(-1), fR = foot(1);
    G.add(B);
    for (const sx of [-1, 1]) { P(B, R(0.06, 0.2), 0x23292f, sx * 0.17, 0.66); P(B, R(0.085, 0.03), 0x101318, sx * 0.17, 0.765); }   // 배기관
    P(B, R(0.34, 0.08), 0x191d22, 0, 0.19);   // 골반
    P(B, chTcPoly([[-0.215, 0.145], [0.215, 0.145], [0.33, 0.5], [0.26, 0.605], [-0.26, 0.605], [-0.33, 0.5]]), 0x14181c, 0, 0);   // 몸통 테두리
    P(B, chTcPoly([[-0.19, 0.17], [0.19, 0.17], [0.3, 0.495], [0.245, 0.58], [-0.245, 0.58], [-0.3, 0.495]]), c.mesh.material, 0, 0);   // 몸통 (원래 재질 — 맞으면 깜빡인다)
    P(B, chTcPoly([[-0.275, 0.47], [0.275, 0.47], [0.235, 0.565], [-0.235, 0.565]]), 0x74818f, 0, 0);   // 가슴 윗판
    P(B, chTcPoly([[-0.165, 0.19], [0.165, 0.19], [0.2, 0.3], [-0.2, 0.3]]), 0x434e5a, 0, 0);   // 배 장갑
    for (let i = 0; i < 3; i++) P(B, R(0.13, 0.016), 0x14181c, 0, 0.215 + i * 0.03);   // 방열 틈
    for (const sx of [-1, 1]) P(B, chTcPoly([[0.105, 0.33], [0.225, 0.33], [0.26, 0.44], [0.14, 0.44]].map(([x0, y0]) => [x0 * sx, y0])), 0x4a5562, 0, 0);   // 가슴 옆판
    P(B, Ci(0.082, 24), 0x14181c, 0, 0.385); const core = P(B, Ci(0.06, 24), 0xff9a1f, 0, 0.385); P(B, Ci(0.03, 16), 0xffe6a8, 0, 0.385);   // 가슴 동력로
    P(B, chTcPoly([[-0.105, 0.56], [0.105, 0.56], [0.12, 0.64], [0.075, 0.69], [-0.075, 0.69], [-0.12, 0.64]]), 0x14181c, 0, 0);   // 머리
    P(B, chTcPoly([[-0.085, 0.575], [0.085, 0.575], [0.1, 0.635], [0.065, 0.672], [-0.065, 0.672], [-0.1, 0.635]]), 0x2c343c, 0, 0);
    P(B, R(0.15, 0.036), 0xffb020, 0, 0.625); P(B, R(0.05, 0.012), 0xfff0c0, -0.035, 0.632);   // 눈 띠
    const arm = (sx) => { const g = new THREE.Group(); g.position.set(sx * 0.3, 0.5, 0); g.rotation.z = -sx * CH_TC_JK_A; B.add(g);
      P(g, R(0.075, 0.2), 0x1d2228, 0, 0.1); P(g, R(0.026, 0.2), 0x8793a0, 0, 0.1);   // 위팔 (피스톤)
      P(g, chTcPoly([[-0.085, 0.15], [0.085, 0.15], [0.11, 0.345], [-0.11, 0.345]]), 0x14181c, 0, 0); P(g, chTcPoly([[-0.066, 0.168], [0.066, 0.168], [0.09, 0.33], [-0.09, 0.33]]), 0x5f6c7a, 0, 0);   // 아래팔
      P(g, R(0.19, 0.034), 0xf2c21c, 0, 0.318); for (const k of [-1, 0, 1]) { const m = P(g, R(0.022, 0.046), 0x14181c, k * 0.06, 0.318); m.rotation.z = 0.6; }   // 손목 경고 띠
      P(g, chRRect(0.118, 0.093, 0.03), 0x101318, 0, 0.415); P(g, chRRect(0.1, 0.075, 0.025), 0x97a3b1, 0, 0.415); P(g, R(0.19, 0.036), 0xcbd4de, 0, 0.462); for (const k of [-1, 0, 1]) P(g, R(0.012, 0.05), 0x4a5562, k * 0.05, 0.455);   // 주먹
      return g; };
    const aL = arm(-1), aR = arm(1);
    for (const sx of [-1, 1]) { P(B, Ci(0.128, 24), 0x14181c, sx * 0.3, 0.515); P(B, Ci(0.106, 24), 0x3f4954, sx * 0.3, 0.515); P(B, R(0.15, 0.03), 0xf2c21c, sx * 0.3, 0.555); P(B, Ci(0.03, 12), 0xa7b2bf, sx * 0.3, 0.49); }   // 어깨
    c.stick = aR; c.jk = { G, B, fL, fR, aL, aR, core, ph: Math.random() * 6, pf: 0, up: null, w: 0, w0: 0, sx: 1, lg: false, hit: false };
    return chTcSet(c, 'jack');
  }
  function chTcJackPose(b, dt) {                // 걸음 (좌우로 뒤뚱뒤뚱 · 발 번갈아 · 팔 흔들) · 주먹 (때리기 직전에 상대 쪽 팔을 치켜들었다가 내리꽂는다)
    const J = b.jk, sp = Math.min(1, b.vel.length() / 2), A = CH_TC_JK_A;
    if (sp > 0.05) J.ph += dt * (2 + 5.5 * sp); const s = Math.sin(J.ph) * sp;   // 뒤뚱뒤뚱 — 한 발을 들 때마다 몸이 딛는 발 쪽으로 기운다
    J.B.rotation.z = -s * 0.075; J.B.position.x = s * 0.02; J.B.position.y = Math.abs(s) * 0.018;
    J.fL.position.y = Math.max(0, s) * 0.055; J.fL.rotation.z = Math.max(0, s) * 0.22; J.fR.position.y = Math.max(0, -s) * 0.055; J.fR.rotation.z = -Math.max(0, -s) * 0.22;
    const foe = b.state === 'fight' && b.locked && b.foe ? b.foe : null, lg = b.lungeT >= 0; let w = 0, ext = 1;
    if (lg) { const q = b.lungeT / LUNGE_IN; if (!J.lg) { J.lg = true; J.hit = false; J.w0 = Math.max(J.w, 0.55); J.sx = b.lungeX >= 0 ? 1 : -1; }
      if (q < 1) { w = J.w0 * (1 - q * q); ext = 1 + 0.25 * q * q; }   // 내리꽂는다 — 닿는 순간 팔이 쭉 나온다
      else { ext = 1 + 0.25 * Math.max(0, 1 - (b.lungeT - LUNGE_IN) / LUNGE_OUT); if (!J.hit) { J.hit = true; const hx = b.foot.x + b.lungeX * (b.r + 0.4), hz = b.foot.z + b.lungeZ * (b.r + 0.4); for (let i = 0; i < 5; i++) { const q2 = i / 5 * Math.PI * 2 + Math.random(); puff(hx, 0.15, hz, 0xb9b09c, 0.25, 0.85, 0.4, Math.cos(q2) * 1.5, 0.4, Math.sin(q2) * 1.5, 0.5); } } } }
    else { J.lg = false; if (foe && b.atkT < 0.35) { w = chTcHwSm(1 - Math.max(0, b.atkT) / 0.35); J.sx = foe.foot.x >= b.foot.x ? 1 : -1; } w = J.w + (w - J.w) * Math.min(1, dt * 14); }
    J.w = w;
    let rl = A - s * 0.2, rr = -A - s * 0.2, kl = 1, kr = 1;
    if (J.sx > 0) { rr = -A + (A - 0.9) * w; kr = ext; } else { rl = A - (A - 0.9) * w; kl = ext; }   // 치켜든 각 = 바깥 위쪽
    J.aL.rotation.z = rl; J.aR.rotation.z = rr; J.aL.scale.y = kl; J.aR.scale.y = kr;
    { const up = lg ? (J.sx > 0 ? J.aR : J.aL) : null; if (J.up !== up) { if (J.up) J.up.traverse((m) => { if (m.isMesh) m.renderOrder = 0; }); if (up) up.traverse((m) => { if (m.isMesh) m.renderOrder = 5.5; }); J.up = up; } }   // 때리는 팔은 맞는 상대(나 = 5) 위에 그린다
    J.core.scale.setScalar(1 + 0.08 * Math.sin(clock * 6));
    if (sp > 0.3 && (J.pf -= dt) <= 0) { J.pf = rand(0.16, 0.3); if (onView(b.foot.x, b.foot.z, 2)) { const X = (Math.random() < 0.5 ? -1 : 1) * 0.17 * CH_TC_JK_K, Y = 0.79 * CH_TC_JK_K; puff(b.foot.x + X, UP.y * Y, b.foot.z + UP.z * Y, 0x8f959b, 0.18, 0.55, 0.6, rand(-0.2, 0.2), 0.9, 0, 0.4); } }   // 배기 연기
  }
'''
between("  function chTcJack(x, z) {", "  function chTcJackSplash(a, v, dmg) {", JACK)
# 범위 공격 반지름은 전 크기 기준 그대로 (몸이 커졌다고 범위가 늘지 않게)
rep("const R = (MELEE + (a.r - BODY)) * 1.2 * 2 * 2, fx = v.foot.x - a.foot.x, fz = v.foot.z - a.foot.z, fl = Math.hypot(fx, fz) || 1, cs = Math.cos(35 * Math.PI / 180);",
    "const R = (MELEE + (BODY * 1.5 * CH_UK - BODY)) * 1.2 * 2 * 2 /* c1531: 범위는 전 크기 기준 그대로 */, fx = v.foot.x - a.foot.x, fz = v.foot.z - a.foot.z, fl = Math.hypot(fx, fz) || 1, cs = Math.cos(35 * Math.PI / 180);")
# 커진 몸 — 근접 거리 · 상대 고정 거리를 커진 반지름만큼 늘린다 (안 늘리면 몸끼리 막혀서 주먹이 안 닿는다)
rep("if (sees(c, z) && Math.hypot(z.foot.x - c.foot.x, z.foot.z - c.foot.z) <= GUARD_CLOSE) pick = false;",
    "if (sees(c, z) && Math.hypot(z.foot.x - c.foot.x, z.foot.z - c.foot.z) <= GUARD_CLOSE + (c.jkR || 0) /* c1531 */) pick = false;")
rep("if (d > MELEE || !chSameSp(z.space, c.space)) { steer(c.vel, toward(c, z.foot.x, z.foot.z, PANIC_SPEED * (c.soft ? CH_SOFT_MOVE : 1)), ACCEL * dt); return; }",
    "if (d > MELEE + (c.jkR || 0) /* c1531: 큰 건잭 */ || !chSameSp(z.space, c.space)) { steer(c.vel, toward(c, z.foot.x, z.foot.z, PANIC_SPEED * (c.soft ? CH_SOFT_MOVE : 1)), ACCEL * dt); return; }")
# 미는 힘 = 불도저 (차 8 × 무게 2 = 16)
rep("c.force = c.shR ? 8 /* c1387: 방패 로봇 = 덩치 변이 좀비 */ : c.state === 'lured'",
    "c.force = c.jkR ? 16 /* c1531: 건잭 미는 힘 = 불도저 (차 8 × 무게 2) */ : c.hv ? 16 /* c1531: 박격포 로봇 = 불도저 (땅에 박힌 동안은 아예 안 밀린다) */ : c.shR ? 8 /* c1387: 방패 로봇 = 덩치 변이 좀비 */ : c.state === 'lured'")
# 팔 · 걸음 모션
rep("if (b.stick) { const L = LUNGE_IN + LUNGE_OUT, u = b.lungeT >= 0 ? Math.min(1, b.lungeT / L) : -1; b.stick.rotation.z = u < 0 ? -0.5 : -0.5 + 2.6 * Math.sin(Math.PI * u); }",
    "if (b.jk) chTcJackPose(b, dt * chSlowK(b)) /* c1531: 건잭 걸음 · 주먹 */; else if (b.stick) { const L = LUNGE_IN + LUNGE_OUT, u = b.lungeT >= 0 ? Math.min(1, b.lungeT / L) : -1; b.stick.rotation.z = u < 0 ? -0.5 : -0.5 + 2.6 * Math.sin(Math.PI * u); }")
rep("b.mesh.position.x += b.lungeX * LUNGE * k;", "b.mesh.position.x += b.lungeX * LUNGE * k * (b.jkR ? 2 : 1) /* c1531: 큰 건잭은 더 깊이 들어간다 */;")
rep("b.mesh.position.z += b.lungeZ * LUNGE * k;", "b.mesh.position.z += b.lungeZ * LUNGE * k * (b.jkR ? 2 : 1);")
rep("b.icon.position.copy(b.foot).addScaledVector(UP, RADIUS * 2 + ICON_H * (big === 2 ? 1.1 : 0.6)",
    "b.icon.position.copy(b.foot).addScaledVector(UP, (b.jk ? b.halfH : RADIUS) /* c1531: 큰 건잭은 머리 위로 */ * 2 + ICON_H * (big === 2 ? 1.1 : 0.6)")

# ── 4. 박격포 로봇 — 네 다리 보행 로봇
HOW = r'''  // c1531: 박격포 로봇 새 디자인 — 네 다리로 걷는 보행 로봇 · 건트럭 크기 · 몸은 돌지 않는다. 체력 = 건트럭 · 속도 = 군인
  //   이동 = 다리를 둘씩 번갈아 재게 딛는다 (거미 걸음) · 시즈 = 몸을 낮추고 다리를 길게 뻗어 땅에 박는다 (쾅) · 발사 = 등의 발사관에서 똑바로 위로
  const CH_TC_HW_LG = [[-1, -1], [1, -1], [-1, 1], [1, 1]];   // 다리 넷 (좌우 · 뒤앞) — 0 · 3 / 1 · 2 가 한 조로 같이 딛는다
  const CH_TC_HW_BH = 0.66, CH_TC_HW_BHS = 0.5, CH_TC_HW_BHL = 0.34, CH_TC_HW_TL = 0.2, CH_TC_HW_TLS = 0.6;   // 몸 높이 (걷기 · 시즈 · 웅크림) · 발사관 길이 (접음 · 세움)
  const CH_TC_HW_K = 1.5;   // 그림 배율 (아래 길이들은 배율 전 값)
  const CH_TC_HW_FW = [1.0, 0.6], CH_TC_HW_FS = [1.5, 0.9];   // 발 자리 (몸 가운데에서 좌우 · 앞뒤) — 걷기 · 시즈
  const chTcHwUnit = new THREE.PlaneGeometry(1, 1), chTcHwTaper = chTcPoly([[-0.5, -0.5], [0.5, -0.2], [0.5, 0.2], [-0.5, 0.5]]);
  const chTcHwCrGeo = [0.55, 0.4, 0.3].map((l) => new THREE.PlaneGeometry(l, 0.05).translate(l / 2, 0, 0).rotateX(-Math.PI / 2));
  const chTcHwMY = () => (CH_TC_HW_BHS + (0.19 + CH_TC_HW_TLS) / UP.y) * CH_TC_HW_K;   // 발사관 끝 높이 (시즈)
  const chTcHwSm = (v) => { v = Math.max(0, Math.min(1, v)); return v * v * (3 - 2 * v); };
  function chTcHow(x, z) {
    const nm = chNoMix; chNoMix = true; const c = addCitizen(x, z, square(x, z), 'robot'); chNoMix = nm;
    if (c.aimGun) { c.mesh.remove(c.aimGun); c.aimGun = null; } if (c.tracer) c.tracer.visible = false;
    c.police = false; c.soldier = false; c.military = false; c.tcHow = true; c.hp = c.maxHp = chTcBigHp(); c.tcSpd = CH_TB_LD_SPD; c.noLure = true;
    c.mesh.geometry = chREmpty; c.mesh.material.color.setHex(0x5b6347); c.baseCol = 0x5b6347; c.mesh.scale.setScalar(1); c.r = 1.0; c.halfH = 1.0;
    const R = (w, h) => new THREE.PlaneGeometry(w, h), Ci = (r, n = 20) => new THREE.CircleGeometry(r, n), oct = (hx, hy, k) => chTcPoly([[-hx + k, -hy], [hx - k, -hy], [hx, -hy + k], [hx, hy - k], [hx - k, hy], [-hx + k, hy], [-hx, hy - k], [-hx, -hy + k]]);
    const G = new THREE.Group(), K = CH_TC_HW_K; G.scale.setScalar(K); G.position.y = -c.halfH; c.mesh.add(G);   // 원점 = 발 (화면에서) — 세상의 (dx · 높이 · dz) 는 여기서 (dx , 높이 × cos − dz × sin)
    let o = 0; const P = (par, geo, mat, x0, y0) => chTcPart(par, geo, mat, x0, y0, o++);
    const sh = P(G, Ci(1, 28), new THREE.MeshBasicMaterial({ color: 0x000000, transparent: true, opacity: 0.2, depthTest: false, depthWrite: false }), 0, 0);   // 그림자
    const leg = (i) => { const [sx, sz] = CH_TC_HW_LG[i], L = { sx, sz, x: x + sx * CH_TC_HW_FW[0] * K, z: z + sz * CH_TC_HW_FW[1] * K, y: 0, sw: -1, ax: 0, az: 0, ox: 0, oz: 0 };
      L.pad = P(G, Ci(1, 16), 0x15180f, 0, 0); L.pad.scale.set(0.12, 0.055, 1);
      L.rod = P(G, chTcHwTaper, 0xb3bab2, 0, 0); L.up = P(G, chTcHwUnit, 0x23281c, 0, 0); L.upH = P(G, chTcHwUnit, 0x6c7653, 0, 0); L.sl = P(G, chTcHwUnit, 0x23281c, 0, 0); L.slH = P(G, chTcHwUnit, 0x7d8862, 0, 0);
      L.kn = P(G, Ci(0.1), 0x191d13, 0, 0); L.kn2 = P(G, Ci(0.048, 12), 0xa3ab86, 0, 0); L.bt = P(G, Ci(0.062, 14), 0x15180f, 0, 0); return L; };
    const L0 = leg(0), L1 = leg(1);   // 뒷다리 — 몸 뒤에 그린다
    const HG = new THREE.Group(); G.add(HG);
    P(HG, oct(0.585, 0.335, 0.15), 0x191d13, 0, 0); P(HG, oct(0.545, 0.295, 0.13), c.mesh.material, 0, 0);   // 몸 (원래 재질 — 맞으면 깜빡인다)
    P(HG, oct(0.5, 0.09, 0.05), 0x485039, 0, -0.185);   // 아래 장갑
    P(HG, R(0.36, 0.05), 0xe2b21c, 0, -0.2); for (let k = -2; k <= 2; k++) { const m = P(HG, R(0.024, 0.044), 0x191d13, k * 0.075, -0.2); m.rotation.z = 0.6; }   // 경고 띠
    P(HG, oct(0.47, 0.105, 0.06), 0x76825b, 0, 0.165);   // 윗판
    P(HG, oct(0.18, 0.07, 0.03), 0x12150d, 0, -0.04); const eye = P(HG, Ci(0.043), 0xff2a2a, 0, -0.04); P(HG, Ci(0.015, 10), 0xffd0d0, -0.013, -0.027);   // 감지 눈
    for (const sx of [-1, 1]) { P(HG, R(0.06, 0.032), 0xffb020, sx * 0.27, -0.04); P(HG, R(0.1, 0.02), 0x2f3526, sx * 0.385, 0.02); P(HG, R(0.1, 0.02), 0x2f3526, sx * 0.385, -0.02); }   // 표시등 · 방열 틈
    for (const [sx, sz] of CH_TC_HW_LG) { const hy = -0.06 * UP.y + sz * 0.24 * UP.z; P(HG, Ci(0.09), 0x191d13, sx * 0.46, hy); P(HG, Ci(0.045, 12), 0x8d966f, sx * 0.46, hy); }   // 다리 축
    const TG = new THREE.Group(); TG.position.set(0, 0.19, 0); HG.add(TG);   // 발사관 — 시즈 때 위로 뽑혀 올라온다
    { const b0 = P(TG, Ci(0.22, 28), 0x191d13, 0, 0); b0.scale.y = 0.5; const b1 = P(TG, Ci(0.17, 28), 0x3b4230, 0, 0); b1.scale.y = 0.5; }
    const tb = [[0.27, 0x161a11, 0], [0.21, 0x4f583c, 0], [0.045, 0x8b956b, -0.055], [0.04, 0x394029, 0.07]].map(([w, col, x0]) => P(TG, new THREE.PlaneGeometry(w, 1).translate(0, 0.5, 0), col, x0, 0));
    const bd = [0.42, 0.8].map((f) => { const m = P(TG, R(0.3, 0.045), 0x161a11, 0, 0); m.userData.f = f; return m; });
    const mz = new THREE.Group(); TG.add(mz); { const m0 = P(mz, Ci(0.155, 24), 0xa3ab86, 0, 0); m0.scale.y = 0.55; const m1 = P(mz, Ci(0.108, 24), 0x080905, 0, 0); m1.scale.y = 0.55; }   // 포구
    const L2 = leg(2), L3 = leg(3);   // 앞다리 — 몸 앞에 그린다
    c.hv = { G, HG, TG, sh, eye, tb, bd, mz, L: [L0, L1, L2, L3], st: 'move', slam: false, rc: 0, wp: 0, cr: [] };
    c.hw = { st: 'move', t: 0, cd: 0, aim: false };
    chTcHowLook(c, 0);
    chC.hw.push(c); chC.dr.push({ c, w: true }) /* c1520: 죽으면 무기 (건트럭 · 건잭과 한 묶음) */; return chTcSet(c, 'how');
  }
  function chTcHwBone(m, ax, ay, bx, by, th) { const dx = bx - ax, dy = by - ay, l = Math.hypot(dx, dy) || 1e-3; m.position.x = (ax + bx) / 2; m.position.y = (ay + by) / 2; m.rotation.z = Math.atan2(dy, dx); m.scale.set(l, th, 1); }
  function chTcHowSlam(c) {                     // 다리 넷이 땅에 박힌다 — 쾅 (먼지 · 파편 · 금 · 흔들림)
    const V = c.hv; chShake(0.26, c.foot.x, c.foot.z); V.pin = [c.foot.x, c.foot.z];   // 박힌 동안은 이 자리에서 안 밀린다
    for (const L of V.L) { debris(L.x, L.z, 4, [0x6d6450, 0x3a3a32, 0x8a8370], 0.18, 3.4, 0.1);
      { const ring = chTbFlat(new THREE.RingGeometry(0.8, 1, 32).rotateX(-Math.PI / 2), 0xf2ead8, -0.18, 0.9); ring.position.set(L.x, 0.06, L.z); ring.scale.setScalar(0.2); scene.add(ring); chC.fx.push({ m: ring, t: 0, r: 1.1 }); }   // 발 충격파
      for (let i = 0; i < 7; i++) { const q = i / 7 * Math.PI * 2 + Math.random() * 0.5; puff(L.x, 0.1, L.z, i % 2 ? 0xcfc6b2 : 0xa69d8a, 0.22, rand(0.7, 1.0), rand(0.4, 0.6), Math.cos(q) * 1.7, 0.4, Math.sin(q) * 1.7, 0.6); }
      const g = new THREE.Group(), n = 5 + (Math.random() < 0.5 ? 1 : 0); for (let i = 0; i < n; i++) { const m = chTbFlat(chTcHwCrGeo[i % 3], 0x12110c, -0.29, 0.8); m.rotation.y = i / n * Math.PI * 2 + rand(-0.3, 0.3); g.add(m); }
      g.add(chTbFlat(new THREE.CircleGeometry(0.13, 12).rotateX(-Math.PI / 2), 0x12110c, -0.289, 0.85));
      g.position.set(L.x, 0.035, L.z); g.scale.setScalar(CH_TC_HW_K); scene.add(g); V.cr.push(g); }
  }
  function chTcHowPin() {                       // 다리가 땅에 박혀 있는 동안은 밀려도 · 맞아도 그 자리 (터렛을 붙박는 것과 같은 방식) — 자국만 남고 몸이 미끄러지지 않게
    if (!chC) return; for (const c of chC.hw) { const P = c.hv && c.hv.pin; if (!P) continue; c.foot.x = P[0]; c.foot.z = P[1]; c.vel.set(0, 0); c.knockT = 0; }
  }
  function chTcHowOff(c, fxOn) {                // 박힌 자국을 지운다 (다리를 뽑을 때 · 죽었을 때)
    const V = c.hv; if (!V) return; for (const g of V.cr) scene.remove(g); V.cr.length = 0; V.pin = null;
    if (fxOn) for (const L of V.L) for (let i = 0; i < 3; i++) puff(L.x + rand(-0.15, 0.15), 0.12, L.z + rand(-0.15, 0.15), 0xb9b09c, 0.2, 0.6, 0.4, rand(-0.5, 0.5), 0.5, rand(-0.5, 0.5), 0.5);
  }
  function chTcHowLook(c, dt) {                 // 다리 · 몸 · 발사관 그림 (걷기 · 시즈 · 풀기)
    const V = c.hv, H = c.hw, C = UP.y, S = -UP.z, K = CH_TC_HW_K, bx = c.foot.x, bz = c.foot.z, sm = chTcHwSm, FW = CH_TC_HW_FW, FS = CH_TC_HW_FS;
    if (V.st !== H.st) {                        // 상태가 바뀌는 순간
      if (H.st === 'siege') { for (const L of V.L) { L.ox = Math.max(-1.9, Math.min(1.9, (L.x - bx) / K)); L.oz = Math.max(-1.3, Math.min(1.3, (L.z - bz) / K)); L.sw = -1; } V.slam = false; }
      else if (H.st === 'un') chTcHowOff(c, true);
      else if (H.st === 'move') for (const L of V.L) { L.x = bx + L.sx * FW[0] * K; L.z = bz + L.sz * FW[1] * K; L.y = 0; L.sw = -1; }
      V.st = H.st;
    }
    let e = 0, bh = CH_TC_HW_BH, tl = CH_TC_HW_TL;
    const sp = Math.min(1, c.vel.length() / 2);
    if (H.st === 'move') {                      // 거미 걸음 — 발은 땅에 붙어 있다가 몸에서 멀어지면 조별로 번갈아 옮겨 딛는다
      const vx = c.vel.x, vz = c.vel.y, v = Math.hypot(vx, vz), thr = (v < 0.3 ? 0.12 : 0.3) * K, air = [false, false];
      for (let i = 0; i < 4; i++) if (V.L[i].sw >= 0) air[i === 0 || i === 3 ? 0 : 1] = true;
      for (let i = 0; i < 4; i++) { const L = V.L[i], g = i === 0 || i === 3 ? 0 : 1, tx = bx + L.sx * FW[0] * K + vx * 0.08, tz = bz + L.sz * FW[1] * K + vz * 0.08;
        if (L.sw >= 0) { L.sw += dt / 0.15; const u = Math.min(1, L.sw), q = u * u * (3 - 2 * u); L.x = L.ax + (tx - L.ax) * q; L.z = L.az + (tz - L.az) * q; L.y = Math.sin(Math.PI * u) * 0.3;
          if (L.sw >= 1) { L.sw = -1; L.x = tx; L.z = tz; L.y = 0; if (v > 1 && Math.random() < 0.5 && onView(tx, tz, 1)) puff(tx, 0.06, tz, 0xb9b09c, 0.12, 0.4, 0.3, rand(-0.3, 0.3), 0.3, rand(-0.3, 0.3), 0.35); } }
        else { const d = Math.hypot(tx - L.x, tz - L.z); if (d > 1.3 * K) { L.x = tx; L.z = tz; } else if (d > thr && (!air[1 - g] || d > 0.75 * K)) { L.sw = 0; L.ax = L.x; L.az = L.z; air[g] = true; } } }
      V.wp += dt * 22 * sp; bh += Math.sin(V.wp) * 0.02 * sp; V.HG.rotation.z = Math.sin(V.wp * 0.5) * 0.03 * sp;
    } else {
      let lift = 0;
      if (H.st === 'siege') { const t = H.t * 2 / CH_TC_HW_SIEGE;   // 0.3초 웅크림 → 다리를 들어 길게 뻗는다 → 1.2 ~ 1.32초 내리꽂는다 (쾅) → 몸을 받쳐 올린다 → 발사관이 선다
        e = sm((t - 0.3) / 0.8); lift = t < 1.2 ? sm((t - 0.2) / 0.3) * 0.7 : t < 1.32 ? 0.7 * (1 - Math.pow((t - 1.2) / 0.12, 2)) : 0;
        if (t < 1.32) bh += (CH_TC_HW_BHL - bh) * sm(t / 0.3);
        else { const q = Math.min(1, (t - 1.32) / 0.4), bo = 1 + 2.2 * Math.pow(q - 1, 3) + 1.2 * Math.pow(q - 1, 2); bh = CH_TC_HW_BHL + (CH_TC_HW_BHS - CH_TC_HW_BHL) * bo; if (!V.slam) { V.slam = true; chTcHowSlam(c); } }
        tl += (CH_TC_HW_TLS - tl) * sm((t - 1.5) / 0.45); }
      else if (H.st === 'arm') { e = 1; bh = CH_TC_HW_BHS; tl = CH_TC_HW_TLS; if (!V.slam) { V.slam = true; chTcHowSlam(c); } }
      else { const k = Math.min(1, H.t / CH_TC_HW_UN); e = 1 - sm(k); lift = Math.sin(Math.PI * k) * 0.35; bh = CH_TC_HW_BHS + (CH_TC_HW_BH - CH_TC_HW_BHS) * sm(k); tl = CH_TC_HW_TLS + (CH_TC_HW_TL - CH_TC_HW_TLS) * sm(k * 1.5); }
      for (const L of V.L) {
        if (H.st === 'siege') { L.x = bx + (L.ox + (L.sx * FS[0] - L.ox) * e) * K; L.z = bz + (L.oz + (L.sz * FS[1] - L.oz) * e) * K; }
        else { L.x = bx + L.sx * (FW[0] + (FS[0] - FW[0]) * e) * K; L.z = bz + L.sz * (FW[1] + (FS[1] - FW[1]) * e) * K; }
        L.y = lift; }
      V.HG.rotation.z = 0;
    }
    if (V.rc > 0) { const k = Math.pow(V.rc / 0.4, 2); tl *= 1 - 0.3 * k; bh -= 0.08 * k; V.rc -= dt; }   // 발사 반동
    V.HG.position.y = bh * C;
    for (const m of V.tb) m.scale.y = tl; for (const m of V.bd) m.position.y = tl * m.userData.f; V.mz.position.y = tl;
    V.sh.scale.set(0.6 + 0.22 * e, 0.22 + 0.08 * e, 1); V.sh.material.opacity = 0.2 + 0.1 * Math.max(0, Math.min(1, (CH_TC_HW_BH - bh) / (CH_TC_HW_BH - CH_TC_HW_BHL)));
    V.eye.scale.setScalar(H.st === 'arm' ? 1 + 0.3 * Math.abs(Math.sin(clock * 7)) : 1);
    const kh = 0.3 + 0.25 * e, sf = 0.92 - 0.37 * e;   // 무릎 높이 · 다리 겉통이 덮는 비율 (시즈 때 속대가 길게 나온다)
    for (const L of V.L) { const dx = (L.x - bx) / K, dz = (L.z - bz) / K, hx = L.sx * 0.46, hy = bh - 0.06, hz = L.sz * 0.24, kx = hx + (dx - hx) * 0.42 + L.sx * 0.06, ky = hy + kh + 0.5 * L.y, kz = hz + (dz - hz) * 0.42;
      const HY = hy * C - hz * S, KY = ky * C - kz * S, FY = L.y * C - dz * S, MX = kx + (dx - kx) * sf, MY = KY + (FY - KY) * sf;
      chTcHwBone(L.up, hx, HY, kx, KY, 0.15); chTcHwBone(L.upH, hx, HY, kx, KY, 0.06); chTcHwBone(L.rod, kx, KY, dx, FY, 0.085); chTcHwBone(L.sl, kx, KY, MX, MY, 0.17); chTcHwBone(L.slH, kx, KY, MX, MY, 0.07);
      L.kn.position.x = L.kn2.position.x = kx; L.kn.position.y = L.kn2.position.y = KY; L.bt.position.x = dx; L.bt.position.y = FY; L.pad.position.x = dx; L.pad.position.y = -dz * S; L.pad.visible = L.y < 0.03; }
  }
'''
between("  function chTcHow(x, z) {", "  function chTcHwPick(c) {", HOW)
rep("  // 곡사포 로봇 — 팔 없음 · 등에 발사관 · 체력 · 속도 = 건잭 · 사거리 = 저격수 · 근접 공격 없음\n", "  // 박격포 로봇 (전 이름: 곡사포 로봇) — 등에 발사관 · 체력 = 건트럭 · 속도 = 군인 · 사거리 = 저격수 · 근접 공격 없음\n")
rep("CH_TC_HW_H = 5 /* 포탄이 올라가는 높이 */;", "CH_TC_HW_H = 14 /* c1531: 포탄이 똑바로 솟는 높이 (전: 포물선 높이 5) */;")
rep("""    const k = H.st === 'siege' ? Math.min(1, H.t / CH_TC_HW_SIEGE) : H.st === 'arm' ? 1 : H.st === 'un' ? 1 - Math.min(1, H.t / CH_TC_HW_UN) : 0;   // 받침대가 펴지고 발사관이 선다
    c.hwS.visible = k > 0.01; c.hwS.position.set(c.foot.x, 0.04, c.foot.z); c.hwS.scale.setScalar(0.4 + 0.6 * k); c.hwT.rotation.z = -0.75 + 0.45 * k;
""", "    chTcHowLook(c, dt);   // c1531: 다리 · 몸 · 발사관 그림\n")
rep("{ scene.remove(c.hwS); C.hw.splice(i, 1); } }   // 죽은 곡사포 로봇 받침대", "{ chTcHowOff(c, false); C.hw.splice(i, 1); } }   // 죽은 박격포 로봇 — 땅에 박힌 자국을 지운다")

# 발사 — 똑바로 위로 솟았다가 조준점 위에서 똑바로 떨어진다
FLY = r'''  function chTcHwFly(S, dt) {
    S.t += dt; const a = Math.min(1, S.t / CH_TC_HW_AIM), sc = S.r * (2 - a);   // 3초 동안 줄어든다 — 가장 작아질 때 발사
    S.ret.scale.setScalar(sc); S.in0.scale.setScalar(S.r / sc); S.ret.children[1].material.opacity = 0.6 + 0.4 * Math.sin(clock * 12);
    if (!S.up && S.t >= CH_TC_HW_AIM) { S.up = true; const c = S.c, my = chTcHwMY(); if (c && c.kind === 'citizen' && c.hp > 0 && bodies.includes(c)) { S.sx = c.foot.x; S.sz = c.foot.z; if (c.hv) c.hv.rc = 0.4; }   // 발사 — 쾅 (불꽃 · 연기 · 반동) · c1531: 똑바로 위로
      for (let i = 0; i < 10; i++) { const q = i / 10 * Math.PI * 2; puff(S.sx, my, S.sz, 0xd8d2c4, 0.3, 1.2, 0.6, Math.cos(q) * 1.5, 0.5, Math.sin(q) * 1.5, 0.65); puff(S.sx + Math.cos(q) * 0.7, 0.15, S.sz + Math.sin(q) * 0.7, 0xb9b09c, 0.3, 1.1, 0.7, Math.cos(q) * 2.2, 0.3, Math.sin(q) * 2.2, 0.5, 0.04); }   // 포구 연기 · 바닥 먼지
      puff(S.sx, my + 0.15, S.sz, 0xffd060, 0.6, 1.5, 0.2, 0, 1.5, 0, 1); puff(S.sx, my + 0.5, S.sz, 0xfff3c0, 0.3, 0.9, 0.14, 0, 3, 0, 1); chSparks(S.sx, S.sz, 8, my, 0.8); chShake(0.12, S.sx, S.sz);
      const g = new THREE.Group(), M = (geo, col, x0, y0, o) => { const m = new THREE.Mesh(geo, chTcRmat(col)); m.position.set(x0, y0, o * 0.001); m.renderOrder = UI - 1 + o * 0.001; g.add(m); return m; };
      M(new THREE.PlaneGeometry(0.34, 0.1), 0x15180f, 0, -0.2, 0); M(new THREE.CircleGeometry(0.15, 16).scale(0.8, 1.7, 1), 0x1a1c18, 0, 0, 1); M(new THREE.CircleGeometry(0.1, 14).scale(0.75, 1.5, 1), 0x6d7260, -0.02, 0.03, 2); M(new THREE.PlaneGeometry(0.2, 0.05), 0xd23a2a, 0, 0.1, 3);   // 날개 · 몸 · 밝은 면 · 빨간 띠
      S.fl = M(new THREE.CircleGeometry(0.11, 12).scale(0.8, 2, 1), 0xffb030, 0, -0.42, 4);   // 꽁무니 불꽃 (올라갈 때만)
      scene.add(g); S.shell = g; S.my = my; }
    if (S.shell) { const u = Math.min(1, (S.t - CH_TC_HW_AIM) / CH_TC_HW_FLY), g = S.shell, H = CH_TC_HW_H;   // c1531: 똑바로 위로 솟아 작아지며 사라졌다가 (0 ~ 0.42) 조준점 위에서 똑바로 떨어진다 (0.55 ~ 1)
      g.quaternion.copy(camera.quaternion);
      if (u < 0.5) { const v = Math.min(1, u / 0.42); g.position.set(S.sx, S.my + H * Math.pow(v, 1.7), S.sz); g.scale.setScalar(1 - 0.85 * v); g.visible = v < 1; S.fl.visible = true; }
      else { const v = Math.max(0, (u - 0.55) / 0.45); g.position.set(S.x, 0.4 + H * (1 - v * v), S.z); g.rotateZ(Math.PI); g.scale.setScalar(0.15 + 0.85 * v * v); g.visible = u >= 0.55; S.fl.visible = false; }
      if (g.visible && u < 1 && Math.random() < 0.6) puff(g.position.x, g.position.y + (u < 0.5 ? -0.5 : 0.5) * g.scale.x, g.position.z, 0xbdb6a6, 0.18 * g.scale.x, 0.5 * g.scale.x, 0.35, 0, 0, 0, 0.5); }
    if (S.t >= CH_TC_HW_AIM + CH_TC_HW_FLY) { chTcHwHit(S); return true; }
    return false;
  }
'''
between("  function chTcHwFly(S, dt) {", "  function chTcHwHit(S) {", FLY)

# ── 5. 벽 · 문 반지름 (wr) — 몸이 커도 벽과 문은 따로 정한 크기로 지난다 (건잭)
rep("""    const m = b.r + 0.5;                      // 걸음 전·후 자리를 감싼 네모에 걸치는 건물 벽만 본다 (지도가 커져서, v121)""",
    """    const R = b.wr || b.r /* c1531: 벽 반지름 */, m = R + 0.5;                      // 걸음 전·후 자리를 감싼 네모에 걸치는 건물 벽만 본다 (지도가 커져서, v121)""")
rep("""      if (d >= b.r) continue;
      if (d < 1e-6) { dx = b.px - cx; dz = b.pz - cz; d = Math.hypot(dx, dz); if (d < 1e-6) continue; }   // 벽 선 위면 걸음 전 자리 쪽으로
      b.foot.x = cx + dx / d * b.r;
      b.foot.z = cz + dz / d * b.r;""",
    """      if (d >= R) continue;
      if (d < 1e-6) { dx = b.px - cx; dz = b.pz - cz; d = Math.hypot(dx, dz); if (d < 1e-6) continue; }   // 벽 선 위면 걸음 전 자리 쪽으로
      b.foot.x = cx + dx / d * R;
      b.foot.z = cz + dz / d * R;""")
rep("const DH = (D.w || DOOR) / 2, lim = Math.max(0, DH - (b.r || BODY) - 0.1), a = Math.max(-lim, Math.min(lim, along));",
    "const DH = (D.w || DOOR) / 2, lim = Math.max(0, DH - (b.wr || b.r || BODY) - 0.1), a = Math.max(-lim, Math.min(lim, along));")
rep("{ const lim = Math.max(0, DH - (b.r || BODY) - 0.1), a = Math.max(-lim, Math.min(lim, al));", "{ const lim = Math.max(0, DH - (b.wr || b.r || BODY) - 0.1), a = Math.max(-lim, Math.min(lim, al));")
rep("const px = b.foot.x, pz = b.foot.z, pad = GAP + 0.05, m = (b.r || BODY) + 0.35;", "const px = b.foot.x, pz = b.foot.z, pad = GAP + 0.05, m = (b.wr || b.r || BODY) + 0.35;")

rep("chTcClamp(car, car, 0.6, true); }   /* c1527: 십자 맵 밖으로 못 나간다 */", "chTcClamp(car, car, 0.6, true); chTcHowPin() /* c1531: 박힌 박격포 로봇 */; }   /* c1527: 십자 맵 밖으로 못 나간다 */")

# ── 6. 건잭 공격 속도 절반 (때리는 간격 2배)
rep("c.atkT = HIT_EVERY / (CHAPTER && !c.police ? 1.15 : 1) /* c732: 노랑 · 주황 · 빨강 15% 빠르게 */; }",
    "c.atkT = HIT_EVERY / (CHAPTER && !c.police ? 1.15 : 1) /* c732: 노랑 · 주황 · 빨강 15% 빠르게 */ * (c.tcJack ? 2 /* c1531: 건잭 공격 속도 절반 */ : 1); }", 3)

# ── 7. 서브 미션 — 동료 30마리 (난이도 공통)
rep("const CH_TC_ALLY = { e: 20, n: 30, h: 40 } /* c1515: 타입 C 서브 미션 — 동료 모으기 */", "const CH_TC_ALLY = { e: 30, n: 30, h: 30 } /* c1531: 30마리 (전: 20 · 30 · 40) · c1515: 타입 C 서브 미션 — 동료 모으기 */")

# ── 8. 방패 군인 — 체력 2배 더 · 훈련병 2명이 늘 뒤따른다 · 몽둥이 + 방패를 늘 같이 든다 · 때리면 경찰 넉백
rep("const hp = c.maxHp * (sh ? 2 : 1);", "const hp = c.maxHp * (sh ? 4 /* c1531: 방패 군인 체력 2배 더 (군인의 4배) */ : 1);")
rep("""    if (c.state === 'fight') { if (ok(c.foe) && near(c.foe)) { c.tcUp = false; return false; } enterNormal(c); }""",
    """    const face = (q) => { let da = Math.atan2(q.foot.z - c.foot.z, q.foot.x - c.foot.x) - c.shA; da = Math.atan2(Math.sin(da), Math.cos(da)); c.shA += Math.max(-6 * dt, Math.min(6 * dt, da)); };   /* c1531: 방패를 늘 들고 있다 — 싸울 때는 때리는 상대 쪽으로 */
    if (c.state === 'fight') { if (ok(c.foe) && near(c.foe)) { c.tcUp = false; face(c.foe); return false; } enterNormal(c); }""")
rep("""    if (fz) { c.tcUp = false; enterFight(c, fz); c.foe = fz; return false; }
    c.tcUp = true; const T = chTbLdTgt(c, dt)""",
    """    if (fz) { c.tcUp = false; enterFight(c, fz); c.foe = fz; face(fz); return false; }
    c.tcUp = true; const T = chTbLdTgt(c, dt)""")
rep("""      m.position.copy(c.mesh.position); m.rotation.y = -c.shA; m.visible = !!c.tcUp; if (c.stick) c.stick.visible = !c.tcUp; }""",
    """      m.position.copy(c.mesh.position); m.rotation.y = -c.shA; m.visible = true; if (c.stick) c.stick.visible = true; }   /* c1531: 몽둥이 + 방패를 늘 같이 든다 (정면 피해 1/3은 전처럼 다가올 때만) */""")
rep("""const [x, z] = chTcPut(M, 0, 1), Ld = chTcShield(x, z), r = Math.random(), F = r < 1 / 3 ? ['soldier', 'soldier'] : r < 2 / 3 ? ['sniper'] : ['robot'];""",
    """const [x, z] = chTcPut(M, 0, 1), Ld = chTcShield(x, z), r = Math.random(), F = (r < 1 / 3 ? ['soldier', 'soldier'] : r < 2 / 3 ? ['sniper'] : ['robot']).concat(['tr', 'tr']) /* c1531: 훈련병 2명이 늘 같이 (같은 피봇을 따른다) */;""")
rep("""(i - (F.length - 1) / 2) * 0.9), c = chTcGun(bx, bz, t); c.slotA = Math.random() * Math.PI * 2; c.slotK = rand(0.2, 0.75); c.tbLd = Ld; Ld.tbF.push(c); });
    } }""",
    """(i - (F.length - 1) / 2) * 0.9), c = t === 'tr' ? chTcTrainee(bx, bz) : chTcGun(bx, bz, t); c.slotA = Math.random() * Math.PI * 2; c.slotK = rand(0.2, 0.75); c.tbLd = Ld; Ld.tbF.push(c); });
    } }""")
rep("""    if (CHAPTER && a && a.vig && isZombie(v)) chKnock(v, a.foot.x, a.foot.z, 1);   /* c1139: 빨강 몽둥이 넉백 1 */""",
    """    if (CHAPTER && a && a.vig && isZombie(v)) chKnock(v, a.foot.x, a.foot.z, a.tcSh ? 2 /* c1531: 방패 군인 = 경찰 넉백 */ : 1);   /* c1139: 빨강 몽둥이 넉백 1 */""")

# ── 9. 타입 C 바닥 — 십자 길은 도로 · 건물 구역은 모래빛 바닥 (미니맵에도 십자 도로)
rep("""    for (const [x0, z0, x1, z1] of CH_MAP.roads) flat(x1 - x0, z1 - z0, (x0 + x1) / 2, (z0 + z1) / 2, roadMat, -0.9);   // 대로 — 어둠 밑에 깔린다
""",
    """    for (const [x0, z0, x1, z1] of CH_MAP.roads) flat(x1 - x0, z1 - z0, (x0 + x1) / 2, (z0 + z1) / 2, roadMat, -0.9);   // 대로 — 어둠 밑에 깔린다
    if (CH_TYPEC) {   /* c1531: 타입 C — 십자 길 = 도로 (아스팔트 · 가운데 노란 두 줄 · 차선 점선 · 가장자리 흰 선 · 교차로 앞 횡단보도) / 건물 구역 = 모래빛 바닥 (바둑판 무늬는 그대로 비친다) */
      const W = CH_TC_W, Q = CH_TC_B, L = CH_TC_L, S = Q - W, zm = new THREE.MeshBasicMaterial({ color: 0xcdb98c, transparent: true, opacity: 0.38, depthTest: false, depthWrite: false });
      for (const sx of [-1, 1]) for (const sz of [-1, 1]) flat(S, S, sx * (W + S / 2), sz * (W + S / 2), zm, -0.93);
      flat(L * 2, W * 2, 0, 0, roadMat, -0.9); for (const sg of [-1, 1]) flat(W * 2, L - W, 0, sg * (L + W) / 2, roadMat, -0.9);   // 가로 길 통째 + 세로 길 위 · 아래 토막 (겹치지 않게)
      const yl = [], wl = [], zb = [], qd = (P, v, a0, b0, a1, b1) => { const x0 = v ? b0 : a0, z0 = v ? a0 : b0, x1 = v ? b1 : a1, z1 = v ? a1 : b1; P.push(x0, 0, z0, x0, 0, z1, x1, 0, z1, x0, 0, z0, x1, 0, z1, x1, 0, z0); };   // a = 길 방향 · b = 길을 가로지르는 방향 · v = 세로 길
      for (const v of [false, true]) for (const sg of [-1, 1]) {
        const A0 = W + 2.3, a0 = sg > 0 ? A0 : -L, a1 = sg > 0 ? L : -A0;
        qd(yl, v, a0, -0.19, a1, -0.08); qd(yl, v, a0, 0.08, a1, 0.19);   // 가운데 노란 두 줄
        for (const b of [-(W - 0.3), W - 0.3]) qd(wl, v, a0, b - 0.055, a1, b + 0.055);   // 가장자리 흰 선
        for (const b of [-W / 2, W / 2]) for (let a = A0 + 0.5; a + 1.1 < L; a += 2.4) qd(wl, v, sg > 0 ? a : -a - 1.1, b - 0.055, sg > 0 ? a + 1.1 : -a, b + 0.055);   // 차선 점선
        { const at = sg * (W + 1.25), n = Math.floor((W * 2 - 0.5) / 0.62), q0 = -(n * 0.62 - 0.32) / 2; for (let k = 0; k < n; k++) qd(zb, v, at - 0.7, q0 + k * 0.62, at + 0.7, q0 + k * 0.62 + 0.3); }   // 교차로 앞 횡단보도
      }
      for (const [P, col, op, o] of [[yl, 0xe6d27a, 0.6, -0.895], [wl, 0xf2f2ea, 0.55, -0.89], [zb, 0xf3f3ef, 0.74, -0.893]]) { const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.BufferAttribute(new Float32Array(P), 3));
        const m = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ color: col, transparent: true, opacity: op, depthTest: false, depthWrite: false, side: THREE.DoubleSide })); m.position.y = 0.031; m.renderOrder = o; m.frustumCulled = false; scene.add(m); }
    }
""")
rep("""    g.fillStyle = road; for (const [x0, z0, x1, z1] of CH_MAP.roads) g.fillRect(X(x0), Z(z0), (x1 - x0) * sx, (z1 - z0) * sz);
""",
    """    g.fillStyle = road; for (const [x0, z0, x1, z1] of CH_MAP.roads) g.fillRect(X(x0), Z(z0), (x1 - x0) * sx, (z1 - z0) * sz);
    if (CH_TYPEC) { const W = CH_TC_W, Q = CH_TC_B, L = CH_TC_L; g.fillStyle = 'rgba(205, 185, 140, 0.3)'; for (const ax of [-Q, W]) for (const az of [-Q, W]) g.fillRect(X(ax), Z(az), (Q - W) * sx, (Q - W) * sz);   /* c1531: 타입 C — 건물 구역 바닥 · 십자 도로 */
      g.fillStyle = road; g.fillRect(X(-L), Z(-W), L * 2 * sx, W * 2 * sz); g.fillRect(X(-W), Z(-L), W * 2 * sx, L * 2 * sz); }
""")

# (10. 미니맵 X 규칙 — 전부 집이 되면서 뺐다)

# ── 11. 공장 저격 보호 터렛 — 레이저 포인터 · 발사 연출을 저격수와 똑같이 (조준 지연 없음 · 노리는 동안 레이저 · 굵은 노란 선 + 빨간 바깥 선)
rep("const P = { k, T, skT: 0, G: null, gun: null, lz: null, atk: 0, lock: 0, tg: null };",
    "const P = { k, T, skT: 0, G: null, gun: null, atk: 0, lzZ: null, mz: new THREE.Vector3(), tr: null, tr2: null, shT: -1, shAt: null, rc: -1, ux: 1, uz: 0 };")
rep("""      const lz = chTbFlat(new THREE.PlaneGeometry(1, 1).rotateX(-Math.PI / 2), 0xff2a2a, 6, 0.7); lz.visible = false; lz.frustumCulled = false; scene.add(lz); P.lz = lz;
""",
    """      const mkT = (col, ro) => { const m = new THREE.Mesh(tracerGeo, new THREE.MeshBasicMaterial({ color: col, transparent: true, depthTest: false, depthWrite: false })); m.renderOrder = ro; m.visible = false; m.frustumCulled = false; scene.add(m); return m; };
      P.tr = mkT(0xffe14d, -0.5); P.tr2 = mkT(0xff2a2a, -0.505);   /* c1531: 총알 선 = 저격수 (노란 선 + 밑에 굵은 빨간 선) */
""")
i = s.index("    if (P.atk > 0) P.atk -= dt;                   // 저격"); j = s.index("  function chTcSetup() {", i)
rep(s[i:j], """    if (P.atk > 0) P.atk -= dt;                   // 저격 — 공격력 · 간격 · 넉백 · 레이저 · 발사 연출 = 저격수 · 사거리 = 핵
    const z = live ? chTcSnPick(M) : null; P.lzZ = z;   /* c1531: 레이저 = 노리는 동안 늘 (저격수와 같다 — chLzTick이 그린다) · 조준 지연 없음 */
    if (z) { const dx = z.foot.x - ax, dz = z.foot.z - az, d = Math.hypot(dx, dz) || 1; P.ux = dx / d; P.uz = dz / d;
      P.gun.rotation.y = -Math.atan2(dz, dx);   // 그림 받침이 공장 회전을 이미 되돌려 놨다
      if (P.atk <= 0) { const b = M.body, f = [b.sniper, b.police, b.robot, b.military, b.soldier], fx = b.foot.x, fz = b.foot.z;   // 공장 몸이 저격수처럼 쏜다 (총구 불꽃이 총열 끝에서 나게 자리만 잠깐 옮긴다)
        b.sniper = true; b.police = true; b.robot = false; b.military = true; b.soldier = false; b.foot.x = ax + P.ux * (CH_TC_SN_MZ - RADIUS); b.foot.z = az + P.uz * (CH_TC_SN_MZ - RADIUS);
        try { shoot(b, z); } finally { [b.sniper, b.police, b.robot, b.military, b.soldier] = f; b.foot.x = fx; b.foot.z = fz; b.recoilT = -1; b.shotT = -1; b.shotAt = null; }
        P.atk = HIT_EVERY * 4; P.shT = 0; P.shAt = z; P.rc = 0; } }
    P.mz.set(ax + P.ux * CH_TC_SN_MZ, 0.1, az + P.uz * CH_TC_SN_MZ);   // 총열 끝 (레이저 · 총알 선이 시작하는 자리)
    { let k = 0; if (P.rc >= 0) { k = P.rc < 0.04 ? P.rc / 0.04 : Math.pow(Math.max(0, 1 - (P.rc - 0.04) / 0.3), 2); if ((P.rc += dt) > 0.34) P.rc = -1; } P.gun.position.set(-P.ux * 0.2 * k, 0, -P.uz * 0.2 * k); }   // 반동 — 저격수 몸이 밀리는 것과 같은 곡선
    if (P.shT >= 0) {                             // 총알 선 — 저격수와 같다: 맞은 자리 너머 2칸 · 굵은 노란 선 + 빨간 바깥 선 · 0.15초 동안 옅어진다
      const q = P.shAt && P.shAt.foot; if (!q) P.shT = SHOT_FLASH;
      else { const ex = q.x - P.mz.x, ez = q.z - P.mz.z, L = Math.hypot(ex, ez) || 1e-3, L2 = L + SNIPER_TRAIL, y1 = RADIUS, sl = Math.atan2(y1 - P.mz.y, L2), L3 = Math.hypot(L2, y1 - P.mz.y), o = 1 - P.shT / SHOT_FLASH;
        for (const [m, th, op] of [[P.tr, SNIPER_THICK, o], [P.tr2, SNIPER_THICK * 2.4, 0.9 * o]]) { m.visible = true; m.position.set(P.mz.x + ex / L * L2 / 2, (P.mz.y + y1) / 2, P.mz.z + ez / L * L2 / 2); m.rotation.set(0, -Math.atan2(ez, ex), sl); m.scale.set(L3, 1, th); m.material.opacity = op; } }
      if ((P.shT += dt) >= SHOT_FLASH) { P.shT = -1; P.tr.visible = P.tr2.visible = false; }
    }
  }
""")
rep("""  function chLzTick() {
    let n = 0; chLzF.set(0, 0, -1).applyQuaternion(camera.quaternion);
    for (const b of bodies) {""",
    """  function chLzTick() {
    let n = 0; chLzF.set(0, 0, -1).applyQuaternion(camera.quaternion);
    if (CH_TYPEC && chC) for (const M of chC.fac) { const P = M.pt, z = P && !M.dead && P.k === 'snipe' ? P.lzZ : null; if (!z || !(z === me || z.hp > 0)) continue;   /* c1531: 공장 저격 보호 터렛 — 저격수와 같은 레이저 (총열 끝 → 노리는 몸 가운데 · 가는 심 + 번짐 + 둥근 점) */
      chLzA.copy(P.mz); chMid(z, chLzB); chLzS.subVectors(chLzB, chLzA).cross(chLzF); if (chLzS.lengthSq() < 1e-8) continue; chLzS.normalize();
      if (!chLz[n]) { chLz[n] = { core: chLzMesh(1, 1001), glow: chLzMesh(0.35, 1000), dot: new THREE.Sprite(new THREE.SpriteMaterial({ map: diamondMat.map, transparent: true, blending: THREE.AdditiveBlending, depthTest: false, depthWrite: false })) }; chLz[n].dot.renderOrder = 1002; chLz[n].dot.scale.set(0.42, 0.42, 1); scene.add(chLz[n].dot); }
      const L = chLz[n++]; L.dot.visible = true; L.dot.position.copy(chLzB);
      for (const [m, w] of [[L.core, 0.05], [L.glow, 0.2]]) { const p = m.geometry.attributes.position, h = w / 2;
        p.setXYZ(0, chLzA.x + chLzS.x * h, chLzA.y + chLzS.y * h, chLzA.z + chLzS.z * h); p.setXYZ(1, chLzA.x - chLzS.x * h, chLzA.y - chLzS.y * h, chLzA.z - chLzS.z * h);
        p.setXYZ(2, chLzB.x + chLzS.x * h, chLzB.y + chLzS.y * h, chLzB.z + chLzS.z * h); p.setXYZ(3, chLzB.x - chLzS.x * h, chLzB.y - chLzS.y * h, chLzB.z - chLzS.z * h); p.needsUpdate = true; m.visible = true; } }
    for (const b of bodies) {""")

# ── 12. 공장 지붕 뒤쪽 터렛 (공격 대상 아님 · 공장이 터질 때 같이) + 보호 장치(게이지)를 살짝 앞으로 · 굴뚝은 양옆으로 벌리고 압력계는 띠 가운데로
rep("""  const CH_TC_PT_X = 0.5;                       // 지붕 보호 터렛 자리 — 출구 바로 뒤
""",
    """  const CH_TC_PT_X = 0.6 /* c1531: 살짝 앞으로 (전 0.5) — 뒤쪽에 터렛이 들어간다 */, CH_TC_SN_MZ = 1.2 /* 저격 보호 터렛 총열 끝 */, CH_TC_RT_X = -1.0 /* 지붕 뒤쪽 터렛 자리 (굴뚝 사이) */;                       // 지붕 보호 터렛 자리 — 출구 바로 뒤
  function chTcRoofTur(M) {                     // c1531: 공장 지붕 뒤쪽 터렛 — 출구 터렛과 같은 총 · 같은 사격. 몸 목록 밖이라 맞지도 밀리지도 않는다 (공격 대상이 아니다) · 공장이 터질 때 같이 터진다
    const [x, z] = chTcW(M, CH_TC_RT_X, 0), nm = chNoMix, sv = chSfTag; chNoMix = true; chSfTag = 0;
    const t = addCitizen(x, z, square(x, z), 'soldier'); chSfTag = sv; chNoMix = nm;
    chMakeTurret(t); t.met = true; t.sleep = false; t.tcRoof = true;
    for (const L of t.mesh.children.slice()) if (L.geometry === chTurLeg) t.mesh.remove(L);   // 땅에 박는 고정대는 뺀다 (지붕 위)
    t.r = BODY * 1.35 * 0.75; t.halfH = RADIUS * 1.35 * 0.75; t.mesh.scale.setScalar(1.35 * 0.75);   // 건트럭 지붕 터렛과 같은 크기
    const i = bodies.indexOf(t); if (i >= 0) bodies.splice(i, 1);
    for (const o of [t.hpBar, t.icon, t.gauge]) if (o) { o.visible = false; scene.remove(o); }
    t.atkT = rand(0.3, 1); t.burstN = 0; t.space = null; t.shotT = -1; t.recoilT = -1; M.rt = t;
  }
  function chTcRoofTick(M, dt, live) {          // 지붕 터렛 — 공장을 따라간다 · 사거리 안 가장 가까운 좀비에게 8발 연사 (출구 터렛과 같다) · 그림 · 총알 선
    const t = M.rt; if (!t) return; const [x, z] = chTcW(M, CH_TC_RT_X, 0); t.foot.set(x, 0, z); t.px = x; t.pz = z; t.space = null;
    if (live) {
      if (t.atkT > 0) t.atkT -= dt;
      if (t.burstN > 0 && (t.burstT -= dt) <= 0) soldierBullet(t);
      if (t.atkT <= 0 && t.burstN <= 0) { const q = nearestZombie(t, t.sight, true); t.foe = q; if (q) { t.burstN = 8; t.burstT = 0; t.burstZ = q; t.burstX = q.foot.x; t.burstZz = q.foot.z; t.atkT = HIT_EVERY; } }
    } else { t.burstN = 0; t.foe = null; }
    t.mesh.visible = true; t.mesh.position.copy(t.foot).addScaledVector(UP, 0.06);   // 지붕 위에 납작하게 (땅에 선 몸처럼 위로 띄우지 않는다)
    if (t.recoilT >= 0) { const k = t.recoilT < 0.04 ? t.recoilT / 0.04 : Math.pow(Math.max(0, 1 - (t.recoilT - 0.04) / 0.3), 2); t.mesh.position.x += t.recoilX * 0.2 * k; t.mesh.position.z += t.recoilZ * 0.2 * k; if ((t.recoilT += dt) > 0.34) t.recoilT = -1; }
    if (t.aimGun) chGunAim(t);
    const tr = t.tracer; if (!tr) return;
    tr.visible = t.shotT >= 0 && !!t.shotAt; if (!tr.visible) { t.shotT = -1; return; }
    const p = t.shotAt.foot, ex = p.x - t.foot.x, ez = p.z - t.foot.z, L = Math.hypot(ex, ez) || 1e-3;
    tr.position.set(t.foot.x + ex / 2, 0, t.foot.z + ez / 2).addScaledVector(UP, RADIUS); tr.rotation.y = -Math.atan2(ez, ex); tr.scale.set(L, 1, 1);
    tr.material.opacity = 1 - t.shotT / SHOT_FLASH; if ((t.shotT += dt) >= SHOT_FLASH) t.shotT = -1;
  }
""")
rep("    const vent = []; for (const sz of [-1, 1]) for (let j = 0; j < 3; j++) { const px = -H * 0.45 + j * 0.45, pz = sz * H * 0.62;",
    "    const vent = []; for (const sz of [-1, 1]) for (let j = 0; j < 3; j++) { const px = -0.25 + j * 0.45 /* c1531: 굴뚝이 옆으로 벌어져서 앞으로 (전 -H * 0.45) */, pz = sz * H * 0.62;")
rep("    const stk = [[-H * 0.62, -H * 0.32], [-H * 0.62, H * 0.32]];", "    const stk = [[-H * 0.62, -H * 0.59], [-H * 0.62, H * 0.59]] /* c1531: 굴뚝을 양옆으로 벌린다 — 사이에 지붕 터렛 */;")
rep("    add(D(0, 0.19, 16, 0x3a2f22, -0.441), -H * 0.62, 0); add(D(0, 0.15, 16, 0xe9e1cf, -0.44), -H * 0.62, 0); const ndl = new THREE.Group(); add(ndl, -H * 0.62, 0);",
    "    add(D(0, 0.19, 16, 0x3a2f22, -0.441), -0.28, 0); add(D(0, 0.15, 16, 0xe9e1cf, -0.44), -0.28, 0); const ndl = new THREE.Group(); add(ndl, -0.28, 0);   /* c1531: 압력계 — 터렛과 보호 장치 사이 (전: 굴뚝 사이) */")
rep("""      chMakeTurret(t); t.met = true; t.sleep = false; t.tcTur = true; t.tcLx = lx; t.tcLz = lz; t.pin = [tx, tz]; M.tur.push(t); }   // c1529: 터렛 앞 방패 로봇 없앰
    chNoMix = nm;
    return M;
""",
    """      chMakeTurret(t); t.met = true; t.sleep = false; t.tcTur = true; t.tcLx = lx; t.tcLz = lz; t.pin = [tx, tz]; M.tur.push(t); }   // c1529: 터렛 앞 방패 로봇 없앰
    chNoMix = nm;
    chTcRoofTur(M);   /* c1531: 지붕 뒤쪽 터렛 */
    return M;
""")
rep("""      chTcPtTick(M, dt, live);
""", """      chTcPtTick(M, dt, live); chTcRoofTick(M, dt, live);   /* c1531: 지붕 터렛 */
""")
rep("""  function chTcFacEnd(M) {
    for (const t of M.tur.concat(M.shr)) chTcPartGone(t);
    if (M.pt.lz) { scene.remove(M.pt.lz); M.pt.lz = null; }
  }
""",
    """  function chTcFacEnd(M) {
    for (const t of M.tur.concat(M.shr)) chTcPartGone(t);
    if (M.rt) { const t = M.rt; M.rt = null; boom(t.foot.x, t.foot.z); debris(t.foot.x, t.foot.z, 8, [0x785c31, 0x2a2f35, 0x151515], 0.35, 6); scene.remove(t.mesh); if (t.tracer) { t.tracer.visible = false; scene.remove(t.tracer); } }   /* c1531: 지붕 터렛도 같이 터진다 */
    for (const m of [M.pt.tr, M.pt.tr2]) if (m) scene.remove(m); M.pt.tr = M.pt.tr2 = null; M.pt.lzZ = null; M.pt.shT = -1;   /* c1531: 저격 보호 터렛 — 레이저 · 총알 선 */
  }
""")

# ── 13. 타입 C — 건물 구역마다 하양 · 노랑 4~7명이 건물 밖을 돌아다닌다 (자기 구역 안에서만)
#   색 바꾸기(하양 30% → 노랑 · 노랑 10% → 주황)보다 먼저 세우고 그 대상에서는 뺀다 — 하양 · 노랑 그대로 남는다.
#   먼저 세우는 까닭: 맵에 '처음부터 노랑'이 하나도 없으면 바뀐 노랑 체력이 옛 값(229)으로 떨어졌다 (타입 C만 판에 따라 229 / 274로 갈렸다) — 구역 노랑이 기준이 된다
rep("if (CH_TYPEC) { chOrange10(); chWhiteY30(); chColorUp(); }   /* c1527: 색 비율도 타입 A처럼 */",
    "if (CH_TYPEC) { chTcZonePeople() /* c1531: 구역 길거리 사람 */; chOrange10(); chWhiteY30(); chColorUp(); }   /* c1527: 색 비율도 타입 A처럼 */")
rep("""const L = bodies.filter((b) => b.kind === 'citizen' && b !== me && !b.guard && !b.attacker && !b.vig && !b.police && !b.robot && !b.boss && !b.fixed && !b.sniper && !b.soldier).sort(() => Math.random() - 0.5);
    for (const b of L.slice(0, Math.round(L.length * 0.3))) { chDemote(b, 'guard'); b.demoted = false; }""",
    """const L = bodies.filter((b) => b.kind === 'citizen' && b !== me && !b.guard && !b.attacker && !b.vig && !b.police && !b.robot && !b.boss && !b.fixed && !b.sniper && !b.soldier && !b.tcZn /* c1531: 타입 C 구역 사람은 정한 색 그대로 */).sort(() => Math.random() - 0.5);
    for (const b of L.slice(0, Math.round(L.length * 0.3))) { chDemote(b, 'guard'); b.demoted = false; }""")
rep("""    const ok = (b) => b.kind === 'citizen' && b !== me && !b.police && !b.robot && !b.boss && !b.fixed && !b.sniper && !b.soldier;
    const sh = (L) => L.sort(() => Math.random() - 0.5);
    const Y = sh(bodies.filter((b) => ok(b) && b.guard && !b.attacker)), O = sh(bodies.filter((b) => ok(b) && b.attacker && !b.vig));
    const job = [...Y.slice(0, Math.round(Y.length * 0.1)).map((b) => [b, 'attacker'])""",
    """    const ok = (b) => b.kind === 'citizen' && b !== me && !b.police && !b.robot && !b.boss && !b.fixed && !b.sniper && !b.soldier && !b.tcZn /* c1531: 타입 C 구역 사람은 정한 색 그대로 */;
    const sh = (L) => L.sort(() => Math.random() - 0.5);
    const Y = sh(bodies.filter((b) => ok(b) && b.guard && !b.attacker)), O = sh(bodies.filter((b) => ok(b) && b.attacker && !b.vig));
    const job = [...Y.slice(0, Math.round(Y.length * 0.1)).map((b) => [b, 'attacker'])""")
rep("""    const A = c.area, rm = A.roam;
    if (clock < rm.next) return;
    rm.next = clock + rand(4, 12);
""", """    const A = c.area, rm = A.roam;
    if (clock < rm.next) return;
    rm.next = clock + rand(4, 12);
    if (rm.tc) {                                // c1531: 타입 C 구역 사람 — 자기 건물 구역 안 빈 땅으로만 옮겨 간다 (길 · 다른 구역으로는 안 간다)
      for (let t = 0; t < 30; t++) {
        const x = rand(rm.tc[0] + 2.5, rm.tc[2] - 2.5), z = rand(rm.tc[1] + 2.5, rm.tc[3] - 2.5);
        if (spaceOf(x, z) || !freeSpot(x, z, null)) continue;
        A.x0 = x - AREA / 2; A.z0 = z - AREA / 2; A.x1 = x + AREA / 2; A.z1 = z + AREA / 2; return;
      }
      return;
    }
""")
rep("  const chTcShuf = (a) => {", """  function chTcZonePeople() {                   // c1531: 건물 구역 넷마다 하양 · 노랑 4~7명 (반반 랜덤) — 건물 밖 빈 땅에 세우고, 자기 구역 안을 돌아다닌다
    const W = CH_TC_W, Q = CH_TC_B, P = [];
    for (const sx of [-1, 1]) for (const sz of [-1, 1]) {
      const x0 = sx > 0 ? W : -Q, x1 = sx > 0 ? Q : -W, z0 = sz > 0 ? W : -Q, z1 = sz > 0 ? Q : -W, put = [];
      for (let i = 0, n = 4 + Math.floor(Math.random() * 4); i < n; i++) for (let t = 0; t < 80; t++) {
        const x = rand(x0 + 1.2, x1 - 1.2), z = rand(z0 + 1.2, z1 - 1.2);
        if (spaceOf(x, z) || !freeSpot(x, z, null) || put.some((p) => Math.hypot(p[0] - x, p[1] - z) < 1.6) || chSwNear(x, z, 1.2, chSwA).some((o) => Math.hypot(o.foot.x - x, o.foot.z - z) < 1.2)) continue;
        put.push([x, z]); P.push({ x, z, tc: [x0, z0, x1, z1], y: Math.random() < 0.5 }); break;
      }
    }
    if (P.length && !P.some((q) => q.y)) P[Math.floor(Math.random() * P.length)].y = true;   // 노랑이 적어도 한 명 — 이 맵 노랑 체력의 기준
    const ex = chExact; chExact = true;         // 말한 색 그대로
    for (const q of P) { const A = Object.assign(square(q.x, q.z), { roam: { ax: q.x, az: q.z, R: 0, next: 0, zone: 0, members: null, tc: q.tc } }); chPut(q.x, q.z, A, q.y ? 'guard' : '', null).tcZn = true; }
    chExact = ex;
  }
  const chTcShuf = (a) => {""")

# ── 14. 공장 출동 쿨타임 — 시작부터 조금씩 빨라진다 (3분에 절반 · 그 뒤로도 같은 기울기로 계속)
rep("CH_TC_CD = 40, CH_TC_CD_DN = 8,", "CH_TC_CD = 40, CH_TC_CD_DN = 8, CH_TC_CD_UP = 180 /* c1531: 이만큼 지날 때마다 출동 속도가 처음의 +1배 (3분 = 2배 빠르게 = 쿨타임 절반) */,")
rep("C.sp += (CH_TC_CD - CH_TC_CD_DN * C.dn) / L.length * (C.T < CH_TC_EARLY ? 0.8 : 1.1) /* c1525: 처음 30초 20% 빠르게 · 뒤 10% 느리게 */; } }",
    "C.sp += (CH_TC_CD - CH_TC_CD_DN * C.dn) / L.length * (C.T < CH_TC_EARLY ? 0.8 : 1.1) /* c1525: 처음 30초 20% 빠르게 · 뒤 10% 느리게 */ / (1 + C.T / CH_TC_CD_UP) /* c1531: 갈수록 빨라진다 — 3분에 절반 · 6분에 1/3 · 9분에 1/4 (안 멈춘다) */; } }")

# ── 15. 타입 C — 구역 건물은 전부 집 (창고 없음) · 안에 든 것(사물 · 강화제 박스)과 사람 수는 창고 규칙 · 미니맵 X 없음
rep("if (!tr) { want = R() < 0.5 ? 2 : 3; const q = R(), ns = q < 0.25 ? 2 : q < 0.75 ? 1 : 0; K = Array.from({ length: want }, (_, i) => i < ns ? 'store' : 'house'); }",
    "if (!tr) { want = R() < 0.5 ? 2 : 3; K = Array.from({ length: want }, () => 'house'); /* c1531: 전부 집 */ }")
rep("      case 'house': if (S.gas) {",
    "      case 'house': if (CH_TYPEC) { const q = Math.min(1, W * H / 30), Q = (a, b) => Math.max(1, Math.round(N(a, b) * q)); /* c1531: 타입 C 집 — 안은 창고 (집이 작은 만큼 수만 줄인다) */ wall('slab', 'pallet', Q(1, 2), 0.6); cluster(['box', 'box', 'crate'], Q(3, 4)); cluster(['box', 'crate'], Q(2, 4)); scatter('drum', Q(2, 3)); scatter('crate', Q(1, 2)); scatter('box', Q(1, 3)); break; } if (S.gas) {")
rep("const Bs = buildings.filter((B) => !B.parent && CH_EB_LM[B.type] !== undefined),",
    "const tcH = (B) => CH_TYPEC && B.type === 'house' /* c1531: 타입 C 집 = 창고 규칙 */, Bs = buildings.filter((B) => !B.parent && (CH_EB_LM[B.type] !== undefined || tcH(B))),")
rep("n0 = B.type === 'store' ? Math.floor(Math.random() * 2) : 1 + Math.floor(Math.random() * 2),", "n0 = B.type === 'store' || tcH(B) ? Math.floor(Math.random() * 2) : 1 + Math.floor(Math.random() * 2),")
rep("      if (B.type === 'store') { for (const [type, lo, hi] of CH_INSIDE.store)", "      if (B.type === 'store' || B.type === 'house' /* c1531: 집도 창고 인원 (빈집 없음) */) { for (const [type, lo, hi] of CH_INSIDE.store)")

# ── 16. 공장 출구 터렛 → 몸체에 붙은 붙박이 기관포 2문 (스펙은 터렛 그대로 · 앞면에서 살짝 튀어나온 포좌)
rep("const lx = H + 0.25, lz = sd * 1.75,", "const lx = H + 0.3, lz = sd * 1.36 /* c1531: 앞면 포좌 자리 */,")
rep("chMakeTurret(t); t.met = true; t.sleep = false; t.tcTur = true;",
    "chMakeTurret(t); for (const L of t.mesh.children.slice()) if (L.geometry === chTurLeg) t.mesh.remove(L); t.mesh.geometry = chSqGeo; if (t.turDome) t.turDome.scale.setScalar(0.8); t.mesh.material.color.setHex(0x4a4f57); t.baseCol = 0x4a4f57; add(F(0.86, 1.3, 0x1a1d21, -0.4375), H + 0.2, lz); add(F(0.72, 1.16, 0x5d4a36, -0.437), H + 0.2, lz); for (const q of [-0.46, 0.46]) add(F(0.72, 0.1, 0xb8893a, -0.4365), H + 0.2, lz + q); /* c1531: 몸체에 붙은 포좌 (녹슨 철판 + 황동 띠) 위에 기관포 */ t.met = true; t.sleep = false; t.tcTur = true;")

# ── 17. 방패 군인 방패 — 살짝 휜 부채꼴 · 넓이 1.5배 · 방패에 콜라이더 (늘 정면 · 몽둥이는 방패 너머로 닿는다)
rep("pl(0.3, 1.16, 0x0e151c, 0.97, 0.62); pl(0.2, 1.04, 0x86a9c6, 0.971, 0.62); pl(0.06, 0.94, 0xc9dceb, 0.972, 0.66); pl(0.08, 0.3, 0x2a3946, 0.973, 0.6);",
    "{ const R = CH_TC_SH_R, A = CH_TC_SH_A, ring = (r0, r1, a, col, ro) => { const m = chTbFlat(new THREE.RingGeometry(r0, r1, 20, 1, -a, a * 2).rotateX(-Math.PI / 2), col, ro); m.position.x = 0.62 - R; sm.add(m); }; ring(R - 0.15, R + 0.15, A, 0x0e151c, 0.97); ring(R - 0.1, R + 0.1, A - 0.03, 0x86a9c6, 0.971); ring(R + 0.01, R + 0.07, A - 0.03, 0xc9dceb, 0.972); pl(0.08, 0.3, 0x2a3946, 0.973, 0.6); }   /* c1531: 살짝 휜 부채꼴 · 넓이 1.5배 (1.16 → 1.74) */")
rep("  function chTcShMove(c, dt) {",
    """  const CH_TC_SH_R = 2.0, CH_TC_SH_A = Math.asin(0.87 / 2.0), CH_TC_SH_TH = 0.15;   /* c1531: 방패 호 반지름 · 반각 (폭 1.74) · 두께의 반 */
  function chTcShCol() {                        // c1531: 방패 군인 방패 콜라이더 — 좀비(나 포함)는 방패 판을 못 지난다 · 미는 힘 비율대로 서로 밀린다
    for (const c of chC.sh) { if (c.kind !== 'citizen' || !(c.hp > 0)) continue; const ox = c.foot.x + Math.cos(c.shA) * (0.62 - CH_TC_SH_R), oz = c.foot.z + Math.sin(c.shA) * (0.62 - CH_TC_SH_R);
      for (const z of zombies) { if (!(z === me || z.hp > 0) || z.space !== c.space || Math.abs(z.foot.x - c.foot.x) > 3 || Math.abs(z.foot.z - c.foot.z) > 3) continue;
        let da = Math.atan2(z.foot.z - oz, z.foot.x - ox) - c.shA; da = Math.atan2(Math.sin(da), Math.cos(da));
        const qa = c.shA + Math.max(-CH_TC_SH_A, Math.min(CH_TC_SH_A, da)), qx = ox + Math.cos(qa) * CH_TC_SH_R, qz = oz + Math.sin(qa) * CH_TC_SH_R, d = Math.hypot(z.foot.x - qx, z.foot.z - qz), m = (z.r || BODY) + CH_TC_SH_TH; if (d >= m) continue;
        let nx, nz; if (d > 1e-4) { nx = (z.foot.x - qx) / d; nz = (z.foot.z - qz) / d; } else { nx = Math.cos(qa); nz = Math.sin(qa); }
        const push = m - d, k = (c.force || 1) / ((c.force || 1) + (z.force || 1));
        z.foot.x += nx * push * k; z.foot.z += nz * push * k; c.foot.x -= nx * push * (1 - k); c.foot.z -= nz * push * (1 - k); } }
  }
  function chTcShMove(c, dt) {""")
rep("if (CHAPTER && chB) { chTbShCol(); chTbShWall(); }", "if (CHAPTER && chB) { chTbShCol(); chTbShWall(); } if (CHAPTER && chC) chTcShCol();   /* c1531 */")

pathlib.Path('c1531_patch.py').write_text('C1531_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
