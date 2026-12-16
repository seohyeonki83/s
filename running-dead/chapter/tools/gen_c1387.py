import pathlib
s = pathlib.Path('c1386.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
# ── c1387: 타입 B 3단계 — 보스 수비 (바리케이드 3 · 병력) · 제작 머신 2대 · 방패 로봇 · 핵 호위 규칙 ──
rep(r"""    if (CHAPTER && (c.gar || c.noMaster)) { c.master = null; return null; }""",
    r"""    if (CHAPTER && c.tbG) return chTbMaster(c);   /* c1387: 핵 호위 */
    if (CHAPTER && (c.gar || c.noMaster)) { c.master = null; return null; }""")
rep(r"""if (b.kind === 'citizen' && b.sniper && !(CHAPTER && b.gar))""",
    r"""if (b.kind === 'citizen' && b.sniper && !(CHAPTER && (b.gar || b.core)))""")
rep(r"""    if (c.recall && Math.hypot(c.foot.x - m.foot.x, c.foot.z - m.foot.z) <= GUARD_DOMAIN + (m.tank ? chTkR() : 0)) c.recall = false;
    const ek = m.tank ? chTkR() : 0; let tx = m.foot.x + Math.cos(c.slotA) * (GUARD_NEAR * c.slotK + ek), tz = m.foot.z + Math.sin(c.slotA) * (GUARD_NEAR * c.slotK + ek);""",
    r"""    if (c.recall && Math.hypot(c.foot.x - m.foot.x, c.foot.z - m.foot.z) <= (m.core ? CH_TB_DOM : GUARD_DOMAIN) + (m.tank ? chTkR() : 0)) c.recall = false;
    const ek = m.tank ? chTkR() : 0, nr = m.core ? CH_TB_DOM : GUARD_NEAR; let tx = m.foot.x + Math.cos(c.slotA) * (nr * c.slotK + ek), tz = m.foot.z + Math.sin(c.slotA) * (nr * c.slotK + ek);""")
rep(r"""    const lim = (c.inRange ? GUARD_DOMAIN_FIGHT : GUARD_DOMAIN) + (m.tank ? chTkR() : 0);   /* c176 */""",
    r"""    const lim = m.core ? (c.state === 'fight' && !c.recall ? CH_TB_DOMF : CH_TB_DOM) /* c1387: 핵 — 지배 = 내 처음 지배 거리의 1/3 · 공격 지배 = 내 공격 지배 거리의 2/3 */ : (c.inRange ? GUARD_DOMAIN_FIGHT : GUARD_DOMAIN) + (m.tank ? chTkR() : 0);   /* c176 */""")
rep(r"""    c.force = c.state === 'lured' ? LURED_FORCE : c.sniper ? 5 :""",
    r"""    c.force = c.shR ? 8 /* c1387: 방패 로봇 = 덩치 변이 좀비 */ : c.state === 'lured' ? LURED_FORCE : c.sniper ? 5 :""")
rep(r"""    if (c.stunT > 0) { c.stunT -= dt; c.vel.set(0, 0); return; }
    { const k = chSlowK(c); if (k < 1) dt *= k; }""",
    r"""    if (c.stunT > 0) { c.stunT -= dt; c.vel.set(0, 0); return; }
    if (CHAPTER && c.shP) { c.vel.set(0, 0); return; }   /* c1387: 방패 조각 */
    if (CHAPTER && c.shR) { chTbShMove(c, dt * chSlowK(c)); return; }   /* c1387: 방패 로봇 — 공격 없음 */
    { const k = chSlowK(c); if (k < 1) dt *= k; }""")
rep(r"""    const t = chLzOn(b) ? b.lzZ : b.foe || b.shotAt;
    if (t && t.foot) {""",
    r"""    const t = b.shR ? null : chLzOn(b) ? b.lzZ : b.foe || b.shotAt;
    if (t && t.foot) {""")
rep(r"""    const dx = b.vel.x, dz = b.vel.y;
    if (Math.abs(dx) + Math.abs(dz) < 1e-4) return;""",
    r"""    const dx = b.shR ? Math.cos(b.shA) : b.vel.x, dz = b.shR ? Math.sin(b.shA) : b.vel.y;
    if (Math.abs(dx) + Math.abs(dz) < 1e-4) return;""")
rep(r"""    boom(c.foot.x, c.foot.z); dust(c.foot.x, c.foot.z, 12, 1.6); debris(c.foot.x, c.foot.z, 12, [0x785c31, 0x2a2f35, 0x151515], 0.35, 6);""",
    r"""    if (CHAPTER && c.shP) { chTbShPartDie(c); return; } if (CHAPTER && c.shR) chTbShDie(c);   /* c1387: 방패와 몸은 같이 터진다 */
    boom(c.foot.x, c.foot.z); dust(c.foot.x, c.foot.z, 12, 1.6); debris(c.foot.x, c.foot.z, 12, [0x785c31, 0x2a2f35, 0x151515], 0.35, 6);""")
rep(r"""if (!r || c.tank || c.boss || c.bBoss || c.mad || c.turret""",
    r"""if (!r || c.tank || c.boss || c.bBoss || c.mad || c.shR || c.shP || c.turret""")
rep(r"""barUp = b === me || (b.hp < b.maxHp && !(CHAPTER && b.prop));""",
    r"""barUp = b === me || (b.hp < b.maxHp && !(CHAPTER && (b.prop || b.shP)));""")
rep(r"""    if (a.fixed && b.fixed) return;
    if (a.target === b || b.target === a) return;""",
    r"""    if (a.fixed && b.fixed) return;
    if ((a.shP && !isZombie(b)) || (b.shP && !isZombie(a))) return;   /* c1387: 방패는 좀비만 막는다 */
    if ((a.shR && b.core) || (b.shR && a.core)) return;   /* c1387: 방패 로봇은 핵에 안 걸린다 (머신에서 나와 핵 앞으로 돌아 나간다) */
    if (a.target === b || b.target === a) return;""")
rep(r"""    if (chBar) for (const X of chBar.X) chTbBar(X);
    updateCarObs();
    chB = { base, inside: cores, cores, cz, entered: false, inN, T: 0, lim: CH_TB_LIM[CH_DIF], zi: CH_MAP.zones.length - 1, hold: false, sqT: 0, sqN: 0 };""",
    r"""    if (chBar) for (const X of chBar.X) chTbBar(X);
    const def = chTbDef(cx, cz), mk = [-1, 1].map((sg, i) => chTbMachine(cx + sg * (n > 1 ? 4.2 : 3.2), R[1] + 2.1, i));
    updateCarObs();
    chB = { base, inside: cores, cores, cz, entered: false, inN, T: 0, lim: CH_TB_LIM[CH_DIF], zi: CH_MAP.zones.length - 1, hold: false, sqT: 0, sqN: 0, def, mk, act: false, actT: 0, sh: [], made: [], hT: 0, hP: { x: cx, z: cz + 8 } };""")
rep(r"""    if (!chSf.won && chB.cores.every((c) => !chTbAlive(c))) chSf.won = true;   // 핵을 다 부수면 클리어""",
    r"""    chTbBossTick(dt);   /* c1387 */
    if (!chSf.won && chB.cores.every((c) => !chTbAlive(c))) chSf.won = true;   // 핵을 다 부수면 클리어""")
rep(r"""  const chTbAlive = (c) => c.kind === 'citizen' && chExists(c);""",
    r"""  const chTbAlive = (c) => c.kind === 'citizen' && chExists(c);
  // ── c1387: 보스 수비 · 제작 머신 · 방패 로봇 ──
  const CH_TB_DOM = DOMAIN / 3, CH_TB_DOMF = DOMAIN_FIGHT * 2 / 3;   // 핵의 지배 거리 (약 2.0) · 공격 지배 거리 (약 10.0)
  const CH_TB_MK_T = 10, CH_TB_MK_WORK = 3;   // 제작 머신 — 1대가 10초에 하나 (둘이 5초 엇갈림) · 나오기 전 3초 덜컹거린다
  const CH_TB_MIX = { e: [0, 0.25], n: [0.2, 0.25], h: [0.2, 0.25] };   // [방패 로봇, 군인] · 나머지는 군사 로봇
  const CH_TB_SH_R = 1.58, CH_TB_SH_ARC = 0.92, CH_TB_SH_D = 3.4, CH_TB_SH_HPK = 0.7;   // 방패 — 몸에서 1.58칸 앞 · 좌우 약 53도 · 핵에서 3.4칸 앞에 선다 · 체력 = 바리케이드의 70%
  function chTbGuardSet(c, m) { c.master = m; c.slotA = Math.random() * Math.PI * 2; c.slotK = rand(0.6, 0.95); }
  function chTbMaster(c) {                      // 핵 호위 — 내 핵이 터지면 남은 핵 중 아무거나
    const m = c.master; if (m && m.core && chTbAlive(m)) return m;
    const L = chB ? chB.cores.filter(chTbAlive) : [];
    if (!L.length) { c.tbG = false; c.noMaster = true; c.master = null; c.mopHunt = true; return null; }
    chTbGuardSet(c, L[Math.floor(Math.random() * L.length)]); return c.master;
  }
  function chTbDef(cx, cz) {                    // 핵 앞을 둘러싼 바리케이드 3개 — 하나마다 군사 로봇 2 · 진압 로봇 1 · 군인 3 (자기 바리케이드를 지킨다)
    const out = [], nm = chNoMix; chNoMix = true;
    for (const [phi, rho] of [[0, 4.8], [-1.08, 8.8], [1.08, 8.8]]) {
      const rx = Math.sin(phi), rz = Math.cos(phi), tx = Math.cos(phi), tz = -Math.sin(phi), bx = cx + rx * rho, bz = cz + rz * rho, G = { tb: true, x: bx, z: bz, units: [] };
      G.car = chParked(bx, bz, Math.atan2(tz, tx), true);
      for (const [type, k] of [['robot', 2], ['sg', 1], ['soldier', 3]]) for (let i = 0; i < k; i++) {
        const c = addCitizen(bx, bz, square(bx, bz), type === 'sg' ? 'police' : type); if (type === 'sg') chMakeSg(c);
        for (let t = 0; t < 30; t++) { const b = rand(1.0, 2.5), l = rand(-1.9, 1.9), x = bx - rx * b + tx * l, z = bz - rz * b + tz * l;
          if (t < 29 && G.units.some((o) => Math.hypot(o.hold.x - x, o.hold.z - z) < 0.95)) continue; c.hold = { x, z }; break; }
        c.post = c.area = { x0: c.hold.x - 0.7, z0: c.hold.z - 0.7, x1: c.hold.x + 0.7, z1: c.hold.z + 0.7 }; c.recall = false; c.outT = 0; c.master = null; c.foot.x = c.hold.x; c.foot.z = c.hold.z; c.px = c.hold.x; c.pz = c.hold.z; c.vel.set(0, 0); c.goal = null;
        c.gar = G; c.tbDef = true; c.tbT = type; G.units.push(c); out.push(c);
      }
    }
    chNoMix = nm; return out;
  }
  const chTbFlat = (geo, col, ro, op = 1) => { const m = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ color: col, transparent: true, opacity: op, depthTest: false, depthWrite: false })); m.renderOrder = ro; return m; };
  function chTbMachine(x, z, i) {               // 제작 머신 — 스팀펑크 (황동 몸통 · 톱니 2 · 굴뚝 · 남쪽 출구)
    const g = new THREE.Group(), P = (w, h) => new THREE.PlaneGeometry(w, h).rotateX(-Math.PI / 2), C = (r0, r1, n) => (r0 ? new THREE.RingGeometry(r0, r1, n) : new THREE.CircleGeometry(r1, n)).rotateX(-Math.PI / 2);
    const add = (m, px, pz) => { m.position.set(px, 0, pz); g.add(m); return m; };
    add(chTbFlat(P(2.7, 2.1), 0x21160d, -0.44), 0, 0); add(chTbFlat(P(2.5, 1.9), 0x6b4a26, -0.43), 0, 0); add(chTbFlat(P(2.5, 0.16), 0xb98a3e, -0.42), 0, -0.55); add(chTbFlat(P(2.5, 0.16), 0xb98a3e, -0.42), 0, 0.3);
    for (const px of [-1.05, 1.05]) for (const pz of [-0.78, 0.78]) add(chTbFlat(C(0, 0.09, 8), 0xe0b860, -0.41), px, pz);
    const g1 = add(chTbFlat(C(0.2, 0.48, 8), 0xd9a441, -0.4), -0.62, -0.12), g2 = add(chTbFlat(C(0.13, 0.32, 6), 0xa9762c, -0.4), 0.08, -0.38);
    add(chTbFlat(C(0, 0.1, 8), 0x2a1c10, -0.39), -0.62, -0.12); add(chTbFlat(C(0, 0.07, 8), 0x2a1c10, -0.39), 0.08, -0.38);
    add(chTbFlat(C(0, 0.33, 14), 0x15100b, -0.4), 0.82, -0.3); add(chTbFlat(C(0.22, 0.33, 14), 0x8a6a3a, -0.39), 0.82, -0.3);
    const hatch = add(chTbFlat(P(1.1, 0.42), 0x120c08, -0.4), 0, 0.78), glow = add(chTbFlat(P(0.96, 0.3), 0xff8a1e, -0.39, 0), 0, 0.78);
    g.position.set(x, 0.05, z); scene.add(g);
    return { x, z, g, g1, g2, hatch, glow, t: CH_TB_MK_T / 2 * (i + 1), sm: 0, n: 0, pop: 0 };
  }
  function chTbGuardN(k) { let n = 0; for (const b of bodies) if (b.kind === 'citizen' && ((b.tbG && b.master === k) || (b.shR && b.core0 === k))) n++; return n; }
  function chTbPickCore(sh) {                   // 사수 병력이 가장 적은 핵 (같으면 아무거나) · 방패 로봇은 방패가 없는 핵부터, 다 있으면 아무거나
    const L = chB.cores.filter(chTbAlive); if (!L.length) return null;
    if (sh) { const U = L.filter((k) => !chB.sh.some((c) => c.kind === 'citizen' && c.core0 === k)), P = U.length ? U : L; return P[Math.floor(Math.random() * P.length)]; }
    const N = L.map(chTbGuardN), mn = Math.min(...N), P = L.filter((k, i) => N[i] === mn); return P[Math.floor(Math.random() * P.length)];
  }
  function chTbMake(M) {                        // 머신에서 하나 나온다
    const [pS, pM] = CH_TB_MIX[CH_DIF], r = Math.random(), type = r < pS ? 'shield' : r < pS + pM ? 'soldier' : 'robot', x = M.x + rand(-0.3, 0.3), z = M.z + 1.35;
    const k = chTbPickCore(type === 'shield'); if (!k) return;
    const nm = chNoMix; chNoMix = true; let c;
    if (type === 'shield') c = chTbShield(x, z, k);
    else { c = addCitizen(x, z, square(x, z), type); c.met = true; c.sleep = false; c.tbG = true; chTbGuardSet(c, k); }
    chNoMix = nm; c.tbMade = type; chB.made.push(type); M.n++; M.pop = 0.35;
    for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; puff(x, 0.5, z, 0xf2ead8, 0.5, 1.6, 0.6, Math.cos(a) * 2.2, 0.8, Math.sin(a) * 2.2, 0.7); }
    chSparks(x, z, 6, 0.6, 0.6);
  }
  function chTbMkTick(dt) {
    for (const M of chB.mk) {
      const live = chB.act && !chSf.won && chB.cores.some(chTbAlive), work = live && M.t <= CH_TB_MK_WORK;
      if (live && (M.t -= dt) <= 0) { M.t += CH_TB_MK_T; chTbMake(M); }
      const sp = live ? (work ? 7 : 1.2) : 0; M.g1.rotation.y += sp * dt; M.g2.rotation.y -= sp * 1.5 * dt;
      M.g.position.x = M.x + (work ? rand(-0.05, 0.05) : 0); M.g.position.z = M.z + (work ? rand(-0.05, 0.05) : 0);   // 덜컹덜컹
      M.glow.material.opacity = work ? 0.45 + 0.4 * Math.sin(clock * 22) : M.pop > 0 ? 1 : 0; if (M.pop > 0) M.pop -= dt;
      if (live && (M.sm -= dt) <= 0) { M.sm = work ? 0.09 : 0.55; puff(M.x + 0.82 + rand(-0.08, 0.08), 0.9, M.z - 0.3, work ? 0xf4f4f4 : 0xbdbdbd, 0.35, work ? 1.5 : 1.0, work ? 0.8 : 1.1, rand(-0.3, 0.3), rand(1.4, 2.2), rand(-0.5, -0.1), work ? 0.7 : 0.4); }
    }
  }
  function chTbShield(x, z, k) {                // 방패 로봇 — 총 없는 군사 로봇 + 넓고 살짝 휜 방패. 몸과 방패가 체력 하나를 같이 쓴다 (바리케이드의 70%) · 공격 없음
    const c = addCitizen(x, z, square(x, z), 'robot'); c.shR = true; c.core0 = k; c.noMaster = true; c.master = null; c.met = true; c.sleep = false; c.shA = Math.PI / 2;
    if (c.aimGun) for (const m of c.aimGun.children) if (m.material === chGatMat) m.visible = false;
    c.mesh.material.color.setHex(0x4d6478); c.baseCol = 0x4d6478;
    c.shMax = c.shHp = c.hp = c.maxHp = CH_HP_CAP * 3 * chObjK() * CH_TB_SH_HPK; if (c.hpBar) { c.hpDisp = c.hp; c.hpBar.scale.x = barW(c, false); }
    const R = CH_TB_SH_R, A = CH_TB_SH_ARC, M = new THREE.Group();
    M.add(chTbFlat(new THREE.RingGeometry(R - 0.17, R + 0.17, 24, 1, -A, A * 2).rotateX(-Math.PI / 2), 0x0e151c, 3));
    M.add(chTbFlat(new THREE.RingGeometry(R - 0.11, R + 0.11, 24, 1, -A + 0.03, A * 2 - 0.06).rotateX(-Math.PI / 2), 0x86a9c6, 3.01));
    M.add(chTbFlat(new THREE.RingGeometry(R - 0.03, R + 0.03, 24, 1, -A + 0.03, A * 2 - 0.06).rotateX(-Math.PI / 2), 0xd8ecfb, 3.02));
    for (const a of [-0.62, 0, 0.62]) { const r = chTbFlat(new THREE.CircleGeometry(0.055, 8).rotateX(-Math.PI / 2), 0x24323f, 3.03); r.position.set(Math.cos(a) * R, 0, -Math.sin(a) * R); M.add(r); }
    M.position.set(x, 0.07, z); scene.add(M); c.shM = M;
    c.shParts = [-0.62, 0, 0.62].map((off) => { const p = addCitizen(x, z, square(x, z), 'soldier');
      p.shP = c; p.shOff = off; p.robot = true; chRobotAny = true; p.noLure = true; p.fixed = true; p.met = true; p.sleep = false; p.noMaster = true; p.master = null;
      if (p.aimGun) { p.mesh.remove(p.aimGun); p.aimGun = null; } p.mesh.geometry = chREmpty; p.r = 0.5; p.hp = p.maxHp = c.maxHp; if (p.hpBar) p.hpDisp = p.hp; return p; });
    chB.sh.push(c); chTbShPlace(c); return c;
  }
  function chTbShPlace(c) {                     // 방패 조각 · 그림을 몸 앞에 맞춘다
    for (const p of c.shParts) { if (p.kind !== 'citizen') continue; const a = c.shA + p.shOff; p.foot.x = p.px = c.foot.x + Math.cos(a) * CH_TB_SH_R; p.foot.z = p.pz = c.foot.z + Math.sin(a) * CH_TB_SH_R; p.vel.set(0, 0); p.knockT = 0; p.space = c.space; }
    if (c.shM) { c.shM.position.set(c.foot.x, 0.07, c.foot.z); c.shM.rotation.y = -c.shA; c.shM.visible = c.mesh.visible; }
  }
  function chTbHorde() {                        // 내 좀비가 가장 많이 몰린 곳 (0.4초마다 다시 센다)
    const G = new Map(); let best = null;
    for (const z of zombies) { if (!(z.hp > 0) && z !== me) continue; const k = Math.floor(z.foot.x / 4) * 8192 + Math.floor(z.foot.z / 4); let g = G.get(k); if (!g) G.set(k, g = { n: 0, x: 0, z: 0 }); g.n++; g.x += z.foot.x; g.z += z.foot.z; if (!best || g.n > best.n) best = g; }
    if (!best) { if (me) { chB.hP.x = me.foot.x; chB.hP.z = me.foot.z; } return; }
    const mx = best.x / best.n, mz = best.z / best.n; let n = 0, sx = 0, sz = 0;
    for (const z of zombies) if (Math.hypot(z.foot.x - mx, z.foot.z - mz) < 4.5) { n++; sx += z.foot.x; sz += z.foot.z; }
    chB.hP.x = n ? sx / n : mx; chB.hP.z = n ? sz / n : mz;
  }
  function chTbShMove(c, dt) {                  // 자기 핵과 가장 큰 좀비 무리 사이에 선다 — 등은 핵, 앞은 무리 · 속도 = 내 이동 속도의 1/5
    let k = c.core0; if (!chB) { c.vel.set(0, 0); return; }
    if (!k || !chTbAlive(k)) { const L = chB.cores.filter(chTbAlive); k = c.core0 = L.length ? L[Math.floor(Math.random() * L.length)] : null; }
    if (!k) { steer(c.vel, wantV.set(0, 0), ACCEL * dt); return; }
    let dx = chB.hP.x - k.foot.x, dz = chB.hP.z - k.foot.z; const d = Math.hypot(dx, dz) || 1; dx /= d; dz /= d;
    const D = Math.max(k.r + c.r + 0.25, Math.min(CH_TB_SH_D, d - CH_TB_SH_R - 1.2)), tx = k.foot.x + dx * D, tz = k.foot.z + dz * D;
    let da = Math.atan2(dz, dx) - c.shA; da = Math.atan2(Math.sin(da), Math.cos(da)); c.shA += Math.max(-2.2 * dt, Math.min(2.2 * dt, da));
    const ex = tx - c.foot.x, ez = tz - c.foot.z, e = Math.hypot(ex, ez);
    if (e < 0.12) { steer(c.vel, wantV.set(0, 0), ACCEL * dt); return; }
    let F = 0; for (const z of zombies) { if ((z.foot.x - c.foot.x) * ex + (z.foot.z - c.foot.z) * ez <= 0) continue; for (const p of c.shParts) if (Math.hypot(z.foot.x - p.foot.x, z.foot.z - p.foot.z) < p.r + (z.r || BODY) + 0.12) { F += z.force || 1; break; } }   // 방패를 밀고 있는 좀비들 — 미는 힘(덩치 8)만큼만 밀고 나간다
    const sp = (me && me.speed ? me.speed : MY_SPEED) / 5 * Math.min(1, e * 3) * (c.force / (c.force + F));
    steer(c.vel, wantV.set(ex / e * sp, ez / e * sp), ACCEL * dt);
  }
  function chTbGone(b) { for (const z of bodies) { if (z.target === b) { z.target = null; if (z.mode === 'pounce' || z.mode === 'bite') z.mode = 'free'; } if (z.foe === b) z.foe = null; if (z.engaging === b) z.engaging = null; } chBTgone(b); }
  function chTbShPartDie(p) { const o = p.shP; chTbGone(p); if (o && o.kind === 'citizen') { o.shHp = 0; o.hp = 0; } }
  function chTbShDie(c) {                       // 방패 로봇이 터졌다 — 방패도 같이 · 무기나 장비 하나를 떨군다
    for (const p of c.shParts) if (p.kind === 'citizen') chTbGone(p);
    if (c.shM) { scene.remove(c.shM); c.shM = null; }
    debris(c.foot.x + Math.cos(c.shA) * CH_TB_SH_R, c.foot.z + Math.sin(c.shA) * CH_TB_SH_R, 10, [0x86a9c6, 0x0e151c, 0xd8ecfb], 0.4, 6);
    if (!c.mad) { const pool = CH_ITEMS.filter((q) => !chFull(q)); if (pool.length) { const q = pool[Math.floor(Math.random() * pool.length)]; dropPickup(q, c.foot.x, c.foot.z, null); if (chB) chB.shDrop = q; } }
  }
  function chTbShSync() {                       // 몸 · 방패 조각이 체력 하나를 같이 쓴다 (맞은 만큼 다 같이 깎인다 · 회복은 한 번만)
    for (let i = chB.sh.length - 1; i >= 0; i--) { const c = chB.sh[i]; if (c.kind !== 'citizen') { chB.sh.splice(i, 1); continue; }
      const Gp = [c].concat(c.shParts.filter((p) => p.kind === 'citizen')); let loss = 0, gain = 0;
      for (const q of Gp) { const d = q.hp - c.shHp; if (d < 0) loss -= d; else if (d > gain) gain = d; }
      c.shHp = Math.max(0, Math.min(c.shMax, c.shHp - loss + gain)); for (const q of Gp) q.hp = c.shHp;
      chTbShPlace(c); }
  }
  function chTbBossTick(dt) {
    if (!chB.act) { for (const c of chB.cores.concat(chB.def)) if (!chTbAlive(c) || c.hp < c.maxHp || c.inRange || (c.burstN > 0) || (c.sniper && c.lzZ)) { chB.act = true; break; } }   // 보스 발동 — 보스 소속 누구든 공격을 시작하면 (맞기 시작해도)
    else chB.actT += dt;
    if ((chB.hT -= dt) <= 0) { chB.hT = 0.4; chTbHorde(); }
    chTbMkTick(dt); chTbShSync();
  }""")
import pathlib; pathlib.Path('c1387_patch.py').write_text('C1387_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
