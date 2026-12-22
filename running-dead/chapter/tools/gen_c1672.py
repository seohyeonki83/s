# c1672: 타입 E 보스 = 탱크 1대 (장갑차 3대 대신) — 덩치 1.5배 · 체력 2배 · 미는 힘 2배 · 이동 · 후진 1.5배 · 돌진 뒤 멈춤 절반 · 포신은 늘 카메라를 보는 대포 (랜덤 좀비 · 박격포 피해 2배 · 연사 같음)
s = open('c1671.mjs').read(); R = []
def rep(o, n, c=1):
    global s
    assert s.count(o) == c, (s.count(o), o[:110]); s = s.replace(o, n); R.append((o, n))
def line(key, o, n):   # 그 줄 안에서만 바꾼다
    L = [l for l in s.split('\n') if key in l and o in l]; assert len(L) == 1, (len(L), key[:60], o[:60]); assert L[0].count(o) == 1, (L[0].count(o), o); rep(L[0], L[0].replace(o, n))

# ── 구성 · 글 ──
line('const CH_TEC = {', 'boss: { t: 3, h: 2, j: 2 }', 'boss: { b: 1 /* c1672: 탱크 */, h: 2, j: 2 }')
line('const CH_TE_NM = {', "t: '장갑차' }", "t: '장갑차', b: '탱크' }")
line('const cv = { d:', "g: 'gtruck' }", "g: 'gtruck', b: 'btank' }")
rep("끝에는 장갑차 ' + CH_TEC.bossN + '대가 온다. 전부 부숴라.", "끝에는 거대한 탱크가 온다. 전부 부숴라.")
# ── 몸 ──
rep("  const chTkR = () => CAR_L * CH_TK_KL / 2;", r"""  // ── c1672: 타입 E 보스 탱크 — 몸은 장갑차처럼 달리고, 포신은 몸과 상관없이 늘 카메라를 본다 (각도 = 포탄이 날아가는 방향). 사거리 안 랜덤 좀비에게 조준 표시 없이 쏜다 ──
  const CH_BTK = { size: 1.5, hp: 2, mass: 2, mob: 1.5 /* 이동 · 후진 · 도는 빠르기 */, rest: 0.5 /* 돌진 뒤 멈춤 */, wall: 3 /* 벽 뚫는 빠르기 */, dmg: 2 /* 박격포 포탄의 몇 배 */, bar: 4.2, look: 0.7 /* 쏘기 몇 초 전에 다음 표적으로 포신을 돌리나 */, by: 0.35 /* 포신 뿌리 높이 */, tip: 3.1, col: 0x59663c };
  function chTkHL(T) { return CAR_L * CH_TK_KL / 2 * (T && T.big ? CH_BTK.size : 1); }   // 보스 차 몸통 반 길이
  function chBtkArt(car) {
    const S0 = CH_TK_K * CH_BTK.size, H0 = car.g.children[0]; car.g.scale.set(S0, 1, S0); for (const m of car.g.children) m.visible = false; car.tint0 = CH_BTK.col;
    const G = new THREE.Group(); car.g.add(G); car.tkG = G; let o = 0; const L = CAR_L * 0.78 * 0.85, W = CAR_W;
    const M = (geo, col, x = 0, z = 0, op = 1) => { const m = new THREE.Mesh(geo.rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ color: col, transparent: true, opacity: op, depthTest: false, depthWrite: false })); m.position.set(x, 0.003, z); m.renderOrder = -0.45 + (o++) * 0.0004; G.add(m); return m; };
    const HULL = (geo) => { H0.geometry = geo.rotateX(-Math.PI / 2); H0.visible = true; H0.position.set(0, 0.003, 0); H0.renderOrder = -0.45 + (o++) * 0.0004; H0.material.color.setHex(CH_BTK.col); };   // 몸 = 원래 몸 판 (노릴 때 빨강 · 감전 때 번쩍)
    const R = (l, w) => new THREE.PlaneGeometry(l, w), P = (A) => chTcPoly(A), C = (r, n = 28) => new THREE.CircleGeometry(r, n);
    M(P([[-L / 2 - 0.03, -W / 2 - 0.05], [L / 2 + 0.05, -W / 2 - 0.05], [L / 2 + 0.05, W / 2 + 0.05], [-L / 2 - 0.03, W / 2 + 0.05]]), 0x000000, 0.02, 0.04, 0.28);   // 그림자
    for (const s of [-1, 1]) { M(R(L + 0.06, 0.25), 0x14150f, 0, s * (W / 2 - 0.1)); for (let i = 0; i < 15; i++) M(R(0.045, 0.21), 0x3a3b30, -L / 2 + 0.02 + i * (L - 0.04) / 14, s * (W / 2 - 0.1)); }   // 무한궤도
    M(P([[-L / 2 + 0.02, -W / 2 + 0.17], [L / 2 - 0.14, -W / 2 + 0.17], [L / 2 + 0.03, -W / 2 + 0.3], [L / 2 + 0.03, W / 2 - 0.3], [L / 2 - 0.14, W / 2 - 0.17], [-L / 2 + 0.02, W / 2 - 0.17]]), 0x23281b);   // 몸 테
    HULL(P([[-L / 2 + 0.05, -W / 2 + 0.2], [L / 2 - 0.15, -W / 2 + 0.2], [L / 2, -W / 2 + 0.32], [L / 2, W / 2 - 0.32], [L / 2 - 0.15, W / 2 - 0.2], [-L / 2 + 0.05, W / 2 - 0.2]]));   // 몸
    M(P([[L / 2 - 0.27, -W / 2 + 0.22], [L / 2 - 0.16, -W / 2 + 0.22], [L / 2 - 0.02, -W / 2 + 0.33], [L / 2 - 0.02, W / 2 - 0.33], [L / 2 - 0.16, W / 2 - 0.22], [L / 2 - 0.27, W / 2 - 0.22]]), 0x7c8a55);   // 앞 경사 장갑
    for (const s of [-1, 1]) for (let i = 0; i < 3; i++) M(R(0.27, 0.11), i % 2 ? 0x4c5833 : 0x66744a, -0.33 + i * 0.3, s * (W / 2 - 0.09));   // 옆 장갑판
    for (let i = 0; i < 3; i++) for (const s of [-1, 1]) { const m = M(R(0.028, 0.09), 0xf0b31e, L / 2 - 0.1 - i * 0.05, s * 0.055); m.rotation.y = s * 0.7; }   // 앞 노란 화살 무늬
    for (const s of [-1, 1]) M(R(0.05, 0.07), 0xffe9a8, L / 2 - 0.07, s * 0.2);   // 전조등
    M(R(0.24, 0.44), 0x23281b, -L / 2 + 0.2, 0); for (let i = 0; i < 5; i++) M(R(0.022, 0.4), 0x7c8a55, -L / 2 + 0.11 + i * 0.045, 0);   // 엔진 그릴
    for (const s of [-1, 1]) { M(R(0.11, 0.07), 0x14150f, -L / 2 + 0.03, s * 0.27); M(R(0.03, 0.05), 0xff5a26, -L / 2 - 0.01, s * 0.27); }   // 배기관
    M(C(0.315), 0x1b1f15, 0, 0); M(C(0.285), 0x6d7a48, 0, 0); M(C(0.225), 0x4c5833, 0, 0); for (let i = 0; i < 10; i++) { const a = i / 10 * 6.283; M(C(0.014, 8), 0x23281b, Math.cos(a) * 0.255, Math.sin(a) * 0.255); }   // 둥근 포탑 받침 — 돌아도 모양이 같다
    // 포신 — 늘 카메라를 보는 판 (몸이 돌아도 안 돈다)
    const B = new THREE.Group(), Q = (geo, col, x, y, i) => { const m = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ color: col, transparent: true, depthTest: false, depthWrite: false })); m.position.set(x, y, 0); m.renderOrder = 0.5 + i * 0.001; B.add(m); return m; }; let k = 0;
    const T = (w0, w1, y0, y1, c, x = 0) => Q(P([[x - w0 / 2, y0], [x + w0 / 2, y0], [x + w1 / 2, y1], [x - w1 / 2, y1]]), c, 0, 0, k++);
    Q(C(0.74), 0x1b1f15, 0, 0, k++); Q(C(0.65), 0x59663c, 0, 0, k++); Q(C(0.5), 0x6d7a48, -0.04, 0.05, k++);   // 포탑 둥근 머리
    T(0.86, 0.74, 0, 0.72, 0x1b1f15); T(0.72, 0.6, 0.04, 0.66, 0x4c5833);   // 포 방패
    T(0.56, 0.46, 0.55, 2.75, 0x1b1f15); T(0.42, 0.33, 0.6, 2.72, 0x59663c); T(0.12, 0.09, 0.6, 2.72, 0x93a169, -0.08);   // 포신 · 밝은 줄
    T(0.64, 0.64, 1.45, 1.95, 0x1b1f15); T(0.5, 0.5, 1.51, 1.89, 0x6d7a48); T(0.13, 0.13, 1.51, 1.89, 0xa3b178, -0.11);   // 가운데 굵은 통
    T(0.78, 0.78, 2.66, 3.12, 0x1b1f15); T(0.64, 0.64, 2.72, 3.06, 0x4c5833); T(0.64, 0.64, 2.84, 2.93, 0xf0b31e);   // 포구 제퇴기 · 노란 띠
    { const e = Q(C(0.36), 0x1b1f15, 0, 3.1, k++); e.scale.y = 0.42; const f = Q(C(0.25), 0x050604, 0, 3.12, k++); f.scale.y = 0.42; }
    scene.add(B); B.visible = false; car.tkB = B; car.bA = 0; car.bCd = CH_TC_HW_CD * 0.5; car.bZ = null; car.bSh = [];
  }
  const chBtkV1 = new THREE.Vector3(), chBtkV2 = new THREE.Vector3();
  const chBtkOk = (car, z) => chTcZOk(z) && zombies.includes(z) && Math.hypot(z.foot.x - car.x, z.foot.z - car.z) <= chTcHwRg() + chTkHL(car);
  const chBtkPick = (car) => { const L = zombies.filter((z) => chBtkOk(car, z)); return L.length ? L[Math.floor(Math.random() * L.length)] : null; };
  function chBtkAng(car, x, z) {   // 그 자리로 쏠 때 포탄이 막 떠나는 방향 (화면 각도)
    const a = chBtkV1.set(car.x, 0, car.z).addScaledVector(UP, CH_BTK.by), b = chBtkV2.copy(a); b.x += (x - car.x) * 0.1; b.z += (z - car.z) * 0.1; b.addScaledVector(UP, 0.4 * CH_TC_HW_H);
    a.project(camera); b.project(camera); return Math.atan2(b.y - a.y, (b.x - a.x) * (camera.aspect || 1)) - Math.PI / 2;
  }
  function chBtkPose(car) { const B = car.tkB; B.position.set(car.x, 0, car.z).addScaledVector(UP, CH_BTK.by); B.quaternion.copy(camera.quaternion); B.rotateZ(car.bA); }
  function chBtkAim(car, dt) {   // 그리기 — 포신을 표적 쪽으로 부드럽게
    if (!car.tkB) return; car.tkB.visible = car.g.visible && !car.wreck; const z = car.bZ;
    if (z) { const w = chBtkAng(car, z.foot.x, z.foot.z); car.bA += (w - car.bA) * Math.min(1, dt * 10); } chBtkPose(car);
  }
  function chBtkGun(car, dt) {
    if (car.lureT > 0) return;
    car.bCd -= dt; if (car.bCd > CH_BTK.look) return;
    if (!car.bZ || !chBtkOk(car, car.bZ)) car.bZ = chBtkPick(car);
    if (car.bCd > 0) return; if (!car.bZ) { car.bCd = 0; return; }
    const x = car.bZ.foot.x, z = car.bZ.foot.z; car.bCd = CH_TC_HW_CD; car.bZ = null; car.bA = chBtkAng(car, x, z); chBtkPose(car); car.tkB.updateMatrixWorld(true);
    const m = car.tkB.localToWorld(new THREE.Vector3(0, CH_BTK.tip, 0)); chU ??= { hw: [], sh2: [], fx: [], dr: [], fz: [] };
    car.bSh.push({ c: null, own: car, dk: CH_BTK.dmg, x, z, r: me.sense * CH_TC_HW_DR, sx: m.x, sz: m.z, my: m.y, t: CH_TC_HW_AIM, ret: null, in0: null, shell: null, up: false });
  }
  function chBtkFly(car, dt) { if (car.bSh) for (let i = car.bSh.length - 1; i >= 0; i--) { const S = car.bSh[i]; if (chTcHwFly(S, dt)) { const k = car.bSh.indexOf(S); if (k >= 0) car.bSh.splice(k, 1); } } }
  function chBtkGone(car) {   // 부서지면 포신 · 날아가던 포탄도 같이 사라지고 몸은 그을린다
    if (car.tkB) scene.remove(car.tkB); for (const S of car.bSh || []) if (S.shell) scene.remove(S.shell); car.bSh = []; if (car.tkG) for (const m of car.tkG.children) m.material.color.lerp(new THREE.Color(0x16130f), 0.8);
  }
  const chTkR = () => CAR_L * CH_TK_KL / 2;""")
