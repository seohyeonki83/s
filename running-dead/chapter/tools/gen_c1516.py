import pathlib, re
s = pathlib.Path('c1515.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))

# ── 건트럭 체력 공식 (건잭 · 곡사포 로봇 체력 = 건트럭의 70%) — chBossSpawn의 식을 그대로 옮긴다
b0 = re.search(r"car\.hpK = (10 \* 0\.95 \* 3 \* 0\.9 \* 1\.5 \* 0\.9 \* 1\.1 \* 0\.95 \* 0\.75);", s).group(1)
i = s.index("car.hpK *= 0.6 /* c1154"); gtk = s[i + len("car.hpK *= "): s.index(";", i)]
i = s.index("car.hpK *= CH_SK * 1.15"); chn = s[i + len("car.hpK *= "): s.index(";", i)]
chn = chn.replace('car.gt ? 1 : 0.88', 'true ? 1 : 0.88'); assert 'car.' not in chn and 'car.' not in gtk
assert s.count("car.hpK *= CH_SK * 1.15") == 1 and s.count("car.hpK *= 0.6 /* c1154") == 1

# ── 건바이크 = 건트럭 바탕 (체력 50% · 크기 70% · 속도 70% · 공격 · 행동 그대로 · 바퀴 4개 새 그림)
rep("const p = teamSpot(seg), h = Math.atan2(me.foot.z - p.z, me.foot.x - p.x);", "const p = seg && seg.at ? { x: seg.at[0], z: seg.at[1] } /* c1515: 정한 자리 */ : teamSpot(seg), h = Math.atan2(me.foot.z - p.z, me.foot.x - p.x);")
rep("if (CHAPTER && kind === 'gtruck') { car.gt = true;", "if (CHAPTER && (kind === 'gtruck' || kind === 'gbike')) { car.gt = true; car.gbike = kind === 'gbike' /* c1515: 건바이크 */;")
rep("if (car.dozer) { car.kw *= 0.8; car.kl *= 0.8; }", "if (car.dozer) { car.kw *= 0.8; car.kl *= 0.8; } if (car.gbike) { car.kw *= 0.7; car.kl *= 0.7; car.hpK *= 0.5; }   /* c1515: 건바이크 — 크기 70% · 체력 50% */")
rep("(car.gt ? 0.8 * 0.9 * 0.75 /* c1205: 그림도 4분의 1 ↓ */ :", "(car.gt ? 0.8 * 0.9 * 0.75 * (car.gbike ? 0.7 : 1) /* c1205: 그림도 4분의 1 ↓ */ :", 2)
rep("    if (car.gt) {                              // c1134: 건트럭 새 디자인",
    r'''    if (car.gbike) {                           // c1515: 건바이크 — 작은 건트럭 (바퀴 4 · 앞 운전석 · 뒤 짧은 짐칸에 터렛 자리 · 건트럭 색)
      tg.visible = false; const Lb = CAR_L * 0.78 * 0.85, W = CAR_W, tz = -CH_GT_BACK / (CH_TK_K * 0.8 * 0.9 * 0.75);
      const mc = (r, x, z, col, o, sx = 1, sz = 1) => { const m = new THREE.Mesh(new THREE.CircleGeometry(r, 18).rotateX(-Math.PI / 2), carMat(col)); m.scale.set(sx, 1, sz); m.position.set(x, 0.004 + o * 0.0005, z); m.renderOrder = -0.435 + o * 0.001; return m; };
      for (const sd of [-1, 1]) for (const wx of [-0.3, 0.3]) { car.g.add(mg(0.36, 0.24, wx * Lb, sd * (W / 2 + 0.03), 0x111210, -12)); for (const k of [-1, 0, 1]) car.g.add(mg(0.04, 0.24, wx * Lb + k * 0.1, sd * (W / 2 + 0.03), 0x2a2b27, -11)); car.g.add(mg(0.12, 0.06, wx * Lb, sd * (W / 2 + 0.09), 0x6b6f5e, -10)); }   // 큰 바퀴 넷
      car.g.add(mg(Lb * 0.96, W * 0.9, 0, 0, 0x22251a, -8));
      const bx = -Lb * 0.2, bl = Lb * 0.5; car.g.add(mg(bl, W * 0.86, bx, 0, 0x2f3a1d, 0), mg(bl - 0.08, W * 0.86 - 0.08, bx, 0, 0x4b5a2c, 1));   // 짧은 짐칸
      for (let k = 0; k < 8; k++) { const a = k / 8 * Math.PI * 2; car.g.add(mc(0.075, tz + Math.cos(a) * 0.24, Math.sin(a) * 0.24, k % 2 ? 0xb5a37a : 0xa8956a, 4, 1.25, 0.85)); } car.g.add(mc(0.19, tz, 0, 0x2b3019, 5));   // 모래주머니 · 터렛 받침
      const cx = Lb * 0.24, cl = Lb * 0.26; car.g.add(mg(cl, W * 0.84, cx, 0, 0x3b4723, 0), mg(cl - 0.06, W * 0.84 - 0.06, cx - 0.01, 0, 0x5a6b33, 1), mg(0.06, W * 0.64, cx + cl / 2 - 0.05, 0, 0x8fc3dc, 2));   // 운전석 · 앞 창
      car.g.add(mg(Lb * 0.12, W * 0.76, Lb * 0.43, 0, 0x4d5c2b, 0), mg(0.035, W * 0.8, Lb / 2 + 0.005, 0, 0x151612, 2)); for (const sd of [-1, 1]) car.g.add(mc(0.045, Lb / 2 - 0.01, sd * W * 0.3, 0xfff1b0, 3));   // 보닛 · 범퍼 · 전조등
      for (const [x, z, sx, sz, col] of [[-0.35, -0.25, 0.16, 0.1, 0x3a4520], [0.05, 0.3, 0.13, 0.08, 0x6b6a3e], [0.32, -0.26, 0.1, 0.07, 0x3a4520]]) car.g.add(mc(1, x * Lb, z * W, col, 6, sx, sz));   // 위장 무늬
    }
    if (car.gt && !car.gbike) {                              // c1134: 건트럭 새 디자인''')
rep("* (car.goo ? chStickyK() : 1)   /* c422: 끈적 산성 */;", "* (car.goo ? chStickyK() : 1)   /* c422: 끈적 산성 */ * (car.gbike ? 0.7 : 1) /* c1515: 건바이크 속도 70% */;")
rep("car.gtP = t; car.gtPh = 'orbit';", "if (car.gbike) t.mesh.scale.multiplyScalar(0.7);   /* c1515: 건바이크 터렛 그림도 70% */ car.gtP = t; car.gtPh = 'orbit';")
rep("function chGtSeat(car) { const t = car.gtP; t.foot.set(car.x - Math.cos(car.h) * CH_GT_BACK, 0, car.z - Math.sin(car.h) * CH_GT_BACK);",
    "function chGtSeat(car) { const t = car.gtP, B = CH_GT_BACK * (car.gbike ? 0.7 : 1); t.foot.set(car.x - Math.cos(car.h) * B, 0, car.z - Math.sin(car.h) * B);")

# ── 이동 속도 고정 (건잭 · 곡사포 로봇 = 군인 속도)
rep("  function toward(b, tx, tz, speed) {        // 목적지 쪽으로 원하는 속도 (길 찾기를 거쳐서)\n",
    "  function toward(b, tx, tz, speed) {        // 목적지 쪽으로 원하는 속도 (길 찾기를 거쳐서)\n    if (CHAPTER && b.tcSpd) speed = b.tcSpd;   /* c1515: 건잭 · 곡사포 로봇 — 늘 군인 속도 */\n")

# ── 건잭 범위 펀치 (덩치 무기 강화 끝까지 한 것과 같은 범위 · 앞쪽 70도 · 넉백)
rep("    if (CH_TBG && v === me) return;   /* c1402",
    "    if (CHAPTER && a && a.tcJack && !a.splashing && v && isZombie(v)) chTcJackSplash(a, v, dmg);   /* c1515: 건잭 펀치 — 덩치 범위 공격 · 넉백 */\n"
    "    if (CH_TBG && v === me) return;   /* c1402")

# ── 곡사포 로봇 AI
rep("    if (CHAPTER && c.shR) { chTbShMove(c, dt * chSlowK(c)); return; }",
    "    if (CHAPTER && c.tcHow) { chTcHowMove(c, dt * chSlowK(c)); return; }   /* c1515: 곡사포 로봇 */\n"
    "    if (CHAPTER && c.shR) { chTbShMove(c, dt * chSlowK(c)); return; }")
rep("b.tcU === 'cs' || b.tcU === 'shs' /* c1515", "b.tcU === 'cs' || b.tcU === 'shs' || b.tcU === 'jack' || b.tcU === 'how' /* c1515")

# ── 공장 파괴 보너스 · 건잭 · 곡사포 로봇
rep("  function chTcFacGone(M) { }   // c1515: 공장 파괴 보너스 출동 자리 (다음 단계)\n",
r'''  const chGtHpK = () => (''' + b0 + ''') * (''' + gtk + ''') * (''' + chn + ''');   // 건트럭 체력 배수 (chBossSpawn과 같은 식)
  const chTcBigHp = () => 0.7 * MY_DAMAGE * 9.5 * chGtHpK();   // 건잭 · 곡사포 로봇 체력 = 건트럭의 70%
  const CH_TC_JK_KB = 3.2;   // 건잭 넉백 — 덩치가 적을 미는 거리와 같게 (저격 넉백 10 기준)
  const chTcRmat = (col) => new THREE.MeshBasicMaterial({ color: col, transparent: true, depthTest: false, depthWrite: false });
  function chTcJack(x, z) {                     // 건잭 — 큰 팔로 펀치를 휘두르는 로봇 (빨강 공격 × 1.5 · 덩치 크기 · 군인 속도 · 체력 = 건트럭 70%)
    const nm = chNoMix; chNoMix = true; const c = addCitizen(x, z, square(x, z), 'attacker'); chNoMix = nm;
    chVig(c); c.robot = true; chRobotAny = true; c.tcJack = true; c.hp = c.maxHp = chTcBigHp(); c.tcSpd = CH_TB_LD_SPD; c.dmgK = 1.5 / 0.759 /* 로봇이라 빠지는 배수를 되돌린다 — 실제 한 방 = 빨강 × 1.5 */;
    c.mesh.geometry = chRSqGeo; c.mesh.material.color.setHex(0x4f5a66); c.baseCol = 0x4f5a66; c.r = BODY * 1.5 * CH_UK; c.halfH = (c.halfH || RADIUS) * 1.5; c.mesh.scale.multiplyScalar(1.5);
    if (c.stick) { c.mesh.remove(c.stick); c.stick = null; }
    const arm = (sx) => { const g = new THREE.Group(), up = new THREE.Mesh(new THREE.PlaneGeometry(0.2, 0.5), chTcRmat(0x2c333b)); up.geometry.translate(0, 0.25, 0); up.renderOrder = 1; g.add(up);
      const f = new THREE.Mesh(new THREE.CircleGeometry(0.2, 16), chTcRmat(0x8c98a6)); f.position.set(0, 0.56, 0.001); f.renderOrder = 1.001; g.add(f); const k = new THREE.Mesh(new THREE.RingGeometry(0.15, 0.2, 16), chTcRmat(0x1b2026)); k.position.set(0, 0.56, 0.002); k.renderOrder = 1.002; g.add(k);
      g.position.set(sx * 0.42, 0.02, 0.01); g.rotation.z = sx > 0 ? -0.5 : 0.5; c.mesh.add(g); return g; };
    arm(-1); c.stick = arm(1);   // 오른팔 = 휘두르는 팔 (빨강 몽둥이 자리)
    { const v = new THREE.Mesh(new THREE.PlaneGeometry(0.34, 0.08), chTcRmat(0xffb020)); v.position.set(0, 0.12, 0.003); v.renderOrder = 1.003; c.mesh.add(v); }   // 눈 띠
    return chTcSet(c, 'jack');
  }
  function chTcJackSplash(a, v, dmg) {          // 덩치 범위 공격 (무기 강화 끝 = 범위 2배) — 맞은 좀비 앞쪽 70도 안 다른 좀비도 같은 피해 · 모두 넉백
    const R = (MELEE + (a.r - BODY)) * 1.2 * 2 * 2, fx = v.foot.x - a.foot.x, fz = v.foot.z - a.foot.z, fl = Math.hypot(fx, fz) || 1, cs = Math.cos(35 * Math.PI / 180);
    a.splashing = true;
    for (const z of zombies) { if (z === v || !isZombie(z) || !(z === me || z.hp > 0)) continue; const dx = z.foot.x - a.foot.x, dz = z.foot.z - a.foot.z, d = Math.hypot(dx, dz); if (d > R || d < 1e-3 || (dx * fx + dz * fz) / (d * fl) < cs) continue; landHit(a, z, dmg); chKnock(z, a.foot.x, a.foot.z, CH_TC_JK_KB); }
    a.splashing = false; chKnock(v, a.foot.x, a.foot.z, CH_TC_JK_KB);
  }
  // 곡사포 로봇 — 팔 없음 · 등에 발사관 · 체력 · 속도 = 건잭 · 사거리 = 저격수 · 근접 공격 없음
  const CH_TC_HW_DR = 1 / 3 /* 피해 원 반지름 = 내 인지거리 × 이 값 */, CH_TC_HW_KR = 1 /* 넉백 범위 = 내 인지거리 × 이 값 */, CH_TC_HW_KB = 20 * 0.7 /* 넉백 세기 = 핵 충격파의 70% */, CH_TC_HW_H = 5 /* 포탄이 올라가는 높이 */;
  const CH_TC_HW_SIEGE = 2, CH_TC_HW_UN = 0.5, CH_TC_HW_CD = 6, CH_TC_HW_AIM = 3, CH_TC_HW_FLY = 1;   // 시즈 2초 · 풀기 0.5초 · 6초마다 · 조준점이 뜨고 3초 뒤 발사 · 1초 날아간다
  const chTcHwRg = () => SIGHT * 1.1;   // 저격수 사거리
  const chTcZOk = (z) => isZombie(z) && (z === me || z.hp > 0);
  const chTcHwV = new THREE.Vector3();
  function chTcHow(x, z) {
    const nm = chNoMix; chNoMix = true; const c = addCitizen(x, z, square(x, z), 'robot'); chNoMix = nm;
    if (c.aimGun) { c.mesh.remove(c.aimGun); c.aimGun = null; } if (c.tracer) c.tracer.visible = false;
    c.police = false; c.soldier = false; c.military = false; c.tcHow = true; c.hp = c.maxHp = chTcBigHp(); c.tcSpd = CH_TB_LD_SPD; c.noLure = true;
    c.mesh.material.color.setHex(0x5b6347); c.baseCol = 0x5b6347; c.r = BODY * 1.5 * CH_UK; c.halfH = (c.halfH || RADIUS) * 1.5; c.mesh.scale.multiplyScalar(1.5);
    const L = new THREE.Group(), P = (w, h, col, x0, y0, ro, rz = 0) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), chTcRmat(col)); m.position.set(x0, y0, 0.002 + ro * 0.001); m.rotation.z = rz; m.renderOrder = 1 + ro * 0.001; L.add(m); return m; };
    P(0.62, 0.16, 0x2a2f22, 0, 0.3, 0);   // 등 받침
    const T = new THREE.Group(); T.position.set(-0.12, 0.34, 0.004); T.rotation.z = -0.75; L.add(T);   // 발사관 (비스듬히 위로)
    for (const [w, h, col, y0, o] of [[0.26, 0.86, 0x1d2118, 0.43, 0], [0.2, 0.8, 0x4a5238, 0.43, 1], [0.3, 0.1, 0x9aa080, 0.78, 2], [0.12, 0.06, 0x0b0c08, 0.86, 3]]) { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), chTcRmat(col)); m.position.set(0, y0, o * 0.001); m.renderOrder = 1.004 + o * 0.001; T.add(m); }
    P(0.1, 0.1, 0xff3030, 0.22, 0.12, 6); c.mesh.add(L); c.hwT = T;   // 빨간 조준 눈
    const S = new THREE.Group(); for (let k = 0; k < 4; k++) { const m = chTbFlat(new THREE.PlaneGeometry(1.5, 0.16).rotateX(-Math.PI / 2), 0x2a2f22, -0.3); m.rotation.y = Math.PI / 4 + k * Math.PI / 2; m.position.set(Math.cos(Math.PI / 4 + k * Math.PI / 2) * 0.55, 0, -Math.sin(Math.PI / 4 + k * Math.PI / 2) * 0.55); S.add(m); } S.visible = false; scene.add(S); c.hwS = S;   // 시즈 받침대 (땅)
    c.hw = { st: 'move', t: 0, cd: 0, aim: false };
    chC.hw.push(c); return chTcSet(c, 'how');
  }
  function chTcHwPick(c) {                      // 사거리 안 — 피해 원에 좀비(나 포함)가 가장 많이 들어가는 자리 (같으면 그 무리 가운데에 가장 가까운 자리)
    const RG = chTcHwRg(), r = me.sense * CH_TC_HW_DR, Z = zombies.filter((z) => chTcZOk(z) && Math.hypot(z.foot.x - c.foot.x, z.foot.z - c.foot.z) <= RG + r);
    let best = null, bn = 0, bd = Infinity;
    for (const z0 of Z) { if (Math.hypot(z0.foot.x - c.foot.x, z0.foot.z - c.foot.z) > RG) continue;
      let n = 0, sx = 0, sz = 0; for (const z of Z) if (Math.hypot(z.foot.x - z0.foot.x, z.foot.z - z0.foot.z) <= r) { n++; sx += z.foot.x; sz += z.foot.z; }
      const dd = Math.hypot(z0.foot.x - sx / n, z0.foot.z - sz / n); if (n > bn || (n === bn && dd < bd)) { bn = n; bd = dd; best = [z0.foot.x, z0.foot.z]; } }
    return best;
  }
  function chTcHowMove(c, dt) {                 // 이동 → (사거리 안 좀비) 시즈 2초 (아무것도 안 본다) → 사거리 안 좀비가 있으면 6초마다 쏜다 · 없으면 0.5초 풀고 다시 이동
    const H = c.hw, inR = () => zombies.some((z) => chTcZOk(z) && Math.hypot(z.foot.x - c.foot.x, z.foot.z - c.foot.z) <= chTcHwRg());
    if (H.st === 'move') { if (isZombie(me) && inR()) { H.st = 'siege'; H.t = 0; } else { if (isZombie(me)) toward(c, me.foot.x, me.foot.z, c.tcSpd); else wantV.set(0, 0); steer(c.vel, wantV, ACCEL * dt); } }
    if (H.st !== 'move') steer(c.vel, wantV.set(0, 0), ACCEL * 4 * dt);
    if (H.st === 'siege') { H.t += dt; if (H.t >= CH_TC_HW_SIEGE) { H.st = 'arm'; H.cd = 0; } }
    else if (H.st === 'arm') { H.cd -= dt; if (H.cd <= 0) { const P = isZombie(me) ? chTcHwPick(c) : null; if (P) { H.cd = CH_TC_HW_CD; chTcHwShot(c, P[0], P[1]); } else { H.st = 'un'; H.t = 0; } } }
    else if (H.st === 'un') { H.t += dt; if (H.t >= CH_TC_HW_UN) H.st = 'move'; }
    const k = H.st === 'siege' ? Math.min(1, H.t / CH_TC_HW_SIEGE) : H.st === 'arm' ? 1 : H.st === 'un' ? 1 - Math.min(1, H.t / CH_TC_HW_UN) : 0;   // 받침대가 펴지고 발사관이 선다
    c.hwS.visible = k > 0.01; c.hwS.position.set(c.foot.x, 0.04, c.foot.z); c.hwS.scale.setScalar(0.4 + 0.6 * k); c.hwT.rotation.z = -0.75 + 0.45 * k;
  }
  function chTcHwShot(c, x, z) {                // 조준점이 뜬다 — 자리는 이때 정해지고, 정해지면 무조건 쏜다 (로봇이 죽어도)
    const r = me.sense * CH_TC_HW_DR, ret = new THREE.Group();
    ret.add(chTbFlat(new THREE.CircleGeometry(1, 40).rotateX(-Math.PI / 2), 0xff2020, -0.2, 0.12));
    ret.add(chTbFlat(new THREE.RingGeometry(0.9, 1, 48).rotateX(-Math.PI / 2), 0xff3030, -0.19, 0.95));
    for (let k = 0; k < 4; k++) { const m = chTbFlat(new THREE.PlaneGeometry(0.5, 0.07).rotateX(-Math.PI / 2), 0xff3030, -0.19, 0.95); const a = k * Math.PI / 2; m.position.set(Math.cos(a) * 0.72, 0, -Math.sin(a) * 0.72); m.rotation.y = a; ret.add(m); }
    const in0 = chTbFlat(new THREE.RingGeometry(0.97, 1, 48).rotateX(-Math.PI / 2), 0xffd0d0, -0.19, 0.6); in0.scale.setScalar(r); in0.position.y = 0.002; ret.add(in0);   // 피해 원 (고정)
    ret.position.set(x, 0.05, z); ret.scale.setScalar(r * 2); scene.add(ret);
    chC.sh2.push({ c, x, z, r, sx: c.foot.x, sz: c.foot.z, t: 0, ret, in0, shell: null, up: false });
  }
  function chTcHwFly(S, dt) {
    S.t += dt; const a = Math.min(1, S.t / CH_TC_HW_AIM), sc = S.r * (2 - a);   // 3초 동안 줄어든다 — 가장 작아질 때 발사
    S.ret.scale.setScalar(sc); S.in0.scale.setScalar(S.r / sc); S.ret.children[1].material.opacity = 0.6 + 0.4 * Math.sin(clock * 12);
    if (!S.up && S.t >= CH_TC_HW_AIM) { S.up = true; const c = S.c; if (c && c.kind === 'citizen' && c.hp > 0 && bodies.includes(c)) { S.sx = c.foot.x; S.sz = c.foot.z; }   // 발사 — 쾅 (불꽃 · 연기 · 반동)
      for (let i = 0; i < 10; i++) { const q = i / 10 * Math.PI * 2; puff(S.sx, 1.0, S.sz, 0xd8d2c4, 0.35, 1.4, 0.7, Math.cos(q) * 1.6, 1.2, Math.sin(q) * 1.6, 0.7); }
      puff(S.sx, 1.1, S.sz, 0xffd060, 0.5, 1.2, 0.18, 0, 0.5, 0, 1); chSparks(S.sx, S.sz, 8, 1.0, 0.8); chShake(0.12, S.sx, S.sz);
      const g = new THREE.Group(), m1 = new THREE.Mesh(new THREE.CircleGeometry(0.2, 16), chTcRmat(0x1a1c18)), m2 = new THREE.Mesh(new THREE.CircleGeometry(0.11, 12), chTcRmat(0x6d7260)); m1.renderOrder = UI - 1; m2.renderOrder = UI - 0.99; m2.position.set(-0.05, 0.05, 0.001); g.add(m1, m2); scene.add(g); S.shell = g; }
    if (S.shell) { const u = Math.min(1, (S.t - CH_TC_HW_AIM) / CH_TC_HW_FLY), h = CH_TC_HW_H * 4 * u * (1 - u);   // A = 땅 위 등속 · B = 캐릭터(카메라) 위 방향으로 포물선 (꼭대기 0.5초에서 멈칫)
      chTcHwV.set(0, 1, 0).applyQuaternion(camera.quaternion); S.shell.position.set(S.sx + (S.x - S.sx) * u + chTcHwV.x * h, 0.5 + chTcHwV.y * h, S.sz + (S.z - S.sz) * u + chTcHwV.z * h); S.shell.quaternion.copy(camera.quaternion);
      if (u < 1 && Math.random() < 0.5) puff(S.shell.position.x, S.shell.position.y, S.shell.position.z, 0xbdb6a6, 0.15, 0.45, 0.35, 0, 0, 0, 0.5); }
    if (S.t >= CH_TC_HW_AIM + CH_TC_HW_FLY) { chTcHwHit(S); return true; }
    return false;
  }
  function chTcHwHit(S) {                       // 착탄 — 피해 (4등분 100 · 70 · 30 · 5%, 저격수 피해 기준 · 방탄복 적용) · 360도 넉백 (좀비 · 적 모두)
    scene.remove(S.ret); if (S.shell) scene.remove(S.shell);
    const x = S.x, z = S.z, r = S.r, KR = me.sense * CH_TC_HW_KR, A = { kind: 'citizen', sniper: true, police: true, foot: new THREE.Vector3(x, 0, z), hp: 1 };
    for (const q of zombies.slice()) { if (!chTcZOk(q)) continue; const d = Math.hypot(q.foot.x - x, q.foot.z - z); if (d > r) continue; const u = d / r, k = u <= 0.25 ? 1 : u <= 0.5 ? 0.7 : u <= 0.75 ? 0.3 : 0.05, dm = CH_DMG_SN * 0.97 * 0.9 * k; landHit(A, q, q === me && hasVest ? dm * vestK(lvE('vest')) : dm); }
    for (const b of bodies.slice()) { if (b.sleep || b.fixed || b.turret || b.tbFac || b.gtCar || !(b.hp > 0 || b === me) || (b.kind !== 'citizen' && !isZombie(b))) continue; const d = Math.hypot(b.foot.x - x, b.foot.z - z); if (d > KR) continue; const f = chTbFall(d / KR); if (f > 0) chKnock(b, x, z, CH_TC_HW_KB * f); }
    boom(x, z); debris(x, z, 10, [0x3a3a32, 0x6d6450, 0x1a1a16], 0.3, 6); chShake('n', x, z);
    const ring = chTbFlat(new THREE.RingGeometry(0.85, 1, 48).rotateX(-Math.PI / 2), 0xffe0a0, -0.18, 0.9); ring.position.set(x, 0.06, z); ring.scale.setScalar(0.2); scene.add(ring); chC.fx.push({ m: ring, t: 0, r });
  }
  function chTcFacGone(M) {                     // 공장 파괴 보너스 — 남은 공장 중 부서진 공장에서 가장 먼 곳(같으면 랜덤)에서 바로 나온다
    const L = chC.fac.filter((q) => !q.dead); if (!L.length) return;
    let far = -1, F = []; for (const q of L) { const d = Math.hypot(q.x - M.x, q.z - M.z); if (d > far + 1e-4) { far = d; F = [q]; } else if (d > far - 1e-4) F.push(q); }
    const Q = F[Math.floor(Math.random() * F.length)], U = { 2: ['b'], 3: ['j'], 4: ['b', 'b'], 5: ['j', 'j'], 6: ['h'], 7: ['b', 'h', 'j'] }[chC.dn] || [];
    U.forEach((u, i) => { const [x, z] = chTcPut(Q, i, U.length); if (u === 'b') chBossSpawn({ at: [x, z] }, 'gbike'); else if (u === 'j') chTcJack(x, z).mopHunt = true; else chTcHow(x, z); });
    if (U.length) Q.pop = 0.6;
  }
''')
rep("    chC = { T: 0, fac: [], q: [], sp: 0, dn: 0, last: null, sh: [] };", "    chC = { T: 0, fac: [], q: [], sp: 0, dn: 0, last: null, sh: [], hw: [], sh2: [], fx: [] };")
rep("    for (let i = C.sh.length - 1; i >= 0; i--) { const c = C.sh[i], m = c.tcShM;",
    "    for (let i = C.sh2.length - 1; i >= 0; i--) if (chTcHwFly(C.sh2[i], dt)) C.sh2.splice(i, 1);   // 곡사포 포탄\n"
    "    for (let i = C.fx.length - 1; i >= 0; i--) { const f = C.fx[i]; f.t += dt; const u = Math.min(1, f.t / 0.4); f.m.scale.setScalar(f.r * (0.2 + 0.8 * u)); f.m.material.opacity = 0.9 * (1 - u); if (u >= 1) { scene.remove(f.m); C.fx.splice(i, 1); } }   // 충격파 고리\n"
    "    for (let i = C.hw.length - 1; i >= 0; i--) { const c = C.hw[i]; if (c.kind !== 'citizen' || !(c.hp > 0) || !bodies.includes(c)) { scene.remove(c.hwS); C.hw.splice(i, 1); } }   // 죽은 곡사포 로봇 받침대\n"
    "    for (let i = C.sh.length - 1; i >= 0; i--) { const c = C.sh[i], m = c.tcShM;")

pathlib.Path('c1516_patch.py').write_text('C1516_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
