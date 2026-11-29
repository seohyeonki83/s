import pathlib
s = pathlib.Path('c616.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))
def cut(a0, a1):   # a0 ... a1 (a1 포함) 구간 그대로
    i = s.index(a0); assert s.count(a0) == 1; j = s.index(a1, i) + len(a1); return s[i:j]

# ── 보스 정보: 난이도마다 하나 (Type A) ──
rep("  const CH_STORY = { t: '", """  const CH_BOSS_D = { e: ['건트럭', '터렛을 싣고 무리 둘레를 맴도는 군용 트럭', 'gtruck'], n: ['불도저 2대', '벽을 부수며 돌진하는 불도저', 'dozer'], h: ['장갑차', '기관총을 쏘며 밀고 오는 장갑차', 'tank'] };   /* c617: 챕터 A형 — 쉬움 건트럭 · 보통 불도저 · 어려움 장갑차 (군인차 부대는 빠짐) */
  const chBossI = (n, d) => n === 3 ? CH_STG_INFO[3].boss : CH_BOSS_D[d];
  const chJosa = (w, a, b) => { const c = w.charCodeAt(w.length - 1) - 0xac00; return w + (c >= 0 && c < 11172 && c % 28 ? a : b); };
  const CH_STORY = { t: '""")
rep("d === 'e' ? '특공대 3번 물리치기' : d === 'n' ? '특공대 4번 물리치기' : '보스 물리치기';", "'보스 물리치기';   /* c617 */")
rep("""      if (d === 'h') h += `<div class="cd bs"><div class="k">보스</div><img src="${I.boss[2] === 'bbot' ? CH_BBOT_IMG : CH_BOSS_IMG[I.boss[2]]}" alt=""><div class="bn">${I.boss[0]}</div><div class="bbt">${I.boss[1]}</div></div>`;""",
    """      { const BI = chBossI(n, d); if (n !== 3 || d === 'h') h += `<div class="cd bs"><div class="k">보스</div><img src="${BI[2] === 'bbot' ? CH_BBOT_IMG : CH_BOSS_IMG[BI[2]] || CH_BOSS_IMG.tank}" alt=""><div class="bn">${BI[0]}</div><div class="bbt">${BI[1]}</div></div>`; }   /* c617: 난이도마다 보스 */""")
rep("(CH_DIF === 'h' ? CH_STG_INFO[CH_STG].boss[0] + ' 물리치기' : '특공대 ' + (CH_DIF === 'e' ? 3 : 4) + '번 물리치기')", "(chBossI(CH_STG, CH_DIF)[0] + ' 물리치기')")
rep("CH_STG_INFO[CH_STG].boss[0] + '가 온다'", "chJosa(chBossI(CH_STG, CH_DIF)[0], '이', '가') + ' 온다'")

# ── 출동 순서: 쉬움 2번째 · 보통 3번째 · 어려움 4번째 차례에 특공대 대신 보스 ──
old = cut("        if (chSf.n <= 3) chQueueTeam(chSf.n - 1);", "chSf.boss = true;   // 마지막 차례 — 시계는 여기까지")
rep(old, """        if (chSf.n < chBossN()) chQueueTeam(chSf.n - 1);
        else { teamsSpawned++; chBanner.push('boss'); teamWait.push({ boss: true, kind: chBossKind(), t: 0, seg: teamSeg(), hold: true }); }   /* c617: 특공대 대신 보스 */
        if (chSf.n >= chBossN()) chSf.boss = true;   // 마지막 차례 — 시계는 여기까지""")
rep("    } else if (!CH_RUN || CH_DIF === 'h') {\n      chSf.T += dt;\n      const alive = chBossAlive();", "    } else {   /* c617: 모든 난이도 — 보스가 살아 있는 동안 15초마다 군인 2 · 보스와 그 군인을 다 잡으면 클리어 */\n      chSf.T += dt;\n      const alive = chBossAlive();")
old = cut("    if (CH_RUN && CH_DIF !== 'h' && chSf.boss && !chSf.won && (chSf.chk -= dt) <= 0)", "// c505: 쉬움 · 보통 — 특공대를 다 물리쳤다\n")
rep(old, "")
rep("  const chSfLast = () => CH_DIF === 'e' ? 3 : 4;", "  const chSfLast = () => CH_DIF === 'e' ? 3 : 4;\n  const chBossN = () => !CH_RUN ? 4 : CH_DIF === 'e' ? 2 : CH_DIF === 'n' ? 3 : 4;   /* c617: 보스가 나오는 차례 */\n  const chBossKind = () => !CH_RUN ? 'dozer' : CH_DIF === 'e' ? 'gtruck' : CH_DIF === 'n' ? 'dozer' : 'tank';")
rep("    if (CH_STG === 1 && CH_RUN) return chCvy.some(", "    if (chCvy.length) return chCvy.some(")
rep("bossNext = chSf.n >= 3 && (!CH_RUN || CH_DIF === 'h');", "bossNext = chSf.n >= chBossN() - 1;   /* c617 */")
rep("(chSf.n >= 3 ? 'sfpopb' : 'sfpop')", "(chSf.n >= chBossN() - 1 ? 'sfpopb' : 'sfpop')")
rep("    if (CH_DIF !== 'h') {\n      for (const b of bodies) if (b.kind === 'citizen' && b.sfw && b.sfw <= chSfLast())", "    if (!CH_RUN) {   /* c617: 본편은 모두 보스 */\n      for (const b of bodies) if (b.kind === 'citizen' && b.sfw && b.sfw <= chSfLast())")
rep("    if (CH_DIF !== 'h') return `특공대 ${chSfLast()}번 물리치기 (${chSfDone()}/${chSfLast()})`;\n", "")
rep("if (w.kind === 'tank' || w.tank) chBossSpawn(w.seg, 'tank'); else {", "if (w.kind === 'tank' || w.tank) chBossSpawn(w.seg, 'tank'); else if (w.kind === 'gtruck') chBossSpawn(w.seg, 'gtruck'); else {")

# ── 건트럭 몸 ──
rep("if (CHAPTER && kind === 'tank') { car.dzl = true;", "if (CHAPTER && kind === 'gtruck') { car.gt = true; car.massK = 1; car.hpK *= 0.8 * 0.8 * 0.75 * 0.85 * 0.8; car.kw = CH_TK_K * 0.8; car.kl = CH_TK_KL * 0.8; car.tint0 = CH_GT_COL; }   /* c617: 건트럭 — 체력 · 크기 = 불도저의 80% · 미는 힘 = 불도저의 절반 */ else if (CHAPTER && kind === 'tank') { car.dzl = true;")
rep("    car.g.scale.set(CH_TK_K, 1, CH_TK_K);\n    K[0].material.color.setHex(0x3c4a2a);", "    car.g.scale.set(CH_TK_K * (car.gt ? 0.8 : 1), 1, CH_TK_K * (car.gt ? 0.8 : 1));\n    K[0].material.color.setHex(car.gt ? CH_GT_COL : 0x3c4a2a);")
rep("tr.position.set(0, 0.001, sd * (CAR_W / 2 - 0.065)); tr.renderOrder = -0.445; car.g.add(tr); }", "tr.position.set(0, 0.001, sd * (CAR_W / 2 - 0.065)); tr.renderOrder = -0.445; tr.visible = !car.gt; car.g.add(tr); }")
rep("    }   // c170: 포탑 — 돌아간다\n", """    }   // c170: 포탑 — 돌아간다
    if (car.gt) {                              // c617: 건트럭 — 진한 국방색 · 몸 밖으로 튀어나온 두꺼운 바퀴 6개 · 앞 운전석 · 뒤 짐칸 (포탑은 진짜 터렛을 싣는다)
      tg.visible = false; const Lb = CAR_L * 0.78 * 0.85;
      for (const sd of [-1, 1]) for (const wx of [-0.43, -0.05, 0.4]) car.g.add(mg(0.3, 0.17, wx * Lb, sd * (CAR_W / 2 + 0.005), 0x0d0f0b, -10), mg(0.12, 0.06, wx * Lb, sd * (CAR_W / 2 + 0.03), 0x4a4f44, -9));
      car.g.add(mg(Lb * 0.6, CAR_W * 0.84, -Lb * 0.15, 0, 0x263018, 0), mg(0.3, CAR_W * 0.9, Lb / 2 - 0.17, 0, 0x1c2412, 1), mg(0.09, CAR_W * 0.66, Lb / 2 - 0.06, 0, 0x7fb4d6, 2));   // 짐칸 · 운전석 · 앞 창
    }
""")
rep("    chTank = car; chTanks.push(car);   // c454\n", "    chTank = car; chTanks.push(car);   // c454\n    if (car.gt) chGtMount(car);   // c617\n")
rep("    car.burstN = 0; if (!car.dozer) chTankSpray(car, dt);", "    car.burstN = 0; if (car.gt) { if (car.rubBack > 0) car.rubBack -= dt; chGtFire(car, dt); chGtMove(car, dt, spd); return; }   /* c617: 건트럭 — 터렛 사격 · 맴돌기 */ if (!car.dozer) chTankSpray(car, dt);")
rep("    if (chTankWalls(car, dt)) {\n", "    if (chTankWalls(car, dt)) {\n      car.gtWallT = clock;   // c617\n")
rep("if ((sg.tkT = (sg.tkT || 0) + dt * (car.tkPh === 'dash' ? Math.max(1, 6 * car.tkM) : 1)) >= CH_TK_WALL_T)", "if ((sg.tkT = (sg.tkT || 0) + dt * (car.gt ? (car.gtPh === 'out' ? 0.6 : car.gtSt >= 2 ? 0.5 : 0) : car.tkPh === 'dash' ? Math.max(1, 6 * car.tkM) : 1)) >= CH_TK_WALL_T)   /* c617: 건트럭은 빠져나갈 때 조금씩 · 오래 막혔을 때 더 조금씩 */")
rep("hu = CAR_L * CH_TK_KL / 2 * 0.92, hv = CAR_W * CH_TK_K / 2 * 0.92, R = hu + hv;", "hu = CAR_L * car.kl / 2 * 0.92, hv = CAR_W * car.kw / 2 * 0.92, R = hu + hv;   /* c617: 차마다 크기 */")
rep("hl = CAR_L * CH_TK_KL / 2 + b.r, hw = CAR_W * CH_TK_K / 2 + b.r,", "hl = CAR_L * car.kl / 2 + b.r, hw = CAR_W * car.kw / 2 + b.r,")
rep("hl = CAR_L * CH_TK_KL / 2 + 0.5, hw = CAR_W * CH_TK_K / 2 + 0.5, L = [];", "hl = CAR_L * car.kl / 2 + 0.5, hw = CAR_W * car.kw / 2 + 0.5, L = [];")
rep("(CHAPTER && car.tank ? (car.dozer ? 0.85 : 0.85 * 1.5) : 1)", "(CHAPTER && car.tank ? (car.dozer || car.gt ? 0.85 : 0.85 * 1.5) : 1)   /* c617: 건트럭 깔아뭉개기 = 불도저와 같게 */")
rep("car.dozer ? 0xd9a21b : 0x3c4a2a);   /* c436: 불도저 노랑 */", "car.dozer ? 0xd9a21b : car.gt ? CH_GT_COL : 0x3c4a2a);   /* c436: 불도저 노랑 */")
rep("  function chTankDead(car) {\n", "  function chTankDead(car) {\n    if (car.gtP) chGtBoom(car);   // c617: 터렛도 같이 터진다\n")
rep("    const car = chTank; if (!car || !car.tracer) return;\n    if (car.tkTur && !car.wreck) {", "    for (const T of chTanks) if (T.gtP) chGtDraw(T, dt);   // c617\n    const car = chTank; if (!car || !car.tracer) return;\n    if (car.tkTur && !car.wreck) {")

GT = r"""
  // ── c617: 건트럭 — 교차로 터렛을 지붕에 싣고 내 무리 둘레(터렛 사거리의 85%)를 맴돌며 쏜다. 무리에 막히거나 너무 안으로 들어오면 바깥으로 빠져나간다 (이때만 건물을 조금씩 부순다) ──
  //   터렛 = 교차로 터렛과 같은 몸 (공격 · 연사 · 사거리 그대로) · 체력과 부딪힘은 없다 (몸 목록에서 빼서 누구도 노리거나 밀지 못한다) · 트럭이 터지면 같이 터진다
  const CH_GT_COL = 0x2e3a1e, CH_GT_BACK = 0.45;
  function chGtMount(car) {
    chNoMix = true; const sv = chSfTag; chSfTag = 0;
    const t = addCitizen(car.x, car.z, square(car.x, car.z), 'soldier');
    chSfTag = sv; chNoMix = false;
    t.robot = t.turret = true; t.noLure = true; t.fixed = true; t.met = true; t.sleep = false; t.tick = 0;
    t.r = BODY * 1.35; t.halfH = RADIUS * 1.35; t.mesh.scale.setScalar(1.35); t.mesh.geometry = chSqGeo; t.mesh.material.color.setHex(0x4d5560); chAddGun(t, 0.6, 0.2, 0x1a1d21);
    for (const L of t.mesh.children.slice()) if (L.geometry === chTurLeg) t.mesh.remove(L);   // 땅에 박는 고정대는 뺀다
    const i = bodies.indexOf(t); if (i >= 0) bodies.splice(i, 1);
    for (const o of [t.hpBar, t.icon, t.gauge]) if (o) { o.visible = false; scene.remove(o); }
    t.atkT = 0.5; t.burstN = 0; t.space = null; t.gtCar = car; car.gtP = t; car.gtPh = 'orbit'; car.gtDir = Math.random() < 0.5 ? 1 : -1; car.gtSt = 0;
  }
  function chGtSeat(car) { const t = car.gtP; t.foot.set(car.x - Math.cos(car.h) * CH_GT_BACK, 0, car.z - Math.sin(car.h) * CH_GT_BACK); t.space = null; }
  function chGtFire(car, dt) {                 // 교차로 터렛과 같은 사격 — 사거리 안 가장 가까운 좀비에게 8발 연사, 공격 간격마다
    const t = car.gtP; if (!t) return;
    chGtSeat(car);
    if (t.atkT > 0) t.atkT -= dt;
    if (t.burstN > 0 && (t.burstT -= dt) <= 0) soldierBullet(t);
    if (t.atkT <= 0 && t.burstN <= 0) { const z = nearestZombie(t, t.sight, true); t.foe = z; if (z) { t.burstN = 8; t.burstT = 0; t.burstZ = z; t.burstX = z.foot.x; t.burstZz = z.foot.z; t.atkT = HIT_EVERY; } }
  }
  function chGtMove(car, dt, spd) {
    const me0 = isZombie(me) ? me : bodies.find(isZombie);
    if (!me0) { car.tkV = 0; carSteer(car, 0, 0, CAR_ACCEL * dt); return; }
    const R = (car.gtP ? car.gtP.sight : SIGHT) * 0.85, dx = car.x - me0.foot.x, dz = car.z - me0.foot.z, d = Math.hypot(dx, dz) || 1e-3;
    if ((car.gtCk = (car.gtCk || 0) - dt) <= 0) {   // 0.5초마다 얼마나 움직였나 (거의 못 움직이면 막힌 것)
      car.gtCk = 0.5; const mv = car.gtLX === undefined ? 9 : Math.hypot(car.x - car.gtLX, car.z - car.gtLZ); car.gtLX = car.x; car.gtLZ = car.z;
      car.gtSt = mv < spd * 0.5 * 0.3 ? car.gtSt + 1 : 0;
    }
    const out = () => { car.gtPh = 'out'; car.gtT = 2.5; const a = Math.atan2(dz, dx) + car.gtDir * 0.5; car.gtOx = Math.cos(a); car.gtOz = Math.sin(a); car.gtSt = 0; };
    if (car.gtPh === 'out') {                  // 빠져나가기 — 내 반대쪽으로 (조금 비스듬히)
      if ((car.gtT -= dt) <= 0 || d > R * 1.1) { car.gtPh = 'orbit'; car.gtSt = 0; car.gtFlip = false; car.tkPh = null; }
      else {   // 뚫고 나간다 — 무리에 느려지지 않는다 (돌진 피해 배율은 없음 · 미는 힘은 무게 그대로)
        const v = spd * 1.2, want = Math.atan2(car.gtOz, car.gtOx); let dh = want - car.h; dh = Math.atan2(Math.sin(dh), Math.cos(dh)); car.h += Math.max(-3 * dt, Math.min(3 * dt, dh));
        car.tkPh = 'gtout'; car.tkV = v; car.rev = false; chTankSmoke(car, dt); carSteer(car, Math.cos(car.h) * v, Math.sin(car.h) * v, CAR_ACCEL * dt); return;
      }
    }
    if (d < R * 0.45) { out(); return; }   // 너무 안으로 들어왔다
    if (car.gtSt >= 3 && d <= R * 1.3) {                       // 1.5초 동안 막혔다 — 벽이면 한 번은 반대로 돈다 · 무리거나 또 막히면 빠져나간다
      if (clock - (car.gtWallT ?? -9) < 0.6 && !car.gtFlip) { car.gtDir *= -1; car.gtFlip = true; car.gtSt = 0; }
      else { out(); return; }
    }
    car.tkPh = null; let wx = 0, wz = 0; const v = spd * (car.loadK ?? 1);
    if (d > R * 1.3) {                         // 멀리 있으면 길을 따라 다가온다 — 가까우면 동료가 나한테 오는 길(흐름), 멀면 구역 길목
      let w = null; if (me0 === me) { cfFresh(); if (cfReady && cfDist(car.x, car.z) < Infinity) w = cfStep({ foot: { x: car.x, z: car.z } }); }
      const r = w || chRoute({ foot: { x: car.x, z: car.z }, laneK: 0 }, me0.foot.x, me0.foot.z), ex = r[0] - car.x, ez = r[1] - car.z, l = Math.hypot(ex, ez) || 1;
      wx = ex / l * v; wz = ez / l * v;
    } else {                                   // 둘레 원을 따라 돈다
      const a = Math.atan2(dz, dx) + car.gtDir * 0.55, tx = me0.foot.x + Math.cos(a) * R, tz = me0.foot.z + Math.sin(a) * R, ex = tx - car.x, ez = tz - car.z, l = Math.hypot(ex, ez) || 1;
      wx = ex / l * v; wz = ez / l * v;
    }
    car.tkV = spd; car.rev = false;
    const sp = Math.hypot(car.vx, car.vz);
    carSteer(car, wx, wz, (sp > spd * 1.5 ? 40 : CAR_ACCEL) * dt);
  }
  function chGtDraw(car, dt) {                 // 터렛 그림 · 총알 선 (몸 목록 밖이라 여기서 그린다)
    const t = car.gtP; if (!t) return;
    if (!car.wreck) chGtSeat(car);
    t.mesh.visible = car.g.visible !== false;
    t.mesh.position.copy(t.foot).addScaledVector(UP, 0.06);   // 지붕 위에 납작하게 (땅에 선 몸처럼 위로 띄우지 않는다)
    if (t.recoilT >= 0) { const k = t.recoilT < 0.04 ? t.recoilT / 0.04 : Math.pow(Math.max(0, 1 - (t.recoilT - 0.04) / 0.3), 2); t.mesh.position.x += t.recoilX * 0.2 * k; t.mesh.position.z += t.recoilZ * 0.2 * k; if ((t.recoilT += dt) > 0.34) t.recoilT = -1; }
    if (t.aimGun) chGunAim(t);
    const tr = t.tracer; if (!tr) return;
    tr.visible = t.shotT >= 0 && !!t.shotAt;
    if (!tr.visible) { t.shotT = -1; return; }
    const p = t.shotAt.foot, ex = p.x - t.foot.x, ez = p.z - t.foot.z, L = Math.hypot(ex, ez) || 1e-3;
    tr.position.set(t.foot.x + ex / 2, 0, t.foot.z + ez / 2).addScaledVector(UP, RADIUS); tr.rotation.y = -Math.atan2(ez, ex); tr.scale.set(L, 1, 1);
    tr.material.opacity = 1 - t.shotT / SHOT_FLASH;
    if ((t.shotT += dt) >= SHOT_FLASH) t.shotT = -1;
  }
  function chGtBoom(car) {                     // 트럭과 같이 터진다
    const t = car.gtP; car.gtP = null; if (!t) return;
    boom(t.foot.x, t.foot.z); dust(t.foot.x, t.foot.z, 12, 1.6); debris(t.foot.x, t.foot.z, 12, [0x4d5560, 0x2a2f35, 0x151515], 0.35, 6);
    scene.remove(t.mesh); if (t.tracer) { t.tracer.visible = false; scene.remove(t.tracer); }
  }
"""
rep("  function chTankFoe(car) {", GT.lstrip('\n') + "  function chTankFoe(car) {")
GI = pathlib.Path('gt_img.txt').read_text().strip()
rep('  const CH_STG_INFO = {   // c539', '  CH_BOSS_IMG.gtruck = "' + GI + '";   // c617: 건트럭 그림\n  const CH_STG_INFO = {   // c539')
pathlib.Path('c617_patch.py').write_text('C617_R = ' + repr(R) + '\n')
print(len(R))