rep("else if (CHAPTER && kind === 'tank') { car.dzl = true; car.massK = 3 /* c1193: 장갑차 미는 힘 3 */;", "else if (CHAPTER && (kind === 'tank' || kind === 'btank')) { car.dzl = true; car.massK = 3 /* c1193: 장갑차 미는 힘 3 */; if (kind === 'btank') { car.big = true; car.massK *= CH_BTK.mass; car.hpK *= CH_BTK.hp; car.kw *= CH_BTK.size; car.kl *= CH_BTK.size; }   /* c1672 */")
rep("    car.gun = { kind: 'tank', foot: car.foot };\n", "    car.gun = { kind: 'tank', foot: car.foot }; if (car.big) chBtkArt(car);   /* c1672 */\n")
K = "CAR_L * CH_TK_KL / 2"
for key, v in [("for (const T of chTanks) if (!T.wreck && !(T.stunT > 0)) {   /* c454 */", 'T'), ("const tk = CHAPTER && o.type === 'car' && o.car.tank, g = tk", 'o.car'), ("for (const tk of tks) { const q =", 'tk'), ("for (const T of chTanks) if (T !== e && !T.wreck", 'T'), ("tk.stunT = Math.max(tk.stunT || 0, T); tk.vx", 'tk'), ("{ const o = tk.obj; if (o && o.hp > dmg)", 'tk'), ("chAcidOn(tk, T); const o = tk.obj;", 'tk'), ("if (t.kind !== 'citizen' && t.tank) { if (t.wreck", 't'), ("R = SIGHT * 1.2 /* c821", 'car'), ("<= z.sense + CAR_L * CH_TK_KL / 2 && !blocked(z.foot.x, z.foot.z, car.x, car.z)) { car.tkSeen = true", 'car'), ("hw = CAR_W * CH_TK_K / 2;", 'car'), ("if (q > CAR_L * CH_TK_KL / 2 + 0.6)", 'car')]:
    line(key, K, 'chTkHL(' + v + ')')
