import pathlib
s = pathlib.Path('c1539.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
def span(a, b):   # a부터 b 앞까지 (둘 다 한 번만 있어야 한다)
    assert s.count(a) == 1 and s.count(b) == 1, (s.count(a), s.count(b), a[:60], b[:60])
    i = s.index(a); j = s.index(b, i); return s[i:j]

# ── 수치 ──
rep("c.tcTur || c.tcRoof ? 2 * 2 /* c1539: 2배 더 · c1534: 공장 기관포 공격력 2배 */",
    "c.tcTur || c.tcRoof ? 2 * 2 * 2 / 3 /* c1540: 3분의 1 줄임 · c1539: 2배 더 · c1534: 공장 기관포 공격력 2배 */", 2)
rep("* 2 / 3 /* c1539: 3분의 1 줄임 */; chTbBossBar(b);",
    "* 2 / 3 /* c1539: 3분의 1 줄임 */ * 7000 / 10065.288258667504 /* c1540: 군수공장 체력 7000 (스테이지 1 쉬움) */; chTbBossBar(b);")
rep("t.hp = t.maxHp = t.maxHp * 3; /* c1534",
    "t.hp = t.maxHp = t.maxHp * 3 * 5000 / 2571.6689857686706 /* c1540: 기관포 체력 5000 (스테이지 1 쉬움) */; /* c1534")
rep("const chTcBigHp = () => MY_DAMAGE * 9.5 * chGtHpK();",
    "const chTcBigHp = () => MY_DAMAGE * 9.5 * chGtHpK() * 5000 / 2828.157818744237 /* c1540: 건잭 · 박격포 체력 5000 (스테이지 1 쉬움) */;")
rep("if (car.gbike) { car.kw *= 0.7; car.kl *= 0.7; car.hpK *= 0.5; }",
    "if (car.gbike) { car.kw *= 0.7; car.kl *= 0.7; car.hpK *= 0.5; } else if (car.gt) car.hpK *= 3000 / 2828.157818744237;   /* c1540: 건트럭 체력 3000 (스테이지 1 쉬움 · 타입 A · C) */")
rep("c.sight *= 0.85 * 2 / 3 /* c1526",
    "c.sight *= 0.85 * 2 / 3 * 0.8 /* c1540: 20% 더 줄임 · c1526")
rep("c.mesh.material.color.setHex(CH_TR_COL); c.baseCol = CH_TR_COL; return c; }",
    "c.mesh.material.color.setHex(CH_TR_COL); c.baseCol = CH_TR_COL; chTrGun(c); return c; }")
rep("  function chTcTrainee(x, z) {",
    "  let chTrGunM = null;   /* c1540: 훈련병 총 — 약간 어두운 회색 (다른 총은 검정 그대로) */\n"
    "  const chTrGun = (c) => { if (!c.aimGun) return; if (!chTrGunM) { chTrGunM = chGunMat.clone(); chTrGunM.color.setHex(0x6b7078); } c.aimGun.traverse((m) => { if (m.isMesh) m.material = chTrGunM; }); };\n"
    "  function chTcTrainee(x, z) {")
# 전투군인 (타입 C에서는 안 나온다 · 데이터만) 한 방 60 · 체력 300 / 방패 군인 체력 1300 · 한 방 20
rep("const hp = c.maxHp * (sh ? 4 /* c1531: 방패 군인 체력 2배 더 (군인의 4배) */ : 1);",
    "const hp = c.maxHp * (sh ? 1300 : 300) / 425.42 /* c1540: 방패 군인 1300 · 전투군인 300 (스테이지 1 쉬움 · 군인 체력과 따로) */;")
rep("chVig(c); c.hp = c.maxHp = hp;",
    "chVig(c); c.hp = c.maxHp = hp; c.dmgK = (sh ? 20 : 60) / 40.6 /* c1540: 한 방 방패 군인 20 · 전투군인 60 (빨강 40.6 기준) */;")

# ── 방패 군인: 덩치 2배 · 방패는 그림만 · 덩치 스플래시 5단계 · 무게 = 덩치 좀비 ──
rep("const c = chTcMelee(x, z, true); c.tcSh = true;",
    "const c = chTcMelee(x, z, true); c.mesh.scale.setScalar(1.6); c.r *= 1.6; c.halfH = RADIUS * 1.6; /* c1540: 덩치 · 콜라이더 1.6배 (2배에서 20% 줄임) */ c.tcSh = true;")
rep("sm.position.set(x, 0.06, z); scene.add(sm); c.tcShM = sm;",
    "sm.position.set(x, 0.06, z); sm.scale.setScalar(1.6) /* c1540: 몸과 같이 1.6배 */; scene.add(sm); c.tcShM = sm;")
rep("if (CHAPTER && chC) chTcShCol();",
    "if (CHAPTER && chC) chTcFacCol();   /* c1540: 방패 콜라이더 없앰 (방패는 그림만) · 군수공장 콜라이더 */")
rep("c.shR ? 8 /* c1387",
    "c.tcSh ? 8 /* c1540: 방패 군인 무게 = 덩치 좀비 */ : c.shR ? 8 /* c1387")
rep("if (CHAPTER && a && a.tcJack && !a.splashing && v && isZombie(v)) chTcJackSplash(a, v, dmg);",
    "if (CHAPTER && a && a.tcJack && !a.splashing && v && isZombie(v)) chTcJackSplash(a, v, dmg);\n"
    "    if (CHAPTER && a && a.tcSh && !a.splashing && v && isZombie(v)) chTcShSplash(a, v, dmg);   /* c1540: 방패 군인 — 덩치 스플래시 5단계 */")
rep("  function chTcJackSplash(a, v, dmg) {",
    "  function chTcShSplash(a, v, dmg) {            // c1540: 방패 군인 몽둥이 — 덩치 스플래시 5단계 (범위 ×1 · 앞쪽 70도 · 범위 안 좀비도 같은 피해 · 넉백은 맞을 때 규칙 그대로)\n"
    "    const R = (MELEE + (a.r - BODY)) * 1.2 * 2 * 1, fx = v.foot.x - a.foot.x, fz = v.foot.z - a.foot.z, fl = Math.hypot(fx, fz) || 1, cs = Math.cos(35 * Math.PI / 180);\n"
    "    a.splashing = true;\n"
    "    for (const z of zombies.slice()) { if (z === v || !isZombie(z) || !(z === me || z.hp > 0) || !chSameSp(z.space, a.space)) continue; const dx = z.foot.x - a.foot.x, dz = z.foot.z - a.foot.z, d = Math.hypot(dx, dz); if (d > R || d < 1e-3 || (dx * fx + dz * fz) / (d * fl) < cs) continue; landHit(a, z, dmg); }\n"
    "    a.splashing = false;\n"
    "  }\n"
    "  function chTcJackSplash(a, v, dmg) {")
rep("GUARD_CLOSE + (c.jkR || 0) /* c1531 */", "GUARD_CLOSE + (c.jkR || (c.tcSh ? c.r - BODY : 0)) /* c1531 · c1540: 큰 방패 군인 */")
rep("MELEE + (c.jkR || 0) /* c1531: 큰 건잭 */", "MELEE + (c.jkR || (c.tcSh ? c.r - BODY : 0)) /* c1531: 큰 건잭 · c1540: 큰 방패 군인 */")

# ── 군수공장 콜라이더 = 그림 ──
rep("  function chTcShMove(c, dt) {",
    "  function chTcFacCol() {                       // c1540: 군수공장 콜라이더 = 그림 (차대 + 양옆 바퀴) — 좀비 · 사람이 그림 안으로 파고들지 못하게 밀어낸다\n"
    "    const HX = CH_TC_FAC_S / 2 + 0.1, HZ = CH_TC_FAC_S / 2 + 0.9;\n"
    "    for (const M of chC.fac) { if (M.dead) continue; const c = Math.cos(M.g.rotation.y), s = Math.sin(M.g.rotation.y);\n"
    "      const push = (u) => { const r = u.r || BODY, dx = u.foot.x - M.x, dz = u.foot.z - M.z; if (Math.abs(dx) > HZ + r + 0.5 || Math.abs(dz) > HZ + r + 0.5) return;\n"
    "        const lx = dx * c - dz * s, lz = dx * s + dz * c, ex = HX + r - Math.abs(lx), ez = HZ + r - Math.abs(lz); if (ex <= 0 || ez <= 0) return;\n"
    "        let mx = 0, mz = 0; if (ex < ez) mx = (lx < 0 ? -1 : 1) * ex; else mz = (lz < 0 ? -1 : 1) * ez; u.foot.x += mx * c + mz * s; u.foot.z += -mx * s + mz * c; };\n"
    "      for (const z of zombies) if (z === me || z.hp > 0) push(z);\n"
    "      for (const b of bodies) if (b.kind === 'citizen' && b.hp > 0 && !isZombie(b) && !b.fixed && !b.pin && !b.tcFac && !b.turret) push(b); }\n"
    "  }\n"
    "  function chTcShMove(c, dt) {")

# ── 군수공장 증원 단계 (0:15 시계 · 1분마다 1~4단계) ──
rep("  const chTcKind = () =>",
    "  const CH_TC_ST0 = 15, CH_TC_STP = 60;   /* c1540: 0:15에 증원 시계가 돌기 시작 · 1분마다 한 단계 (1:15 · 2:15 · 3:15 · 4:15) */\n"
    "  const chTcStg = () => !chC ? 0 : Math.max(0, Math.min(4, Math.floor((chC.T - CH_TC_ST0) / CH_TC_STP)));\n"
    "  const chTcBnr = (k) => k[2] === 'b' ? ({ b: ['건트럭 출동', '건트럭이 온다'], j: ['건잭 출동', '건잭이 온다'], h: ['박격포 로봇 출동', '박격포 로봇이 온다'] })[k[3]] : ['군수공장 증원 ' + k.slice(2) + '단계', '군수공장이 더 강한 병력을 내보낸다'];   // c1540: 알람 글씨\n"
    "  function chTcStgTick(dt) {                    // c1540: 군수공장 증원 — 타입 A 특공대 시계 · 알람과 같은 연출 (이름 · 초만 다르다) · 공장 파괴 5초 뒤 중간 보스 알람\n"
    "    if (!chC || chSf.won || chRunOver) return; const C = chC;\n"
    "    if (C.bw) for (let i = C.bw.length - 1; i >= 0; i--) { const w = C.bw[i]; if ((w.t -= dt) > 0) continue; C.bw.splice(i, 1); chTcBossOut(w); }\n"
    "    if (!C.cdOn) { if (C.T >= CH_TC_ST0) { C.cdOn = true; C.stg = 0; chSf.hide = false; chSfPop(true); } return; }\n"
    "    if (C.stg >= 4) return;\n"
    "    if (chSf.hide && (chSf.hideT -= dt) <= 0) chSfPop();\n"
    "    const k = chTcStg(); if (k > C.stg) { C.stg = k; chSf.hide = true; chSf.hideT = 8; teamsSpawned++; chBanner.push('tc' + k); }\n"
    "  }\n"
    "  const chTcKind = () =>")
old_disp = span("    if (chC.T < CH_TC_EARLY) { const [x, z] = chTcPut(M, 0, 1);", "    M.pop = 0.35; const [px, pz] = chTcW(M, CH_TC_FAC_S / 2 + 0.5, 0);")
rep(old_disp,
    "    const k = chTcStg();   /* c1540: 증원 단계별 병력 — 0 훈련병 · 1 훈련병 + 군사 로봇 · 2 군인 + 군사 로봇 · 3 방패 군인 + 훈련병 · 4 방패 군인 + 저격수 (방패 군인과 같이 나온 한 명은 따까리) · 전투군인은 안 나온다 */\n"
    "    if (k <= 2) { const F = k === 0 ? ['tr'] : k === 1 ? ['tr', 'robot'] : ['soldier', 'robot']; F.forEach((t, i) => { const [x, z] = chTcPut(M, i, F.length); hunt(t === 'tr' ? chTcTrainee(x, z) : chTcGun(x, z, t)); }); }\n"
    "    else { const [x, z] = chTcPut(M, 0, 1), Ld = chTcShield(x, z), F = [k === 3 ? 'tr' : 'sniper'];\n"
    "      Ld.tbPv.x = x - M.ux * 1.2; Ld.tbPv.z = z - M.uz * 1.2;\n"
    "      F.forEach((t, i) => { const [bx, bz] = chTcW(M, CH_TC_FAC_S / 2 + 1.3, (i - (F.length - 1) / 2) * 0.9), c = t === 'tr' ? chTcTrainee(bx, bz) : chTcGun(bx, bz, t); c.slotA = Math.random() * Math.PI * 2; c.slotK = rand(0.2, 0.75); c.tbLd = Ld; Ld.tbF.push(c); });\n"
    "    }\n")
# 출동 쿨타임 줄
i = s.index("        C.sp += (CH_TC_CD - CH_TC_CD_DN * C.dn) / L.length"); j = s.index("(안 멈춘다) */", i) + len("(안 멈춘다) */")
rep(s[i:j], "        C.sp += [0, 25, 30, 35, 40][L.length] / L.length * Math.pow(0.9, Math.max(0, Math.min(6, Math.floor((C.T - CH_TC_ST0 - 300) / 10)))) /* c1540: 공장 하나가 다시 내보내기까지 40 · 35 · 30 · 25초 (남은 4 · 3 · 2 · 1곳) · 5:15부터 10초마다 10%씩 (6:15에 멈춤) */")
# 중간 보스 — 공장이 부서지고 5초 뒤 알람과 함께
old_gone = span("  function chTcFacGone(M) {", "    Q.pop = 0.6;\n  }\n") + "    Q.pop = 0.6;\n  }\n"
rep(old_gone,
    "  function chTcFacGone(M) {                     // 공장 파괴 — 1 · 2 · 3번째에 중간 보스 하나 (건트럭 · 건잭 · 박격포, 순서는 판마다 랜덤) · c1540: 5초 뒤 알람과 함께 나온다\n"
    "    const L = chC.fac.filter((q) => !q.dead), u = chC.bq[chC.dn - 1]; if (!L.length || !u) return;\n"
    "    (chC.bw = chC.bw || []).push({ t: 5, u, mx: M.x, mz: M.z });\n"
    "  }\n"
    "  function chTcBossOut(w) {                     // c1540: 남은 공장 중 부서진 공장에서 가장 먼 곳(같으면 랜덤) 앞에서 나온다\n"
    "    const L = chC.fac.filter((q) => !q.dead); if (!L.length) return;\n"
    "    let far = -1, F = []; for (const q of L) { const d = Math.hypot(q.x - w.mx, q.z - w.mz); if (d > far + 1e-4) { far = d; F = [q]; } else if (d > far - 1e-4) F.push(q); }\n"
    "    const Q = F[Math.floor(Math.random() * F.length)], [x, z] = chTcW(Q, CH_TC_FAC_S / 2 + 3.6, 0);\n"
    "    teamsSpawned++; chBanner.push('tcb' + w.u);\n"
    "    if (w.u === 'b') chBossSpawn({ at: [x, z] }, 'gtruck'); else if (w.u === 'j') chTcJack(x, z).mopHunt = true; else chTcHow(x, z);\n"
    "    Q.pop = 0.6;\n"
    "  }\n")
rep("if (CH_TYPEC) { chTcTick(dt); chSfHud(); return; }", "if (CH_TYPEC) { chTcTick(dt); chTcStgTick(dt) /* c1540 */; chSfHud(); return; }")
rep("    if (!chSf.on || chSf.boss) return;\n    chSfHud();", "    if (!(chSf.on || (CH_TYPEC && chC && chC.cdOn) /* c1540 */) || chSf.boss) return;\n    chSfHud();")
rep("(chSf.n >= chBossN() - 1 ? 'sfpopb' : 'sfpop')", "(!CH_TYPEC && chSf.n >= chBossN() - 1 ? 'sfpopb' : 'sfpop')")
rep("    if (CH_TYPEB && chB && chB.mop && !chSf.won && !chRunOver) s =",
    "    if (CH_TYPEC && chC && chC.cdOn && chC.stg < 4 && !chSf.hide && !chSf.won && !chRunOver) s = (chC.stg === 0 ? '군수공장 증원까지 ' : '다음 군수공장 증원까지 ') + Math.max(0, Math.ceil(CH_TC_ST0 + CH_TC_STP * (chC.stg + 1) - chC.T)) + '초';   /* c1540: 특공대 시계와 같은 자리 · 같은 연출 */\n"
    "    if (CH_TYPEB && chB && chB.mop && !chSf.won && !chRunOver) s =")
rep("boss = bk === 'boss', tbq = bk === 'tb';", "boss = bk === 'boss', tbq = bk === 'tb', tcq = typeof bk === 'string' && bk.startsWith('tc') ? chTcBnr(bk) : null /* c1540: 군수공장 증원 · 중간 보스 */;")
rep("<b>${boss ? '보스 출동'", "<b>${tcq ? tcq[0] : boss ? '보스 출동'")
rep("<i>${tbq ? '진압대가 이쪽으로 온다'", "<i>${tcq ? tcq[1] : tbq ? '진압대가 이쪽으로 온다'")

# ── 이름: 군수공장 ──
rep('<div class="v">공장 파괴</div><div class="bn">이동 공장 8곳 모두 파괴</div>', '<div class="v">군수공장 파괴</div><div class="bn">군수공장 4곳 모두 파괴</div>')
rep("'공장 파괴 · 남은 공장 '", "'군수공장 파괴 · 남은 군수공장 '")
rep("CH_TYPEC ? '공장 파괴' /* c1515 */", "CH_TYPEC ? '군수공장 파괴' /* c1515 · c1540 */")

pathlib.Path('c1540_patch.py').write_text('C1540_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