line("hl = chTkHL(car), hw = CAR_W * CH_TK_K / 2;", "CAR_W * CH_TK_K / 2", "CAR_W * CH_TK_K / 2 * (car.big ? CH_BTK.size : 1)")
line("const ek = m.tank ? chTkR() : 0", "chTkR()", "chTkHL(m)")
rep("      o.hpBar.position.set(o.foot.x, 0, o.foot.z).addScaledVector(UP, 1.6);", "      o.hpBar.position.set(o.foot.x, 0, o.foot.z).addScaledVector(UP, o.car && o.car.big ? CH_BTK.bar : 1.6);")
rep("car.dozer ? 0xd9a21b : car.gt ? CH_GT_COL : 0x4a412a);   /* c436: 불도저 노랑 */", "car.dozer ? 0xd9a21b : car.gt ? CH_GT_COL : car.big ? car.tint0 : 0x4a412a);   /* c436: 불도저 노랑 */")
# ── 기동성 ──
line("if (car.tank && !car.tkPh) { let d = hw - car.h;", "const st = 2.2 * dt;", "const st = 2.2 * (car.big ? CH_BTK.mob : 1) * dt;")
rep("* (car.gbike ? 0.8 * 0.85 /* c1650: 15% 낮춤 */ : 1) /* c1556", "* (car.big ? CH_BTK.mob : 1) * (car.gbike ? 0.8 * 0.85 /* c1650: 15% 낮춤 */ : 1) /* c1556")
rep("const v = MELEE * 3 / 2 * (car.dozer || car.dzl ? 1.5 : 1);", "const v = MELEE * 3 / 2 * (car.dozer || car.dzl ? 1.5 : 1) * (car.big ? CH_BTK.mob : 1);")
rep("car.tkPhT = car.dozer || car.dzl ? 2 / 1.5 : 2;", "car.tkPhT = (car.dozer || car.dzl ? 2 / 1.5 : 2) / (car.big ? CH_BTK.mob : 1);")
rep(": rand(2, 3) /* c1256: 절반 (4~6초) */)", ": rand(2, 3) /* c1256: 절반 (4~6초) */ * (car.big ? CH_BTK.rest : 1))")
rep("    carSteer(car, wx, wz, (sp > spd * 1.5 ? 40 : CAR_ACCEL) * dt);\n  }\n  const chTkS", "    carSteer(car, wx, wz, (sp > spd * 1.5 ? 40 : CAR_ACCEL * (car.big ? CH_BTK.mob : 1)) * dt);\n  }\n  const chTkS")
# ── 뚫는 힘 ──
rep("car.tkPh === 'dash' ? Math.max(1, 6 * car.tkM) : 1)) >= CH_TK_WALL_T)", "(car.tkPh === 'dash' ? Math.max(1, 6 * car.tkM) : 1) * (car.big ? CH_BTK.wall : 1))) >= CH_TK_WALL_T)")
rep("if (car.tkPh === 'dash') car.tkM -= 0.3 * dt;", "if (car.tkPh === 'dash') car.tkM -= 0.3 / (car.big ? CH_BTK.mass : 1) * dt;")
rep("if (car && car.tkPh === 'dash') car.tkM -= 0.15; return; }   // c200", "if (car && car.tkPh === 'dash') car.tkM -= 0.15 / (car.big ? CH_BTK.mass : 1); return; }   // c200")
rep("(b.maxHp || 100 * HPK * chObjK()) / 1.2) * chDt;", "(b.maxHp || 100 * HPK * chObjK()) / 1.2) * (car.big ? CH_BTK.mass : 1) * chDt;")
rep("(ds ? 1 + 2 * T.tkM : 1) * chObjK(o);", "(ds ? 1 + 2 * T.tkM : 1) * (T && T.big ? CH_BTK.mass : 1) * chObjK(o);")
rep("if (ds) T.tkM -= 0.6 * chDt;", "if (ds) T.tkM -= 0.6 / (T.big ? CH_BTK.mass : 1) * chDt;")
# ── 대포 ──
rep("    const o = car.obj; if (o) o.foot.set(car.x, 0, car.z);\n    if (car.wreck) {", "    const o = car.obj; if (o) o.foot.set(car.x, 0, car.z);\n    if (car.big) chBtkFly(car, dt);   /* c1672: 날아가는 포탄 */\n    if (car.wreck) {")
rep("    const spd = (car.tkSeen && !car.gt", "    if (car.big) chBtkGun(car, dt);   /* c1672: 대포는 몸과 따로 — 돌진 · 후진 · 멈춤에도 쏜다 */\n    const spd = (car.tkSeen && !car.gt")
rep("if (!car.dozer) chTankSpray(car, dt);", "if (!car.dozer && !car.big) chTankSpray(car, dt);")
rep("    for (const T of chTanks) if (T.gtP) chGtDraw(T, dt);   // c617\n", "    for (const T of chTanks) if (T.gtP) chGtDraw(T, dt);   // c617\n    for (const T of chTanks) if (T.big) chBtkAim(T, dt);   /* c1672 */\n")
rep("    S.ret.scale.setScalar(sc); S.in0.scale.setScalar(S.r / sc); S.ret.children[1]", "    if (S.ret) { S.ret.scale.setScalar(sc); S.in0.scale.setScalar(S.r / sc); } if (S.ret) S.ret.children[1]")
rep("const c = S.c, my = chTcHwMY(); if (c &&", "const c = S.c, my = S.my ?? chTcHwMY(); if (c &&")
rep("* 2 /* c1601: 곡사포 포탄 피해 2배 */, A = { kind: 'citizen',", "* 2 /* c1601: 곡사포 포탄 피해 2배 */ * (S.dk || 1) /* c1672: 탱크 */, A = { own: S.own, kind: 'citizen',")
rep("if (!o || c.wreck || o.dead || !chMach(o)) continue; const d = Math.max(0, Math.hypot(c.x - x, c.z - z) - CAR_W * ck(c) / 2);", "if (!o || c.wreck || o.dead || !chMach(o) || c === A.own /* c1672: 제 포탄에 안 다친다 */) continue; const d = Math.max(0, Math.hypot(c.x - x, c.z - z) - CAR_W * ck(c) / 2);")
rep("    scene.remove(S.ret); if (S.shell) scene.remove(S.shell);\n    const x = S.x", "    if (S.ret) scene.remove(S.ret); if (S.shell) scene.remove(S.shell);\n    const x = S.x")
rep("    if (car.gtP) chGtBoom(car);   // c617: 터렛도 같이 터진다\n", "    if (car.gtP) chGtBoom(car);   // c617: 터렛도 같이 터진다\n    if (car.big) chBtkGone(car);   /* c1672 */\n")
rep("    for (const car of cars) scene.remove(car.g);", "    for (const car of cars) { scene.remove(car.g); if (car.big) chBtkGone(car); }")
# ── 타입 E 루프 로봇 · 길거리 인구 ──
line('const CH_TEC = {', "crowd: 1.3 * 1.25 /* c1661: 25% 더 */", "loop: [[60, 3, 4], [50, 3, 3], [30, 1, 2]] /* c1672: 22초 루프 — [동료 몇부터, 군사 로봇, 진압 로봇] */, whiteY: 1 / 4 /* c1672: 길거리 하양 중 노랑으로 바꿀 몫 */, crowd: 1.3 * 1.25 /* c1661: 25% 더 */ * 0.75 /* c1672: 길거리 전체 4분의 1 줄임 (색마다 같은 비율) */")
rep("chRbT = cd; const m = an >= 50 ? 2 : 1; chRoboOut(m);", "chRbT = cd; if (CH_TYPEE) { const L = CH_TEC.loop.find((q) => an >= q[0]); chRoboOut(L[1]); chRoboOut(L[2], true); return; }   /* c1672 */\n    const m = an >= 50 ? 2 : 1; chRoboOut(m);")
rep("chTeWhite(); chTeCrowd(); }", "chTeWhite(); chTeCrowd(); chTeYellow(); /* c1672 */ }")
rep("  const chTeCrowdN = {};\n", r"""  const chTeCrowdN = {};
  function chTeYellow() {   // c1672: 타입 E — 인구까지 정한 뒤, 길거리 하양의 4분의 1을 노랑으로 (자리 · 무리 그대로 · 다시 채울 때도 노랑)
    const L = bodies.filter((b) => b.kind === 'citizen' && b !== me && !b.police && !b.vig && !b.attacker && !b.guard && !b.military && !b.robot && !b.boss && !b.fixed && !b.space && !spaceOf(b.foot.x, b.foot.z)).sort(() => Math.random() - 0.5), W = L.slice(0, Math.round(L.length * CH_TEC.whiteY)); chTeCrowdN.yellow = [L.length, W.length];
    for (const b of W) { chDemote(b, 'guard'); b.demoted = false;
      for (const Z of chPop.one) { const P = Z[''], j = P.list.indexOf(b); if (j >= 0) { P.list.splice(j, 1); P.want--; Z.guard.list.push(b); Z.guard.want++; } }
      for (const G of chPop.gangs) if (G.members.includes(b)) { const j = G.types.indexOf(''); if (j >= 0) G.types[j] = 'guard'; } }
  }
""")
# ── 타입 A 도로 — 누런기 없이 회색 (흙바닥과 구분) ──
rep("road: '#827f79', patch: 'rgba(58, 56, 52, 0.1)'", "road: '#6b6e72' /* c1672: 누런기 뺀 회색 */, patch: 'rgba(40, 42, 46, 0.12)'")
rep("c = i % 2 ? '168, 156, 132' : '60, 58, 54';", "c = i % 2 ? '160, 163, 168' : '46, 48, 52';")
rep("i % 2 ? 'rgba(200, 194, 180, 0.16)' : 'rgba(40, 38, 34, 0.15)'", "i % 2 ? 'rgba(196, 199, 204, 0.16)' : 'rgba(34, 36, 40, 0.15)'")
open('c1672_patch.py', 'w').write('C1672_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
