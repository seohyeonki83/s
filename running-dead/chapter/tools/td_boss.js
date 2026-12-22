  // ════════════════════════════════════════════════════════════════════════════════════════════
  // c1641: 타입 D 추격 보스 — 네모 괴물 로봇 (네 면이 똑같다 · 면마다 양 끝 드릴 2 + 가운데 흡입 톱날)
  //   격리 칸 (시작 방 바로 아래)에서 벽을 들이받고 나와, 칸 가운데 줄만 따라 나를 쫓는다 — 쫓는 동안은 돌지 않는다
  //   벽 = 살짝 물러났다 들이받기를 되풀이 (벽 한 줄 7초 · 나무 칸막이는 더 빨리) → 부수고 튀어나온다
  //   결전의 방에 다 들어오면 불도저처럼: 가까운 면을 돌려 조준 → 살짝 물러났다 돌진 / 제자리 흡입 톱날
  // ════════════════════════════════════════════════════════════════════════════════════════════
  const CH_TDB = {
    size: 8.7,                               // 드릴 끝까지 한 변 (칸 10 — 양옆 0.65씩 남는다 · 몸이 못 지나간다)
    wallT: 7, partK: 0.4,                    // 벽 한 줄을 뚫는 데 걸리는 시간 (초) · 나무 칸막이는 그 0.4배
    runT: 240, leadK: 1.2, firstMin: 30, firstMax: 120,   // 격리 칸 벽 시간 — 보스가 제 길로 결전의 방에 닿는 때가 runT × leadK 가 되게 (칸 지도에서 계산)
    ramBack: 0.6, ramBackT: 0.42, ramHitT: 0.13, ramWait: 0.25,   // 들이받기 한 번 — 물러나는 거리 · 시간 / 받는 시간 / 붙어 있는 시간
    burstV: 1.56, burstD: 4.2, catchK: 1.1,  // 뚫고 튀어나올 때 속도 (차 속도 배수) · 거리 / 따라잡았을 때 = 내 속도의 1.1배
    sawRest: 15, sawOn: 5, sawMove: 0.45, sawK: 1 / 3, sawSee: 11,   // 흡입 톱날 — 쉼 · 작동 · 나오고 들어가는 시간 · 작동 중 이동 속도 · 켜는 거리
    suckR: 7.5, suckK: 0.72,                 // 빨아들이는 거리 · 입 바로 앞에서 끌리는 속도 (내 속도 배수 — 멀수록 약하다)
    dashK: 2 / 3, aimT: 2, backT: 0.2, backD: 0.5, turnMax: Math.PI / 4,   // 결전의 방 돌진 — 거리 (불도저의 2/3) · 조준 2초 · 0.2초 살짝 물러남
    mass: 4, stallT: 1.5, stallFree: 1.2,    // 무게 = 불도저의 2배 · 밀려서 못 가면 (1.5초) 잠깐 무게가 무한대
    hp: 340, drillHp: 10, sawHp: 14,         // 체력 = × 내 공격력 × 난이도
    drillDot: 0.15, drillR: 1, sawDot: 0.45, crushDot: 1.6, dotGap: 0.25, nookD: 1.5, slamK: 0.3, poundN: 3, backRest: 0.8,   // 초당 데미지 = × 내 공격력 (드릴 ≪ 톱날 · 벽과 보스 사이에 끼면 가장 세다)
    boxT: 0.7,                               // 결전의 방 철박스 · 기물 = 일반 벽 시간의 70%
    fxR: 34, shakeR: 30,                     // 벽 두드리는 이펙트 · 흔들림을 켜는 거리
  };
  var chTdB = null, chTdBy = false;          // 보스 · 지금 부수는 것이 보스인가 (보스가 부순 상자 · 수조는 아무것도 안 준다)
  const chTdQ = [], chTdQ2 = [];
  const chTdCellAt = (x, z) => { const W = chTdW; return W.cells.get(W.key(Math.floor(x / W.U), Math.floor(-z / W.U))) || null; };
  const chTdArNow = () => (chTdArOn >= 0 && CH_MAP.tdAr ? CH_MAP.tdAr.find((q) => q.id === chTdArOn) || null : null);
  const chTdL2W = (P, lx, lz) => { const c = Math.cos(P.a), s = Math.sin(P.a); return [P.x + lx * c - lz * s, P.z + lx * s + lz * c]; };   // 보스 안 자리 → 맵
  const chTdW2L = (P, x, z) => { const c = Math.cos(P.a), s = Math.sin(P.a), dx = x - P.x, dz = z - P.z; return [dx * c + dz * s, -dx * s + dz * c]; };   // 맵 → 보스 안 자리
  const CH_TD_FN = [[0, -1], [1, 0], [0, 1], [-1, 0]];   // 면 0~3 = 북 · 동 · 남 · 서 (보스 안 자리 기준)
  const chTdFaceP = (i, n, t) => { const [nx, nz] = CH_TD_FN[i]; return [nx * n - nz * t, nz * n + nx * t]; };   // 면 i에서 바깥으로 n · 옆으로 t (보스 안 자리)

  // ── 그림 — 시안 그대로 (단위 = 시안 좌표 · 몸통 ±70 · 드릴 ±52 · 톱날 ±24) ──
  function chTdArt(P) {
    const k = P.k, G = new THREE.Group(), S = 4;
    const mk = (w, h, tex, ro, add) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w * k, h * k).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ map: tex, transparent: true, depthTest: false, depthWrite: false })); if (add) m.material.blending = THREE.AdditiveBlending; m.renderOrder = ro; return m; };
    const rr = (g, x, y, w, h, r) => { g.beginPath(); g.moveTo(x + r, y); g.arcTo(x + w, y, x + w, y + h, r); g.arcTo(x + w, y + h, x, y + h, r); g.arcTo(x, y + h, x, y, r); g.arcTo(x, y, x + w, y, r); g.closePath(); };
    const bodyT = chTexOf(192 * S, 192 * S, (g) => { g.translate(96 * S, 96 * S); g.scale(S, S); g.lineJoin = 'round';
      g.globalAlpha = 0.25; g.fillStyle = '#000'; rr(g, -65, -64, 140, 140, 6); g.fill(); g.globalAlpha = 1;   // 그림자
      g.fillStyle = '#505a64'; g.strokeStyle = '#2b3036'; g.lineWidth = 3; rr(g, -70, -70, 140, 140, 6); g.fill(); g.stroke();
      for (let i = 0; i < 4; i++) { g.save(); g.rotate(i * Math.PI / 2);   // 면마다 — 장갑판 · 리벳 · 주황 띠 · 흡입구 덮개
        g.fillStyle = '#6d7884'; g.strokeStyle = '#2b3036'; g.lineWidth = 2; g.beginPath(); g.moveTo(-56, -62); g.lineTo(56, -62); g.lineTo(34, -30); g.lineTo(-34, -30); g.closePath(); g.fill(); g.stroke();
        g.fillStyle = '#2b3036'; for (const x of [-40, 40]) { g.beginPath(); g.arc(x, -54, 2.5, 0, 7); g.fill(); }
        g.fillStyle = '#e0a12a'; g.fillRect(-10, -58, 20, 5);
        g.fillStyle = '#3c454e'; rr(g, -16, -75, 32, 7, 2); g.fill(); g.restore(); }
      g.fillStyle = '#3a2a30'; g.strokeStyle = '#2b3036'; g.lineWidth = 2; rr(g, -30, -30, 60, 60, 4); g.fill(); g.stroke();   // 핵
      g.globalAlpha = 0.85; g.fillStyle = '#ff3b2f'; g.beginPath(); g.arc(0, 0, 17, 0, 7); g.fill(); g.globalAlpha = 1; g.fillStyle = '#ffd0c8'; g.beginPath(); g.arc(0, 0, 8, 0, 7); g.fill(); });
    const body = mk(192, 192, bodyT, -0.446); G.add(body);
    const drT = [0, 1].map((f) => chTexOf(44 * S, 28 * S, (g) => { g.translate(22 * S, 26 * S); g.scale(S, S); g.lineJoin = 'round'; g.lineCap = 'round';   // 드릴 — 2장을 번갈아 (도는 느낌)
      g.fillStyle = '#8d96a0'; g.strokeStyle = '#2b3036'; g.lineWidth = 2.5; g.beginPath(); g.moveTo(-13.3, 0); g.lineTo(13.3, 0); g.lineTo(0, -20); g.closePath(); g.fill(); g.stroke();
      g.save(); g.clip(); g.lineWidth = 2; g.strokeStyle = '#4a525c'; for (let i = -1; i < 5; i++) { const y = -(i + (f ? 0.5 : 0)) * 6.5; g.beginPath(); g.moveTo(-14, y + 3); g.lineTo(14, y - 3); g.stroke(); } g.restore();
      g.strokeStyle = '#ffd34d'; g.lineWidth = 2; g.beginPath(); if (f) { g.moveTo(18, -8); g.quadraticCurveTo(17.5, -17, 11, -23); } else { g.moveTo(-18, -8); g.quadraticCurveTo(-17.5, -17, -11, -23); } g.stroke(); }));
    const sawT = chTexOf(40 * S, 40 * S, (g) => { g.translate(20 * S, 20 * S); g.scale(S, S); g.lineJoin = 'round';   // 톱날 — 이 10개
      g.fillStyle = '#e6eaee'; g.strokeStyle = '#2b3036'; g.lineWidth = 1;
      for (let i = 0; i < 10; i++) { const a = i * Math.PI / 5; g.beginPath(); g.moveTo(Math.cos(a - 0.2) * 12, Math.sin(a - 0.2) * 12); g.lineTo(Math.cos(a + 0.05) * 18, Math.sin(a + 0.05) * 18); g.lineTo(Math.cos(a + 0.3) * 12, Math.sin(a + 0.3) * 12); g.closePath(); g.fill(); g.stroke(); }
      g.fillStyle = '#b8c0c8'; g.lineWidth = 1.5; g.beginPath(); g.arc(0, 0, 13, 0, 7); g.fill(); g.stroke();
      g.strokeStyle = '#8d96a0'; for (let i = 0; i < 3; i++) { const a = i * Math.PI * 2 / 3; g.beginPath(); g.moveTo(Math.cos(a) * 5.5, Math.sin(a) * 5.5); g.lineTo(Math.cos(a + 0.5) * 10.5, Math.sin(a + 0.5) * 10.5); g.stroke(); }
      g.fillStyle = '#2b3036'; g.beginPath(); g.arc(0, 0, 3.5, 0, 7); g.fill(); });
    const moT = chTexOf(30 * S, 14 * S, (g) => { g.translate(15 * S, 8 * S); g.scale(S, S); g.lineJoin = 'round';   // 흡입구 — 톱날보다 뒤에 있다
      g.fillStyle = '#3c454e'; g.strokeStyle = '#2b3036'; g.lineWidth = 1.2; g.beginPath(); g.moveTo(-11, 3); g.lineTo(11, 3); g.lineTo(8, -3); g.lineTo(-8, -3); g.closePath(); g.fill(); g.stroke();
      g.fillStyle = '#7ef0ff'; g.beginPath(); g.ellipse(0, -3, 7, 2.5, 0, 0, 7); g.fill(); });
    const rgT = chTexOf(512, 512, (g) => { const q = 512 / 320; g.translate(256, 256); g.scale(q, q);   // 빨아들이는 바람 — 점선 고리 3 + 안쪽 화살표 12
      g.strokeStyle = '#3aa6c8'; g.lineWidth = 2.6; g.setLineDash([11, 9]); for (const r of [150, 115, 82]) { g.beginPath(); g.arc(0, 0, r, 0, 7); g.stroke(); } g.setLineDash([]); g.fillStyle = '#2c88a8';
      for (let i = 0; i < 12; i++) { g.save(); g.rotate(i * Math.PI / 6 + 0.26); g.beginPath(); g.moveTo(0, -124); g.lineTo(-6, -138); g.lineTo(6, -138); g.closePath(); g.fill(); g.fillRect(-1.6, -147, 3.2, 10); g.restore(); } });
    const glT = chTexOf(64, 64, (g) => { const gr = g.createRadialGradient(32, 32, 2, 32, 32, 32); gr.addColorStop(0, 'rgba(255,130,100,1)'); gr.addColorStop(0.5, 'rgba(255,60,40,0.45)'); gr.addColorStop(1, 'rgba(255,40,20,0)'); g.fillStyle = gr; g.fillRect(0, 0, 64, 64); });
    const glow = mk(74, 74, glT, -0.443, true); G.add(glow);
    P.dr = []; P.sw = [];
    for (let i = 0; i < 4; i++) { const F = new THREE.Group(); F.rotation.y = -i * Math.PI / 2; G.add(F);
      for (const sd of [-1, 1]) { const m = mk(44, 28, drT[0], -0.444); m.geometry.translate(0, 0, -12 * k); m.position.set(sd * 52 * k, 0, -70 * k); F.add(m); P.dr.push({ t: 'dr', m, face: i, sd, on: true, c: null, ph: Math.random() }); }
      const sg = new THREE.Group(); sg.position.set(0, 0, -70 * k + 27 * k); F.add(sg);
      const ds = [-1, 1].map((sd) => { const m = mk(40, 40, sawT, -0.45); m.position.set(sd * 24 * k, 0, -6 * k); sg.add(m); return m; });
      const mo = mk(30, 14, moT, -0.4455); mo.geometry.translate(0, 0, -1 * k); mo.position.set(0, 0, -70 * k); mo.visible = false; F.add(mo);
      P.sw.push({ t: 'sw', g: sg, ds, mo, face: i, on: true, c: null }); }
    const rings = [0, 1].map(() => { const m = mk(320, 320, rgT, -0.452); m.visible = false; G.add(m); return m; });
    G.position.set(P.x, 0.03, P.z); scene.add(G);
    const drB = chTexOf(44 * S, 28 * S, (g) => { g.translate(22 * S, 26 * S); g.scale(S, S); g.lineJoin = 'round'; g.lineCap = 'round';   // 부서진 드릴 — 끝이 꺾여 나간 밑동 (안 돈다)
      g.fillStyle = '#4a525c'; g.strokeStyle = '#22262b'; g.lineWidth = 2.5; g.beginPath(); g.moveTo(-13.3, 0); g.lineTo(13.3, 0); g.lineTo(7.2, -9.5); g.lineTo(3.4, -13.5); g.lineTo(0.6, -8.5); g.lineTo(-2.6, -14.5); g.lineTo(-6.4, -10.5); g.closePath(); g.fill(); g.stroke();
      g.strokeStyle = '#2b3036'; g.lineWidth = 1.6; g.beginPath(); g.moveTo(-8, -1.5); g.lineTo(-3, -7); g.moveTo(2, -1.5); g.lineTo(6, -6.5); g.stroke(); });
    P.g = G; P.art = { glow, rings, drT, drB };
  }
  // ── 몸 — 본체 (빨간 보스 체력바 하나) + 부품 12 (드릴 8 · 흡입 톱날 4 — 따로 부서진다) ──
  function chTdMkBody(P, r, hp) {
    const nm = chNoMix; chNoMix = true; const c = addCitizen(P.x, P.z, square(P.x, P.z), 'robot'); chNoMix = nm;
    c.robot = true; chRobotAny = true; c.fixed = true; c.noLure = true; c.met = true; c.sleep = false; c.noMaster = true; c.master = null; c.evadeR = 0; c.pin = [P.x, P.z];
    if (c.aimGun) { c.mesh.remove(c.aimGun); c.aimGun = null; } if (c.tracer) c.tracer.visible = false;
    c.mesh.geometry = chREmpty; c.mesh.traverse((m) => { if (m !== c.mesh && m.isMesh) m.visible = false; });
    c.r = r; c.hp = c.maxHp = hp; chTbBossBar(c); if (c.hpBar) { c.hpDisp = c.hp; c.hpBar.scale.x = barW(c, false); }
    return c;
  }
  function chTdBossGone() {                  // 지난 판 보스를 치운다 (다시 하기)
    const P = chTdB; if (!P) return; chTdB = null;
    for (const c of [P.body].concat(P.dr.map((q) => q.c), P.sw.map((q) => q.c))) if (c && c.kind !== 'gone') { if (!bodies.includes(c)) bodies.push(c); chBTgone(c); }
    if (P.g) scene.remove(P.g); if (P.pad) scene.remove(P.pad); if (P.rub) scene.remove(P.rub);
    if (P.cageC) { const W = chTdW; if (W) { const i = W.start.nb.indexOf(P.cageC); if (i >= 0) W.start.nb.splice(i, 1); W.cells.delete(P.cageC.k); } }
  }
  function chTdBossInit() {                  // 판 시작 — 격리 칸에 세운다
    chTdBossGone(); chTdBy = false;
    const C = CH_MAP.tdCage, W = chTdW; if (!C || !W) return;
    const T = CH_TDB, U = W.U, H = T.size / 2, k = H / 90, hb = 70 * k, KO = chObjK();
    const P = chTdB = { x: C[0], z: C[1], a: 0, hx: hb - 0.1, hz: hb, sc: 1, dead: false, H, k, hb, U,
      dN: hb + 10 * k, dT: 52 * k, dHt: 9 * k, dHn: 10 * k,     // 드릴 — 면에서 바깥 · 옆 자리 / 콜라이더 반 폭 · 반 높이
      sN: hb + 6 * k, sT: 24 * k, sR: 18 * k, mN: hb + 3 * k,   // 톱날 — 자리 · 반지름 / 흡입구 자리
      mode: 'cage', go: true, t: 0, vx: 0, vz: 0, spN: 1, vis: false, show: false, ram: null, burst: 0, stall: 0, free: 0, load: 0, spd: 0,
      saw: { ph: 'rest', t: T.sawRest * 0.5, ext: 0, spin: 0 }, dash: null, dashAt: rand(2, 3), aimF: 0, seal: null, ar: null, path: null, pathT: 0, hitT: 0, dotT: 0,
      car: { tank: true, dozer: true, tkPh: '', tkM: 1, vx: 0, vz: 0, x: C[0], z: C[1], massK: T.mass, h: 0, kl: 1, kw: 1, td: true } };
    const cageB = buildings.find((B) => Math.abs((B.x0 + B.x1) / 2 - C[0]) < 0.01 && Math.abs((B.z0 + B.z1) / 2 - C[1]) < 0.01) || null;
    { const key = W.key(W.start.x, W.start.y - 1), cg = { k: key, x: W.start.x, y: W.start.y - 1, t: 'cage', g: 'cage', B: cageB ? [cageB] : [], wx: C[0], wz: C[1], nb: [W.start], d0: -1, ar: -1 };
      W.cells.set(key, cg); W.start.nb.push(cg); if (cageB) cageB.tdC = cg; P.cageC = cg; P.cell = cg; }
    { const t = chTexOf(256, 256, (g) => {   // 격리 칸 바닥 — 어두운 철판 + 경고 띠
        g.fillStyle = '#343a42'; g.fillRect(0, 0, 256, 256); g.strokeStyle = '#2a2f36'; g.lineWidth = 2; for (let i = 1; i < 4; i++) { g.beginPath(); g.moveTo(i * 64, 0); g.lineTo(i * 64, 256); g.moveTo(0, i * 64); g.lineTo(256, i * 64); g.stroke(); }
        g.save(); g.beginPath(); g.rect(0, 0, 256, 256); g.rect(18, 18, 220, 220); g.clip('evenodd'); g.fillStyle = '#1c1f24'; g.fillRect(0, 0, 256, 256); g.fillStyle = '#d9a52a'; for (let i = -256; i < 512; i += 36) { g.beginPath(); g.moveTo(i, 0); g.lineTo(i + 18, 0); g.lineTo(i + 18 - 256, 256); g.lineTo(i - 256, 256); g.closePath(); g.fill(); } g.restore();
        g.strokeStyle = 'rgba(217,165,42,0.5)'; g.lineWidth = 4; g.beginPath(); g.arc(128, 128, 70, 0, 7); g.stroke(); });
      P.pad = new THREE.Mesh(new THREE.PlaneGeometry(U, U).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ map: t, transparent: true, depthTest: false, depthWrite: false })); P.pad.position.set(C[0], 0.02, C[1]); P.pad.renderOrder = -0.595; scene.add(P.pad); }
    chTdArt(P);
    { const b = chTdMkBody(P, hb, T.hp * MY_DAMAGE * KO); b.tbFac = true; b.tcFac = true; b.tdB = true; b.halfH = 0.7; b.tbSg = false; b.tbM = P; P.body = b; }
    for (const q of P.dr) { const c = chTdMkBody(P, 0.5, T.drillHp * MY_DAMAGE * KO); c.tcGd = { td: true }; c.tdP = q; c.halfH = 0.5; q.c = c; }
    for (const q of P.sw) { const c = chTdMkBody(P, 0.62, T.sawHp * MY_DAMAGE * KO); c.tcGd = { td: true }; c.tdP = q; c.halfH = 0.5; q.c = c; q.in = true; }
    chTdPin(P); chTdSawBodies(P, false);
    P.firstT = chTdFirstT(P); P.ramT = 0;
    chTdDoorInit();
  }
  function chTdPin(P) {                      // 보스 몸 · 부품을 제자리에 박아 둔다 (걸음마다)
    const put = (c, x, z) => { c.foot.x = c.px = x; c.foot.z = c.pz = z; c.pin = [x, z]; c.vel.set(0, 0); c.knockT = 0; };
    if (P.body && P.body.kind !== 'gone') put(P.body, P.x, P.z);
    for (const q of P.dr) if (q.on && q.c) { const [lx, lz] = chTdFaceP(q.face, P.dN - 2 * P.k, q.sd * P.dT), [x, z] = chTdL2W(P, lx, lz); put(q.c, x, z); }
    for (const q of P.sw) if (q.on && q.c) { const [lx, lz] = chTdFaceP(q.face, P.mN, 0), [x, z] = chTdL2W(P, lx, lz); put(q.c, x, z); }
    P.car.x = P.x; P.car.z = P.z; P.car.h = P.a;
  }
  function chTdSawBodies(P, on) {            // 흡입 톱날 몸 — 나와 있을 때만 맞는다 (들어가 있으면 몸통 속)
    for (const q of P.sw) { const c = q.c; if (!q.on || !c || c.kind === 'gone') continue; const i = bodies.indexOf(c);
      if (on && i < 0) { bodies.push(c); q.in = false; }
      else if (!on && i >= 0) { bodies.splice(i, 1); q.in = true; if (c.hpBar) c.hpBar.visible = false; for (const z of bodies) { if (z.target === c) { z.target = null; if (z.mode === 'pounce' || z.mode === 'bite') z.mode = 'free'; } if (z.foe === c) z.foe = null; if (z.engaging === c) z.engaging = null; } } }
  }
  // ── 벽 — 네모에 걸친 벽 토막 찾기 · 앞으로 얼마나 갈 수 있나 · 통째로 뚫기 ──
  function chTdSegs(x0, z0, x1, z1, out) {   // 그 네모 안쪽에 걸친 벽 토막 (끝만 스치는 건 뺀다)
    out.length = 0; const E = 0.04;
    for (const B of chBNear(x0 - 1, z0 - 1, x1 + 1, z1 + 1, chTdQ)) { if (B.type === 'hill' || !B.walls) continue;
      for (const sg of B.walls) { const ax = Math.min(sg[0], sg[2]), bx = Math.max(sg[0], sg[2]), az = Math.min(sg[1], sg[3]), bz = Math.max(sg[1], sg[3]);
        if (bx <= x0 + E || ax >= x1 - E || bz <= z0 + E || az >= z1 - E) continue; if (!out.includes(sg)) { sg.tdB = B; out.push(sg); } } }
    return out;
  }
  function chTdAhead(P, ux, uz, d0, d1, out) {   // 보스 앞면에서 d0 ~ d1 사이 (보스 폭) 네모에 걸친 벽 토막
    const H = P.H, L = H - 0.02, fx = P.x + ux * H, fz = P.z + uz * H;
    return ux ? chTdSegs(Math.min(fx + ux * d0, fx + ux * d1), P.z - L, Math.max(fx + ux * d0, fx + ux * d1), P.z + L, out) : chTdSegs(P.x - L, Math.min(fz + uz * d0, fz + uz * d1), P.x + L, Math.max(fz + uz * d0, fz + uz * d1), out);
  }
  function chTdNear(P, sg, ux, uz) {         // 그 토막이 보스 앞면에서 얼마나 떨어져 있나 (가는 쪽으로)
    return ux > 0 ? Math.min(sg[0], sg[2]) - (P.x + P.H) : ux < 0 ? (P.x - P.H) - Math.max(sg[0], sg[2]) : uz > 0 ? Math.min(sg[1], sg[3]) - (P.z + P.H) : (P.z - P.H) - Math.max(sg[1], sg[3]);
  }
  function chTdProbe(P, ux, uz, d) {         // 가는 쪽으로 d만큼 — 벽에 닿기 전까지 갈 수 있는 거리 · 막은 벽 토막
    const segs = chTdAhead(P, ux, uz, -0.3, d + 0.02, chTdQ2); let go = d; const hit = [];   // 앞면에 딱 붙은 (살짝 파고든) 벽도 잡는다
    for (const sg of segs) { const n = Math.max(0, chTdNear(P, sg, ux, uz)); if (n < go) go = n; }
    for (const sg of segs) if (Math.max(0, chTdNear(P, sg, ux, uz)) <= go + 0.06) hit.push(sg);
    return { go, hit };
  }
  const chTdWood = (sg) => !!(sg.wo && sg.wood);
  function chTdStrip(P, ux, uz, g) {         // 지금 들이받는 벽 줄 — 앞면 바로 앞 (g = 벽까지 떨어진 거리) 토막 전부 (+ 가는 길에 나란히 누운 칸막이는 한 칸 앞까지)
    const out = chTdAhead(P, ux, uz, -0.35, 0.7 + (g || 0), []).slice(), U = P.U;
    for (const sg of out.slice()) { const hz = sg[1] === sg[3]; if (!chTdWood(sg) || (hz ? !ux : !uz)) continue;   // 가는 쪽으로 누운 나무 칸막이 — 같은 줄 토막을 한 칸 앞까지 같이
      for (const q of sg.tdB.walls) { if (q === sg || out.includes(q) || !chTdWood(q) || (q[1] === q[3]) !== hz || Math.abs(hz ? q[1] - sg[1] : q[0] - sg[0]) > 1e-3) continue; const n = chTdNear(P, q, ux, uz); if (n > -U && n < U) { q.tdB = sg.tdB; out.push(q); } } }
    return out;
  }
  function chTdBreak(P, segs, ux, uz, g) {   // 보스 폭만큼 통째로 뚫는다 — 벽 · 나무 칸막이 · 문 (g = 앞면에서 벽까지 떨어진 거리)
    chTdBy = true; const hw = P.H + 0.35, car = { x: P.x, z: P.z, hw, tkPh: '' }, fx = P.x + ux * (P.H + (g || 0)), fz = P.z + uz * (P.H + (g || 0));
    for (const sg of segs) { const B = sg.tdB; if (!B || sg.tdFx || sg.tdBox) continue;
      if (sg.wo) { if (!sg.wo.dead) breakObj(sg.wo); continue; }
      const hz = sg[1] === sg[3]; car.x = hz && ux ? fx + ux * (hw - 0.3) : P.x; car.z = !hz && uz ? fz + uz * (hw - 0.3) : P.z;
      chWallBreak(B, sg, car); }
    chTdBy = false;
    { const A = new Set(), C = new Set(), tx = -uz, tz = ux;   // 뚫린 줄 양쪽 조각은 이제 한 공간 (서로 때릴 수 있다)
      for (const l of [-3, 0, 3]) { const a = spaceOf(fx - ux * 0.6 + tx * l, fz - uz * 0.6 + tz * l), c = spaceOf(fx + ux * 0.9 + tx * l, fz + uz * 0.9 + tz * l); if (a && !a.parent) A.add(a); if (c && !c.parent) C.add(c); }
      for (const a of A) for (const c of C) if (a !== c) { (a.nbr = a.nbr || new Set()).add(c); (c.nbr = c.nbr || new Set()).add(a); } }
    for (const o of objs) if (o.tdUp && o.dead && o.tdCv) o.tdCv.visible = false;
    visDirty = true;
  }
  function chTdRamFx(P, segs, ux, uz, big, g) {   // 들이받았다 — 맞은 벽이 번쩍 · 벽 반대편으로 연기와 파편 · 내가 있는 곳의 벽이면 화면이 살짝 흔들린다
    const T = CH_TDB, fx = P.x + ux * (P.H + (g || 0)), fz = P.z + uz * (P.H + (g || 0)), tx = -uz, tz = ux, far = Math.hypot(fx - me.foot.x, fz - me.foot.z);
    for (const sg of segs) { if (sg.wo) chWallFlash(sg.wo); else if (sg.m) chWallFlash(sg.tdFo || (sg.tdFo = { seg: sg, dead: false })); }
    if (far > T.fxR) return;
    for (const l of [-2.7, 0, 2.7]) { const x = fx + ux * 0.75 + tx * (l + rand(-0.6, 0.6)), z = fz + uz * 0.75 + tz * (l + rand(-0.6, 0.6));
      dust(x, z, big ? 8 : 4, 0.9); debris(x, z, big ? 9 : 4, [0x2b2b2b, 0x3a3a3a, 0x6a6a6a], 0.22, big ? 6.5 : 4.5);
      for (let i = 0; i < (big ? 4 : 2); i++) puff(x + rand(-0.4, 0.4), rand(0.3, 0.9), z + rand(-0.4, 0.4), 0x8a8a86, 0.5, rand(1.3, 2), rand(0.5, 0.9), ux * rand(1.2, 3.2) + rand(-0.6, 0.6), rand(0.4, 1.2), uz * rand(1.2, 3.2) + rand(-0.6, 0.6), 0.6); }
    // 내가 있는 방 · 복도의 벽인가 — 벽 반대편 (보스가 나올 쪽) 이 내 자리에서 보이거나, 같은 방이면
    if (far <= T.shakeR) { const qx = fx + ux * 0.8, qz = fz + uz * 0.8, mc = chTdCellAt(me.foot.x, me.foot.z), qc = chTdCellAt(qx, qz);
      let mine = !!(mc && qc && (mc === qc || (mc.g && mc.g === qc.g))); { const A = chTdArNow(), inA = (x, z) => !!A && x > A.x0 && x < A.x1 && z > A.z0 && z < A.z1; if (!mine && inA(me.foot.x, me.foot.z) && inA(qx, qz)) mine = true; }
      if (!mine) for (const l of [-3, 0, 3]) if (!blocked(me.foot.x, me.foot.z, qx + tx * l, qz + tz * l)) { mine = true; break; }
      if (mine) chShake('s'); }
  }
  // ── 가로 문은 한 방향 — 아래 (남쪽)에서는 문 · 위 (북쪽)에서는 그냥 벽 (안 부순 문만 · 부순 문은 열린 문 그대로) ──
  function chTdDoorInit() {
    for (const o of objs) { if (o.type !== 'door' || !o.L || !o.L.nz || !o.B || !CH_TUTT.has(o.B.type)) continue; const L = o.L, LW = L.w || DOOR;
      o.tdUp = true; if (o.tdCv) scene.remove(o.tdCv); o.tdCv = flat(LW + WALL, WALL, L.cx, L.cz, wallMat, -0.5035); o.tdCv.visible = false;
      o.tdArS = []; for (const m of L.arw || []) { if (m.position.z < L.cz) m.visible = false; else o.tdArS.push(m); }   // 위쪽 화살표는 없다
      o.tdGm = []; for (const B2 of [o.B, L.out]) for (const D of (B2 && B2.doors) || []) if (D.gm && Math.abs(D.cx - L.cx) < 0.05 && Math.abs(D.cz - L.cz) < 0.05) o.tdGm.push(D.gm); }   // 맞은편 조각이 그린 검은 문틀 — 위에서 볼 때는 같이 숨긴다
  }
  function chTdDoors() {                     // 내가 문 위쪽에 있으면 벽으로 보인다 (체력바 · 문짝 숨김)
    if (!me) return; const mz = me.foot.z;
    for (const o of objs) { if (!o.tdUp) continue; if (o.dead) { if (o.tdCv && o.tdCv.visible) { o.tdCv.visible = false; for (const m of o.tdGm) m.visible = true; for (const m of o.tdArS) m.visible = true; } continue; } const up = o.off || mz < o.L.cz - 0.05;
      if (o.tdCv) o.tdCv.visible = up; o.mesh.visible = !up; if (up && o.hpBar) o.hpBar.visible = false;
      if (o.tdSh !== up) { o.tdSh = up; for (const m of o.tdGm) m.visible = !up; if (!o.off) for (const m of o.tdArS) m.visible = !up; } }
  }
  // ── 칸 길 ──
  function chTdPath(from, to) {              // 너비 우선 — [from … to] (결전의 방 칸 · 격리 칸은 목적지일 때만)
    if (!from || !to) return null; if (from === to) return [from];
    const prev = new Map([[from, null]]), q = [from];
    for (let i = 0; i < q.length; i++) { const u = q[i]; for (const v of u.nb) { if (prev.has(v) || ((v.t === 'boss' || v.t === 'cage') && v !== to)) continue; prev.set(v, u);
        if (v === to) { const out = []; for (let p = v; p; p = prev.get(p)) out.push(p); return out.reverse(); } q.push(v); } }
    return null;
  }
  function chTdFirstT(P) {                   // 격리 칸 벽을 뚫는 데 걸리는 시간 — 보스 혼자 결전의 방까지 가는 시간을 칸 지도에서 세어, 닿는 때가 runT × leadK 가 되게
    const T = CH_TDB, H = P.H, L = H - 0.02, out = []; let sum = 0, n = 0;
    for (const bc of chTdW.cells.values()) { if (bc.t !== 'boss') continue; const path = chTdPath(P.cageC, bc); if (!path) continue; let t = 0;
      for (let i = 0; i + 1 < path.length; i++) { const a = path[i], b = path[i + 1], ux = Math.sign(b.wx - a.wx), uz = Math.sign(b.wz - a.wz), lines = new Map();
        const x0 = ux ? Math.min(a.wx, b.wx) + ux * H : a.wx - L, x1 = ux ? Math.max(a.wx, b.wx) + ux * H : a.wx + L, z0 = uz ? Math.min(a.wz, b.wz) + uz * H : a.wz - L, z1 = uz ? Math.max(a.wz, b.wz) + uz * H : a.wz + L;
        for (const sg of chTdSegs(x0, z0, x1, z1, out)) { const hz = sg[1] === sg[3], perp = hz ? !!uz : !!ux, key = (perp ? 'p' : 'q') + Math.round((hz ? sg[1] : sg[0]) * 4); if (i === 0 && perp && Math.abs((hz ? sg[1] : sg[0]) - (a.wz - P.U / 2)) < 0.3) continue;   // 격리 칸 벽 자체는 뺀다
          lines.set(key, (lines.get(key) || false) || !chTdWood(sg)); }
        t += P.U / MY_SPEED; for (const hard of lines.values()) t += T.wallT * (hard ? 1 : T.partK) + T.ramBackT; }
      sum += t; n++; }
    P.solo = n ? sum / n : 0;
    return Math.max(T.firstMin, Math.min(T.firstMax, T.runT * T.leadK - P.solo));
  }
  // ── 추격 — 칸 가운데 줄만 탄다 (가로 줄 · 세로 줄) · 꺾을 때는 칸 한가운데에서 · 벽은 들이받아 뚫는다 ──
  function chTdMyCell(P) {                   // 내가 있는 칸 (결전의 방 안이면 그 방의 입구 칸)
    const A = chTdArNow(); if (A && me.foot.x > A.x0 && me.foot.x < A.x1 && me.foot.z > A.z0 && me.foot.z < A.z1) return chTdCellAt(A.lk[0], A.lk[1] - P.U) || P.tc || chTdW.start;
    const c = chTdCellAt(me.foot.x, me.foot.z); return c && c.t !== 'boss' ? c : P.tc || chTdW.start;
  }
  function chTdLoad(P, ux, uz) {             // 앞면을 막고 선 몸들의 무게 (불도저와 같은 식 — 닿은 몸 + 그 몸에 기댄 몸)
    const H = P.H, row = [], tx = -uz, tz = ux;
    for (const b of bodies) { if (b.fixed || b.sleep || b.dead || b.prop || !(b.kind === 'citizen' || isZombie(b))) continue;
      const dx = b.foot.x - P.x, dz = b.foot.z - P.z, u = dx * ux + dz * uz, v = dx * tx + dz * tz;
      if (u < H * 0.4 || u > H + 4.2 || Math.abs(v) > H + b.r * 0.6) continue; b.ldU = u; b.ldV = v; b.ldOn = false; row.push(b); }
    row.sort((p, q) => p.ldU - q.ldU); let load = 0;
    for (let i = 0; i < row.length; i++) { const b = row[i];
      if (b.ldU < H + b.r + 0.14) b.ldOn = true; else for (let j = 0; j < i; j++) { const o = row[j]; if (o.ldOn && Math.hypot(o.ldU - b.ldU, o.ldV - b.ldV) < o.r + b.r + 0.12) { b.ldOn = true; break; } }
      if (b.ldOn) load += chCarW(b); }
    return load;
  }
  function chTdLoadK(P, ux, uz, dt) {        // 무리에 막히면 느려진다 · 오래 (1.5초) 못 가면 잠깐 무게가 무한대 (밀고 나간다)
    const T = CH_TDB, load = chTdLoad(P, ux, uz); P.load = load; let lk = load > 0 ? Math.max(0, 1 - load / (CH_PUSH * T.mass)) : 1;
    if (P.free > 0) { P.free -= dt; return 1; }
    if (lk < 0.3) { if ((P.stall += dt) >= T.stallT) { P.stall = 0; P.free = T.stallFree; } } else P.stall = Math.max(0, P.stall - dt);
    return lk;
  }
  function chTdRamGo(P, ux, uz, want, g) {   // 벽 줄을 들이받기 시작 (g = 앞면에서 벽까지 떨어진 거리 — 벽 앞에 몰린 나를 두고 떨어져 설 때)
    const T = CH_TDB, segs = chTdStrip(P, ux, uz, g).filter((sg) => !sg.tdFx && !sg.tdBox); if (!segs.length) return false;
    const hard = segs.some((sg) => !chTdWood(sg)), tt = P.mode === 'cage' ? P.firstT : T.wallT * (hard ? 1 : T.partK), n = Math.max(1, Math.round(tt / (T.ramBackT + T.ramHitT + T.ramWait)));
    P.ram = { ux, uz, segs, T: tt, cyc: tt / n, t: 0, n: 0, x0: P.x, z0: P.z, hard, want, g: g || 0, early: false }; return true;
  }
  function chTdRam(P, dt) {                  // 살짝 물러났다 들이받기를 되풀이 — 시간이 차면 받는 순간 뚫고 튀어나온다
    const T = CH_TDB, R = P.ram; R.segs = R.segs.filter((sg) => (sg.wo ? !sg.wo.dead : walls.includes(sg)));
    if (!R.segs.length) { P.x = R.x0; P.z = R.z0; P.ram = null; return; }   // 누가 먼저 뚫었다
    if (R.early) { const dir = R.ux || R.uz, fc = (R.ux ? R.x0 : R.z0) + dir * P.H, mA = R.ux ? me.foot.x : me.foot.z, mB = R.ux ? me.foot.z : me.foot.x, pB = R.ux ? R.z0 : R.x0;
      if (dir * (mA - fc - dir * R.g) > 0.1) { if (R.blind) { P.x = R.x0; P.z = R.z0; P.ram = null; return; } R.early = false; }   // 내가 벽을 넘어갔다 — 끝까지 뚫는다 (찧기만 하던 벽이면 그만두고 다시 쫓는다)
      else if (!(dir * (mA - fc) > -1.8 && Math.abs(mB - pB) < P.U / 2 + 0.2 && isZombie(me) && me.hp > 0)) { P.x = R.x0; P.z = R.z0; P.ram = null; return; } }   // 내가 그 틈에서 빠져 딴 데로 갔다 — 그만두고 쫓는다
    R.t += dt; const c = R.t - R.n * R.cyc, w = Math.max(0, R.cyc - T.ramBackT - T.ramHitT); let off = 0; P.vx = P.vz = 0;
    if (c >= R.cyc) { R.n++; P.x = R.x0; P.z = R.z0; const last = R.t >= R.T - 1e-3;
      chTdRamFx(P, R.segs, R.ux, R.uz, last, R.g);
      if (R.blind) { const tx = -R.uz, tz = R.ux; for (const b of bodies) { if (b.dead || b.fixed || b.sleep || !(isZombie(b) || b.kind === 'citizen') || b.tdB || b.tdP) continue; const dx = b.foot.x - P.x, dz = b.foot.z - P.z, u = dx * R.ux + dz * R.uz, v = dx * tx + dz * tz; if (u > P.H - 1.6 && u < P.H + R.g + 0.4 && Math.abs(v) < P.H + 0.2) chTdHurt(P, b, T.slamK / T.dotGap, false); }
        if ((R.pn = (R.pn || 0) + 1) >= T.poundN) { const pc = P.prevC && P.prevC !== P.cell && P.cell.nb.includes(P.prevC) ? P.prevC : null; P.ram = null; P.back = { c: pc, rest: pc ? 0 : T.backRest }; return; } }   // 찧을 때마다 앞에 몰린 몸이 다친다 · 몇 번 찧으면 물러난다
      if (last) { const fx = P.x + R.ux * (P.H + R.g), fz = P.z + R.uz * (P.H + R.g); chTdBreak(P, R.segs, R.ux, R.uz, R.g);
        if (Math.hypot(fx - me.foot.x, fz - me.foot.z) < T.fxR) { dust(fx, fz, 20, 2.6); debris(fx + R.ux, fz + R.uz, 22, [0x2b2b2b, 0x3a3a3a, 0x777777], 0.3, 8); chShake('n', fx, fz); }
        P.burst = Math.min(T.burstD * (R.hard ? 1 : 0.5), Math.max(0.6, R.want)) + R.g; P.bux = R.ux; P.buz = R.uz; if (P.mode === 'cage') P.mode = 'chase'; P.ram = null; }
      return; }
    if (c > w + T.ramBackT) { const k = (c - w - T.ramBackT) / T.ramHitT; off = T.ramBack * (1 - k * k); P.vx = R.ux * T.ramBack / T.ramHitT; P.vz = R.uz * T.ramBack / T.ramHitT; }
    else if (c > w) { const k = (c - w) / T.ramBackT; off = T.ramBack * k * (2 - k); }
    P.x = R.x0 - R.ux * off; P.z = R.z0 - R.uz * off;
  }
  function chTdTrail(P, cc, tc) {            // 내가 지나온 칸을 그대로 따라온다 — 늘 뒤에서 온다 (되돌아간 고리는 잘라낸다)
    let TR = P.trail; if (!TR || !TR.length) TR = P.trail = [cc]; const last = TR[TR.length - 1];
    if (tc !== last) { const i = TR.indexOf(tc); if (i >= 0) TR.length = i + 1; else if (last.nb.includes(tc)) TR.push(tc);
      else { const p = chTdPath(last, tc); if (p) for (let j = 1; j < p.length; j++) { const k = TR.indexOf(p[j]); if (k >= 0) TR.length = k + 1; else TR.push(p[j]); } else TR.push(tc); } }
    const j = TR.indexOf(cc); if (j > 0) TR.splice(0, j); else if (j < 0) P.trail = TR = chTdPath(cc, tc) || [cc, tc];
    return TR;
  }
  const chTdFlee = () => !!chTdB && !chTdB.dead && (chTdB.mode === 'chase' || chTdB.mode === 'cage');   // 쫓기는 중인가 (결전의 방에 들어오기 전)
  function chTdExit(P, cc, ux, uz) {         // 그 칸의 그쪽 가장자리 — 2 = 트였다 · 1 = 칸막이나 문이 난 벽 (들이받으면 뚫린다) · 0 = 막힌 벽
    const U = P.U, L = P.H - 0.3, ex = cc.wx + ux * U / 2, ez = cc.wz + uz * U / 2, segs = ux ? chTdSegs(ex - 0.3, cc.wz - L, ex + 0.3, cc.wz + L, []) : chTdSegs(cc.wx - L, ez - 0.3, cc.wx + L, ez + 0.3, []);
    if (!segs.length) return 2; const nbc = chTdCellAt(cc.wx + ux * U, cc.wz + uz * U);
    return segs.every(chTdWood) || (nbc && cc.nb.includes(nbc)) ? 1 : 0;
  }
  function chTdChase(P, dt) {
    const T = CH_TDB, U = P.U, H = P.H; P.vx = P.vz = 0; P.car.tkPh = '';
    if (!P.go) return;
    if (P.ram) { chTdRam(P, dt); return; }
    if (P.burst > 0) {                       // 벽을 뚫고 튀어나온다
      const v = CAR_SPEED * T.burstV, st = Math.min(P.burst, v * dt), pr = chTdProbe(P, P.bux, P.buz, st);
      P.x += P.bux * pr.go; P.z += P.buz * pr.go; P.burst -= st; P.vx = P.bux * v; P.vz = P.buz * v; P.car.tkPh = 'dash'; P.car.tkM = 1; if (pr.go < st - 1e-4) P.burst = 0;
      return; }
    const cc = chTdCellAt(P.x, P.z) || P.cell; if (cc !== P.cell) P.prevC = P.cell; P.cell = cc;
    const A = chTdArNow(), tc = P.mode === 'cage' ? chTdW.start : chTdMyCell(P); P.tc = tc;
    if (A && cc.t === 'boss' && cc === chTdCellAt(A.lk[0], A.lk[1] - U) && Math.abs(P.x - cc.wx) < 0.05 && Math.abs(P.z - cc.wz) < 0.05) { chTdArenaIn(P, A); return; }   // 결전의 방에 다 들어왔다
    if (P.back) { const B = P.back;         // 막힌 벽 앞의 몸을 찧은 뒤 — 들어온 칸으로 물러나 잠깐 섰다가 다시 달려든다 (그 틈에 빠져나갈 수 있다)
      if (B.rest > 0 || !B.c) { B.rest -= dt; if (!(B.rest > 0)) P.back = null; return; }
      const bx = B.c.wx - P.x, bz = B.c.wz - P.z, onV = Math.abs(P.x - cc.wx) < 1e-3, onH = Math.abs(P.z - cc.wz) < 1e-3; let ux = 0, uz = 0, want = 0;
      if (Math.abs(bz) > 1e-3 && !onV) { ux = Math.sign(cc.wx - P.x); want = Math.abs(cc.wx - P.x); } else if (Math.abs(bx) > 1e-3 && !onH) { uz = Math.sign(cc.wz - P.z); want = Math.abs(cc.wz - P.z); }
      else if (Math.abs(bz) > 1e-3) { uz = Math.sign(bz); want = Math.abs(bz); } else if (Math.abs(bx) > 1e-3) { ux = Math.sign(bx); want = Math.abs(bx); }
      if (!want) { B.rest = T.backRest; return; }
      const v = Math.max(MY_SPEED, meSpeed()), st = Math.min(want, v * dt), go = Math.min(st, chTdProbe(P, ux, uz, Math.min(want, U)).go);
      P.x += ux * go; P.z += uz * go; P.vx = ux * v; P.vz = uz * v; P.spd = v; if (Math.abs(P.x - cc.wx) < 1e-4) P.x = cc.wx; if (Math.abs(P.z - cc.wz) < 1e-4) P.z = cc.wz;
      if (go < st - 1e-4) B.rest = T.backRest;
      return; }
    const TR = chTdTrail(P, cc, tc); let gx = cc.wx, gz = cc.wz, nc = null, way = false;   // way = 길을 따라가는 중 (나는 더 멀리 있다)
    if (cc.t === 'boss' && tc === cc) way = true;                                        // 결전의 방 입구 칸 — 한가운데까지
    else if (tc === cc) { const dx = me.foot.x - P.x, dz = me.foot.z - P.z, ax = Math.abs(dx), az = Math.abs(dz); let xa = ax >= az;   // 같은 칸 — 내 쪽으로 (줄 위에서)
      if (ax > P.hb && az > P.hb) { const ex = chTdExit(P, cc, Math.sign(dx), 0), ez = chTdExit(P, cc, 0, Math.sign(dz)); if (ex !== ez) xa = ex > ez; }   // 모서리 틈에 있다 — 나갈 수 있는 벽 (칸막이 · 문이 난 벽) 쪽으로
      if (xa) gx = me.foot.x; else gz = me.foot.z; }
    else { nc = TR[1] || null;
      if (nc && nc === tc && tc.t !== 'boss') { if (nc.wx !== cc.wx) gx = me.foot.x; else gz = me.foot.z; }   // 바로 옆 칸 — 그 줄에서 내 자리까지
      else if (nc) { gx = nc.wx; gz = nc.wz; way = true; } }
    const ex = gx - P.x, ez = gz - P.z, onV = Math.abs(P.x - cc.wx) < 1e-3, onH = Math.abs(P.z - cc.wz) < 1e-3; let ux = 0, uz = 0, want = 0;
    if (Math.abs(ez) > 1e-3 && !onV) { ux = Math.sign(cc.wx - P.x); want = Math.abs(cc.wx - P.x); }          // 세로로 가야 하는데 세로 줄 위가 아니다 → 먼저 칸 가운데로
    else if (Math.abs(ex) > 1e-3 && !onH) { uz = Math.sign(cc.wz - P.z); want = Math.abs(cc.wz - P.z); }
    else if (Math.abs(ez) > 1e-3 && Math.abs(ez) >= Math.abs(ex)) { uz = Math.sign(ez); want = Math.abs(ez); }
    else if (Math.abs(ex) > 1e-3) { ux = Math.sign(ex); want = Math.abs(ex); }
    if (!want) return;
    const sawOn = P.saw.ph === 'on' || P.saw.ph === 'out', lk = chTdLoadK(P, ux, uz, dt), full = chTdProbe(P, ux, uz, Math.min(want, U));
    let v = Math.max(MY_SPEED, meSpeed()) * (sawOn ? T.sawK : 1);
    P.caught = (tc === cc || nc === tc) && full.go >= Math.min(want, U) - 1e-4; if (P.caught && !sawOn) v *= T.catchK;   // 따라잡았다 — 벽 없이 바로 앞 → 1.1배로 달려든다
    const st = Math.min(want, v * lk * dt); let go = Math.min(st, full.go), hold = -1;
    if (!way && P.mode !== 'cage' && full.hit.length && full.go < Math.min(want, U) - 1e-4 && isZombie(me) && me.hp > 0) {   // 벽이 앞에 있다 — 내가 보스 앞면과 그 벽 사이에 몰렸으면 벽에서 떨어져 선다 (벽을 따라 문까지 갈 틈)
      const dir = ux || uz, fc = (ux ? P.x : P.z) + dir * H, mA = ux ? me.foot.x : me.foot.z, mB = ux ? me.foot.z : me.foot.x, pB = ux ? P.z : P.x;
      if (Math.abs(mB - pB) < U / 2 && dir * (mA - fc) > -1 && dir * (mA - fc - dir * full.go) < 0.1) { const nbc = chTdCellAt(cc.wx + ux * U, cc.wz + uz * U), link = !!nbc && cc.nb.includes(nbc), wood = full.hit.every(chTdWood);
        if (wood || link) { const room = Math.max(0, full.go - T.nookD); if (st >= room - 1e-4) { go = Math.min(go, room); hold = wood || nbc.t !== 'boss' ? 1 : 0; } } } }
    P.x += ux * go; P.z += uz * go; P.vx = ux * v * lk; P.vz = uz * v * lk; P.spd = v * lk;
    if (Math.abs(P.x - cc.wx) < 1e-4) P.x = cc.wx; if (Math.abs(P.z - cc.wz) < 1e-4) P.z = cc.wz;
    if (go < st - 1e-4 && full.hit.some((sg) => sg.tdFx || sg.tdBox)) { const A2 = chTdArNow(); for (const sg of full.hit) { if (sg.tdFx && !sg.tdFx.dead) chTdArSmash(A2, { fx: sg.tdFx, x0: sg.tdFx.x0, z0: sg.tdFx.z0, x1: sg.tdFx.x1, z1: sg.tdFx.z1 }); else if (sg.tdBox && !sg.tdBox.dead) chTdArSmash(A2, { box: sg.tdBox, x0: sg.tdBox.foot.x - 1, z0: sg.tdBox.foot.z - 1, x1: sg.tdBox.foot.x + 1, z1: sg.tdBox.foot.z + 1 }); } return; }   // 결전의 방 기물 · 철박스 — 밀고 들어가며 바로 부순다
    if (hold === 1) { P.vx = P.vz = 0; if (chTdRamGo(P, ux, uz, want - go, full.go - go)) P.ram.early = true; return; }   // 칸막이 · 건너편 칸으로 이어진 (문이 난) 벽 — 그 자리에서 들이받는다 (나는 그동안 문을 부수고 빠져나갈 수 있다)
    const pound = (g) => { if (chTdRamGo(P, ux, uz, want - go, g)) { const R = P.ram; R.early = R.blind = true; R.T = 1e9; R.cyc = T.ramBackT + T.ramHitT + T.ramWait; } };   // 벽은 안 뚫고 그 앞의 몸만 찧는다 (보스 앞은 숨을 데가 아니다)
    if (hold === 0) { P.vx = P.vz = 0; pound(full.go - go); return; }   // 결전의 방 입구 벽 — 문이 부서질 때까지는 안 뚫는다 (방이 아직 없다)
    if (go < st - 1e-4 && full.hit.length) {   // 벽에 닿았다 — 내가 그 벽 너머에 있을 때만 들이받아 뚫는다 (옆벽은 안 부순다)
      const dir = ux || uz, wc = (ux ? P.x : P.z) + dir * H, mA = ux ? me.foot.x : me.foot.z, mB = ux ? me.foot.z : me.foot.x, pB = ux ? P.z : P.x;
      P.vx = P.vz = 0; if (way || P.mode === 'cage' || dir * (mA - wc) > 0.1) chTdRamGo(P, ux, uz, want - go);
      else if (isZombie(me) && me.hp > 0 && Math.abs(mB - pB) < U / 2 && dir * (mA - wc) > -1.6) pound(0); }   // 막힌 벽 앞에 몰린 나
  }
  function chTdArenaIn(P, A) {               // 결전의 방에 다 들어왔다 — 들어온 구멍은 잔해로 막힌다 (안에서 못 나간다 · 밖에 남은 동료는 들어올 수 있다)
    P.mode = 'arena'; P.ar = A; P.dash = null; P.dashAt = rand(2, 3); P.ram = null; P.back = null; P.burst = 0;
    P.seal = { z: A.z1, x0: P.x - P.H - 0.8, x1: P.x + P.H + 0.8 };
    const w = P.seal.x1 - P.seal.x0, t = chTexOf(256, 40, (g) => { for (let i = 0; i < 46; i++) { const x = (i * 53 % 256), y = 6 + (i * 29 % 26), r = 5 + (i * 17 % 9); g.fillStyle = ['#2b2b2b', '#3a3a3a', '#55585c', '#1f2124'][i % 4]; g.beginPath(); g.moveTo(x - r, y + r * 0.6); g.lineTo(x - r * 0.4, y - r * 0.7); g.lineTo(x + r * 0.7, y - r * 0.5); g.lineTo(x + r, y + r * 0.5); g.closePath(); g.fill(); } });
    if (P.rub) scene.remove(P.rub); P.rub = new THREE.Mesh(new THREE.PlaneGeometry(w, 1.5).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ map: t, transparent: true, depthTest: false, depthWrite: false })); P.rub.position.set((P.seal.x0 + P.seal.x1) / 2, 0.03, A.z1); P.rub.renderOrder = -0.5; scene.add(P.rub);
    dust(P.rub.position.x, A.z1, 24, 3); debris(P.rub.position.x, A.z1, 24, [0x2b2b2b, 0x3a3a3a, 0x777777], 0.3, 6);
  }
  // ── 흡입 톱날 — 15초 쉬고 5초 작동 (네 면이 같이) · 쉬는 동안은 몸통 속 · 작동 중엔 좀비를 빨아들인다 (가까울수록 세다) ──
  function chTdSawSee(P) {                   // 켤 만한가 — 좀비가 가까이, 벽 없이 보인다
    const T = CH_TDB; for (const z of bodies) { if (!isZombie(z) || !(z.hp > 0)) continue; const d = Math.hypot(z.foot.x - P.x, z.foot.z - P.z); if (d < T.sawSee && !blocked(P.x, P.z, z.foot.x, z.foot.z)) return true; } return false;
  }
  function chTdSaw(P, dt, stun) {
    const T = CH_TDB, S = P.saw; S.spin += dt * 26;
    if (!P.sw.some((q) => q.on)) { if (S.ph !== 'rest') { S.ph = 'rest'; S.ext = 0; } return; }
    if (stun) return;
    if (S.ph === 'rest') { S.t -= dt; if (S.t <= 0 && P.go && P.mode !== 'cage' && !P.ram && !(P.burst > 0) && !P.dash && chTdSawSee(P)) { S.ph = 'out'; S.t = 0; chTdSawBodies(P, true); } }
    else if (S.ph === 'out') { S.t += dt; S.ext = Math.min(1, S.t / T.sawMove); if (S.ext >= 1) { S.ph = 'on'; S.t = T.sawOn; } }
    else if (S.ph === 'on') { S.t -= dt; if (S.t <= 0) { S.ph = 'in'; S.t = 0; } }
    else { S.t += dt; S.ext = Math.max(0, 1 - S.t / T.sawMove); if (S.ext <= 0) { S.ph = 'rest'; S.t = T.sawRest; chTdSawBodies(P, false); } }
  }
  // ── 결전의 방 — 돌 수 있다. 가까운 좀비에게 다가가다가: 가까운 면을 그쪽으로 돌려 조준 (2초) → 0.2초 살짝 물러남 → 돌진 (불도저 거리의 2/3) ──
  function chTdObbHit(x, z, a, H, x0, z0, x1, z1) {   // 돌아간 보스 네모와 바로 선 네모가 겹치나
    const c = Math.cos(a), s = Math.sin(a), hx = (x1 - x0) / 2, hz = (z1 - z0) / 2, dx = (x0 + x1) / 2 - x, dz = (z0 + z1) / 2 - z, E = H * (Math.abs(c) + Math.abs(s));
    if (Math.abs(dx) > hx + E || Math.abs(dz) > hz + E) return false;
    return Math.abs(dx * c + dz * s) <= H + hx * Math.abs(c) + hz * Math.abs(s) && Math.abs(-dx * s + dz * c) <= H + hx * Math.abs(s) + hz * Math.abs(c);
  }
  function chTdArThings(A) {                 // 방 안 기물 · 철박스 (살아 있는 것) — 네모로
    const out = []; for (const q of A.fx || []) if (!q.dead) out.push({ fx: q, x0: q.x0, z0: q.z0, x1: q.x1, z1: q.z1 });
    for (const b of A.bxL || []) if (b && !b.dead && b.tdR) out.push({ box: b, x0: b.foot.x - b.tdW / 2, z0: b.foot.z - b.tdD / 2, x1: b.foot.x + b.tdW / 2, z1: b.foot.z + b.tdD / 2 });
    return out;
  }
  function chTdArSmash(A, q) {               // 보스가 기물 · 철박스를 부쉈다 (철박스는 든 것이 나온다)
    const x = (q.x0 + q.x1) / 2, z = (q.z0 + q.z1) / 2;
    if (q.box) { if (!q.box.dead) breakSafe(q.box); }
    else { q.fx.dead = true; if (q.fx.R) { chTdArUnrect(q.fx.R); q.fx.R = null; } if (A && A.ovRe) A.ovRe(); dust(x, z, 14, 1.6); debris(x, z, 16, [0x3a414b, 0x8f96a0, 0xe9edf1, 0x1d2026], 0.34, 6.5); chSparks(x, z, 8, 0.6); }
    chShake('s', x, z);
  }
  function chTdArMove(P, A, dx, dz, dash, dt) {   // 방 안에서 그만큼 — 바깥벽은 못 넘는다 · 기물 · 철박스는 막고 있다가 (불도저가 벽 뚫는 시간의 70%) 부서진다 · 돌진이면 바로. 못 간 쪽이 있으면 true
    const T = CH_TDB, H = P.H, c = Math.cos(P.a), s = Math.sin(P.a), E = H * (Math.abs(c) + Math.abs(s)), TH = chTdArThings(A); let stop = false;
    for (const [mx, mz] of [[dx, 0], [0, dz]]) { if (!mx && !mz) continue; let nx = P.x + mx, nz = P.z + mz, ok = true;
      const cx = Math.max(A.x0 + E, Math.min(A.x1 - E, nx)), cz = Math.max(A.z0 + E, Math.min(A.z1 - E, nz)); if (Math.abs(cx - nx) > 1e-4 || Math.abs(cz - nz) > 1e-4) stop = true; nx = cx; nz = cz;
      for (const q of TH) { if ((q.fx && q.fx.dead) || (q.box && q.box.dead) || !chTdObbHit(nx, nz, P.a, H, q.x0, q.z0, q.x1, q.z1)) continue; const o = q.fx || q.box;
        o.tdT = (o.tdT || 0) + dt * (dash ? Math.max(1, 6 * P.car.tkM) : 1); o.tdAt = clock;
        if (dash || o.tdT >= CH_TK_WALL_T * T.boxT) { chTdArSmash(A, q); if (dash) P.car.tkM -= 0.15; } else { ok = false; stop = true; if (clock >= (o.tdFl || 0)) { o.tdFl = clock + 0.45; dust((q.x0 + q.x1) / 2, (q.z0 + q.z1) / 2, 5, 0.8); } } }
      if (ok) { P.x = nx; P.z = nz; } }
    return stop;
  }
  function chTdArena(P, dt) {
    const T = CH_TDB, A = P.ar, S = P.saw, H = P.H; P.vx = P.vz = 0; P.car.tkPh = '';
    { const c = Math.cos(P.a), s = Math.sin(P.a), E = H * (Math.abs(c) + Math.abs(s)); P.x = Math.max(A.x0 + E, Math.min(A.x1 - E, P.x)); P.z = Math.max(A.z0 + E, Math.min(A.z1 - E, P.z)); }
    let tg = null, bd = Infinity; for (const z of bodies) { if (!isZombie(z) || !(z.hp > 0) || z.foot.x < A.x0 || z.foot.x > A.x1 || z.foot.z < A.z0 || z.foot.z > A.z1) continue; const d = Math.hypot(z.foot.x - P.x, z.foot.z - P.z); if (d < bd) { bd = d; tg = z; } }
    const D = P.dash, sawOn = S.ph === 'on' || S.ph === 'out';
    const meIn = isZombie(me) && me.hp > 0 && me.foot.x >= A.x0 && me.foot.x <= A.x1 && me.foot.z >= A.z0 && me.foot.z <= A.z1, wt = !sawOn && meIn ? me : tg;   // 불도저처럼 — 평소엔 나한테 곧장 온다 · 톱날을 켠 동안엔 가장 가까운 좀비 쪽으로
    if (D) { D.t += dt;
      if (D.ph === 'aim') {                  // 가까운 면을 돌진할 쪽으로 돌린다 — 앞 절반 동안은 상대를 따라가며 겨눈다
        if (tg && D.t < T.aimT * 0.5) { const dn = chTankDense(P.car); if (dn) D.th = Math.atan2(dn[1], dn[0]); let best = 9; for (let i = 0; i < 4; i++) { let d = D.th - (D.a0 + (i - 1) * Math.PI / 2); d = Math.atan2(Math.sin(d), Math.cos(d)); if (Math.abs(d) < Math.abs(best)) best = d; } D.a1 = D.a0 + best; }
        const k = Math.min(1, D.t / T.aimT), e = k < 0.5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2; P.a = D.a0 + (D.a1 - D.a0) * e;
        if (k >= 1) { P.a = D.a1; D.ph = 'back'; D.t = 0; D.ux = Math.cos(D.th); D.uz = Math.sin(D.th); } }
      else if (D.ph === 'back') { const st = T.backD / T.backT * dt; chTdArMove(P, A, -D.ux * st, -D.uz * st, false, dt); if (D.t >= T.backT) { D.ph = 'dash'; D.t = 0; D.left = T.dashK * CAR_SPEED * 1.56 * 1.05; P.car.tkM = 1; } }
      else if (D.ph === 'dash') { const v = CAR_SPEED * 1.56 * Math.max(0, P.car.tkM), st = Math.min(D.left, v * dt); P.car.tkPh = 'dash'; P.vx = D.ux * v; P.vz = D.uz * v;
        const hit = chTdArMove(P, A, D.ux * st, D.uz * st, true, dt); D.left -= st;
        if (hit) { const fx = P.x + D.ux * H, fz = P.z + D.uz * H; dust(fx, fz, 18, 2.2); debris(fx, fz, 14, [0x2b2b2b, 0x3a3a3a, 0x777777], 0.26, 6); chShake('n', P.x, P.z); }
        if (hit || D.left <= 0.01 || P.car.tkM < 0.08) { D.ph = 'rest'; D.t = 0; D.rest = rand(1.5, 2.5); P.car.tkPh = ''; P.vx = P.vz = 0; } }
      else if (D.t >= D.rest) { P.dash = null; P.dashAt = rand(2, 3); }
      return; }
    if (!tg) return;
    if (!sawOn && S.ph === 'rest' && (P.dashAt -= dt) <= 0) { const dn = chTankDense(P.car);   // 불도저처럼 — 9칸 안 좀비가 가장 많이 몰린 쪽으로 돌진 (둘레에 아무도 없으면 안 한다)
      if (dn) { P.dash = { ph: 'aim', t: 0, a0: P.a, a1: P.a, th: Math.atan2(dn[1], dn[0]), ux: 0, uz: 0, left: 0, rest: 0 }; return; } P.dashAt = 0.4; }
    const wd = Math.hypot(wt.foot.x - P.x, wt.foot.z - P.z); if (wd < 0.6) return;
    const ux = (wt.foot.x - P.x) / wd, uz = (wt.foot.z - P.z) / wd, lk = chTdLoadK(P, ux, uz, dt), v = Math.max(MY_SPEED, meSpeed()) * (sawOn ? T.sawK : 1) * lk, st = Math.min(wd, v * dt);
    chTdArMove(P, A, ux * st, uz * st, false, dt); P.vx = ux * v; P.vz = uz * v; P.spd = v;
  }
  // ── 몸 밀어내기 · 드릴 / 톱날 도트 · 치임 · 깔려 부서지는 것 ──
  const chTdWl = [], chTdO = { pen: 0, nx: 0, nz: 0, i: -1 };
  function chTdRects(P) {                    // 보스 콜라이더 — 몸통 + 살아 있는 드릴 (보스 안 자리 · [가운데 x, z, 반 폭 x, z])
    const R = P.rc || (P.rc = []); R.length = 0; R.push([0, 0, P.hb, P.hb]);
    for (const on of [true, false]) { for (const q of P.dr) if (q.on === on) { const [lx, lz] = chTdFaceP(q.face, P.dN, q.sd * P.dT), v = q.face % 2 === 0; R.push([lx, lz, v ? P.dHt : P.dHn, v ? P.dHn : P.dHt]); } if (on) P.rcLive = R.length; }   // 부서진 드릴도 밑동이 남아 길을 막는다 (보스와 벽 사이로는 못 지나간다) — 도트는 살아 있는 드릴만
    if (P.burst > 0 && P.mode === 'chase') { const f = CH_TD_FN.findIndex((n) => n[0] === P.bux && n[1] === P.buz); if (f >= 0) for (const sd of [-1, 1]) { const [lx, lz] = chTdFaceP(f, P.dN, sd * P.dN); R.push([lx, lz, P.dHn, P.dHn]); } }   // 벽을 뚫고 튀어나오는 동안 — 앞면 양 모서리도 막힌다 (앞에 있던 몸은 옆으로 못 새고 다 같이 밀려 나간다)
    return R;
  }
  function chTdOut(R, lx, lz, r, o, from, to) {  // 원이 콜라이더에 파묻혔나 — 가장 깊은 네모 · 빼낼 방향 · 깊이
    o.pen = 0; o.i = -1;
    for (let i = from || 0, n = to || R.length; i < n; i++) { const q = R[i], cx = q[0], cz = q[1], hx = q[2], hz = q[3], qx = Math.max(cx - hx, Math.min(cx + hx, lx)), qz = Math.max(cz - hz, Math.min(cz + hz, lz)), ox = lx - qx, oz = lz - qz, d = Math.hypot(ox, oz);
      if (d >= r) continue; let pen, nx, nz;
      if (d > 1e-6) { pen = r - d; nx = ox / d; nz = oz / d; }
      else { const px = hx - Math.abs(lx - cx), pz = hz - Math.abs(lz - cz); if (px < pz) { pen = px + r; nx = lx < cx ? -1 : 1; nz = 0; } else { pen = pz + r; nx = 0; nz = lz < cz ? -1 : 1; } }
      if (pen > o.pen) { o.pen = pen; o.nx = nx; o.nz = nz; o.i = i; } }
    return o.i >= 0;
  }
  function chTdClear(ax, az, bx, bz) { for (const w of chTdWl) if (crosses(ax, az, bx, bz, w)) return false; return true; }   // 그 걸음이 벽을 안 넘나
  function chTdMark(P) {                     // 보스가 걸친 조각들 = 한 공간 (그 안의 좀비가 보스 · 부품을 때릴 수 있다)
    P.spN++; const c = Math.cos(P.a), s = Math.sin(P.a), E = P.H * (Math.abs(c) + Math.abs(s)) - 0.06;
    for (const B of chBNear(P.x - E, P.z - E, P.x + E, P.z + E, chTdQ)) { if (B.parent || B.type === 'hill') continue; if (B.x1 > P.x - E && B.x0 < P.x + E && B.z1 > P.z - E && B.z0 < P.z + E) B.tdSp = P.spN; }
  }
  function chTdSmashProp(b) {                // 보스에 깔린 사물 — 든 것 없이 부서진다 (수조는 좀비도 같이 · 회복 화학통은 그 자리에서 터진다)
    chTdBy = true; if (b.box) { const L = b.bxB && b.bxB.bxs, i = L ? L.indexOf(b) : -1; if (i >= 0) L.splice(i, 1); b.box = null; }
    if (b.glowS && b.prop !== 'hdrum') { scene.remove(b.glowS); if (b.arrS) scene.remove(b.arrS); b.glowS = b.arrS = null; }
    try { breakSafe(b); } finally { chTdBy = false; }
  }
  function chTdSmashChest(b) {               // 보스에 깔린 보물상자 — 아무것도 안 나온다
    b.dead = true; scene.remove(b.mesh); if (b.hpBar) scene.remove(b.hpBar); const i = bodies.indexOf(b); if (i >= 0) bodies.splice(i, 1);
    const L = b.B && b.B.bxs, j = L ? L.indexOf(b) : -1; if (j >= 0) L.splice(j, 1);
    for (const Q of chFurnSpaces) if (Q === b.B || Q.parent === b.B) Q.navDirty = true;
    debris(b.foot.x, b.foot.z, 20, CHEST_BITS, 0.42, 6.5); dust(b.foot.x, b.foot.z, 16, 1.4);
  }
  function chTdTouch(P, R, x, z, r) {        // 그 원이 보스 콜라이더에 닿았나
    const [lx, lz] = chTdW2L(P, x, z); for (const q of R) { const qx = Math.max(q[0] - q[2], Math.min(q[0] + q[2], lx)), qz = Math.max(q[1] - q[3], Math.min(q[1] + q[3], lz)); if (Math.hypot(lx - qx, lz - qz) < r) return true; } return false;
  }
  function chTdSmashAll(P) {                 // 닿은 사물 · 보물상자 · 책상 · 바리케이트는 다 박살난다
    const R = chTdRects(P), E = P.H * 1.45 + 2.4;
    for (let i = bodies.length - 1; i >= 0; i--) { const b = bodies[i]; if (!b || b.kind !== 'safe' || b.dead || b.tdLoot) continue;
      if (Math.abs(b.foot.x - P.x) > E || Math.abs(b.foot.z - P.z) > E || !chTdTouch(P, R, b.foot.x, b.foot.z, (b.r || 0.5) + 0.14)) continue;
      if (b.prop) chTdSmashProp(b); else chTdSmashChest(b); i = Math.min(i, bodies.length); }
    for (let si = chSlabs.length - 1; si >= 0; si--) { const t = chSlabs[si]; if (!t || t.obj.dead || Math.abs(t.x - P.x) > E + t.L || Math.abs(t.z - P.z) > E + t.L) continue;
      const n = Math.max(1, Math.round(t.L / t.W)), c = Math.cos(t.h), s = Math.sin(t.h); let hit = false;
      for (let i = 0; i < n && !hit; i++) { const o = (i - (n - 1) / 2) * t.L / n; hit = chTdTouch(P, R, t.x + c * o, t.z + s * o, t.W / 2 + 0.12); }
      if (hit) { chTdBy = true; try { breakObj(t.obj); } finally { chTdBy = false; } } }
    for (let ci = cars.length - 1; ci >= 0; ci--) { const car = cars[ci]; if (!car || !car.barr || !car.obj || car.obj.dead || Math.abs(car.x - P.x) > E + 2 || Math.abs(car.z - P.z) > E + 2) continue;
      const c = Math.cos(car.h), s = Math.sin(car.h); let hit = false; for (const o of [-0.62, 0, 0.62]) if (chTdTouch(P, R, car.x + c * o, car.z + s * o, 0.6)) { hit = true; break; }
      if (hit) { chTdBy = true; try { breakObj(car.obj); } finally { chTdBy = false; } } }
  }
  function chTdHurt(P, b, rate, weak) {      // 도트 한 번 (0.25초 몫) — 좀비는 초록 피 · 사람은 빨간 피 (사람은 체력 0까지 — 그 뒤는 덮칠 수 있다)
    const T = CH_TDB, dmg = rate * MY_DAMAGE * T.dotGap, near = Math.hypot(b.foot.x - me.foot.x, b.foot.z - me.foot.z) < 16;
    if (isZombie(b)) { if (!(b.hp > 0) || (b === me && chInvT > 0)) return; landHit(P.body, b, dmg); if (near) bloodBurst(b.foot.x, b.foot.z, weak ? 3 : 8, 1.5, weak ? 3.5 : 6.5, true); }
    else if (b.kind === 'citizen' && b.hp > 0) { b.hp = Math.max(0, b.hp - dmg * CH_SK); if (near) { if (b.robot) chSparks(b.foot.x, b.foot.z, weak ? 2 : 5, 0.6); else bloodBurst(b.foot.x, b.foot.z, weak ? 2 : 6, 1.5, 5.5); } }
  }
  function chTdBossCol() {                   // 걸음마다 (몸끼리 부딪힌 뒤 · 벽 부딪힘 앞) — 보스 네모 밖으로 밀어낸다 · 닿아 있으면 도트 · 달려들면 치인다
    const P = chTdB; if (!P || P.dead || !me) return; const T = CH_TDB, H = P.H, R = chTdRects(P), O = chTdO, dt = chDt;
    chTdPin(P);
    const sp = Math.hypot(P.vx, P.vz), fx = sp > 0.01 ? P.vx / sp : 0, fz = sp > 0.01 ? P.vz / sp : 0, S = P.saw, sawOn = S.ext > 0.6 && P.sw.some((q) => q.on);
    const cs = Math.cos(P.a), sn = Math.sin(P.a), E = H * (Math.abs(cs) + Math.abs(sn)) + 1.4;
    chTdWl.length = 0; for (const B of chBNear(P.x - E - 1, P.z - E - 1, P.x + E + 1, P.z + E + 1, chTdQ)) { if (B.type === 'hill' || !B.walls) continue; for (const w of B.walls) chTdWl.push(w); }
    P.car.vx = P.vx; P.car.vz = P.vz;
    if (S.ext > 0.5) {                       // 빨아들인다 — 가까울수록 세다 (벽 너머는 안 끌린다)
      const MO = []; for (const q of P.sw) if (q.on) { const [lx, lz] = chTdFaceP(q.face, P.mN, 0); MO.push(chTdL2W(P, lx, lz)); }
      if (MO.length) for (const z of bodies) { if (!isZombie(z) || z.fixed || !(z.hp > 0) || z.knockT > 0) continue; const dx = z.foot.x - P.x, dz = z.foot.z - P.z; if (Math.abs(dx) > E + T.suckR || Math.abs(dz) > E + T.suckR) continue;
        let bd = T.suckR, mx = 0, mz = 0; for (const m of MO) { const d = Math.hypot(m[0] - z.foot.x, m[1] - z.foot.z); if (d < bd) { bd = d; mx = m[0]; mz = m[1]; } }
        if (bd >= T.suckR || bd < 0.35 || blocked(z.foot.x, z.foot.z, mx, mz)) continue;
        const v = T.suckK * MY_SPEED * (1 - 0.75 * bd / T.suckR) * S.ext, st = Math.min(bd - 0.3, v * dt); z.foot.x += (mx - z.foot.x) / bd * st; z.foot.z += (mz - z.foot.z) / bd * st; z.tdSuck = clock; } }
    const DS = []; if (sawOn) for (const q of P.sw) if (q.on) { const [ax, az] = chTdFaceP(q.face, P.sN, -P.sT), [bx, bz] = chTdFaceP(q.face, P.sN, P.sT); DS.push(ax, az, bx, bz); }   // 그 면의 톱날 둘 사이 (흡입구 앞 전부) — 빨려 든 몸이 갈린다
    for (const b of bodies) {
      if (b.dead || b.fixed || b.sleep || b.kind === 'gone' || !(isZombie(b) || b.kind === 'citizen')) continue;
      const dx = b.foot.x - P.x, dz = b.foot.z - P.z; if (Math.abs(dx) > E || Math.abs(dz) > E) { b.tdSq = 0; continue; }
      const r = b.r || BODY; let lx = dx * cs + dz * sn, lz = -dx * sn + dz * cs, pen0 = 0, stuck = false, moved = false;
      for (let pass = 0; pass < 3; pass++) { if (!chTdOut(R, lx, lz, r, O)) break; if (!pass) pen0 = O.pen;
        let tx = lx + O.nx * O.pen, tz = lz + O.nz * O.pen, [wx, wz] = chTdL2W(P, tx, tz);
        if (!chTdClear(b.px, b.pz, wx, wz)) {   // 그쪽은 벽 — 그 네모의 다른 변으로 미끄러진다 (가까운 변부터)
          const q = R[O.i], C = [[q[0] - q[2] - r, lz], [q[0] + q[2] + r, lz], [lx, q[1] - q[3] - r], [lx, q[1] + q[3] + r]].sort((m, n) => Math.hypot(m[0] - lx, m[1] - lz) - Math.hypot(n[0] - lx, n[1] - lz)); let ok = false;
          for (const [ax, az] of C) { const [vx, vz] = chTdL2W(P, ax, az); if (!chTdClear(b.px, b.pz, vx, vz)) continue; const d = Math.hypot(ax - lx, az - lz), st = Math.min(d, 9 * dt + 0.02); tx = lx + (ax - lx) / d * st; tz = lz + (az - lz) / d * st; ok = true; break; }
          if (!ok) { stuck = true; break; } }
        lx = tx; lz = tz; moved = true; }
      if (moved) { const [wx, wz] = chTdL2W(P, lx, lz); b.foot.x = wx; b.foot.z = wz; }
      if (pen0 > 0.02 && sp > 0.6) { const u = dx * fx + dz * fz, v = dx * -fz + dz * fx; chCarHit(P.car, b, u, v, H, H, fx, fz, -fz, fx, sp); }   // 움직이는 보스에 닿았다 — 불도저처럼 친다
      const squeezed = stuck || pen0 > 0.3; b.tdSq = squeezed ? (b.tdSq || 0) + dt : 0;   // 빠질 데가 없이 깔렸다
      let rate = 0, weak = true;             // 도트 — 낀 몸 > 톱날 > 드릴
      if (P.rcLive > 1 && chTdOut(R, lx, lz, r + T.drillR, O, 1, P.rcLive)) rate = T.drillDot;
      if (DS.length) for (let i = 0; i < DS.length; i += 4) { const ex = DS[i + 2] - DS[i], ez = DS[i + 3] - DS[i + 1], f = Math.max(0, Math.min(1, ((lx - DS[i]) * ex + (lz - DS[i + 1]) * ez) / (ex * ex + ez * ez))); if (Math.hypot(lx - DS[i] - ex * f, lz - DS[i + 1] - ez * f) < P.sR + r * 0.55) { rate = T.sawDot; weak = false; break; } }
      if (b.tdSq > 0.25) { rate = Math.max(rate, T.crushDot); weak = false; }
      if (rate > 0) { b.tdAcc = (b.tdAcc || 0) + dt; if (b.tdAcc >= T.dotGap) { b.tdAcc -= T.dotGap; chTdHurt(P, b, rate, weak); } } else b.tdAcc = 0;
    }
    if (P.seal) { const Q = P.seal; for (const b of bodies) { if (b.fixed || b.sleep || !(isZombie(b) || b.kind === 'citizen')) continue; const r = b.r || BODY; if (b.pz < Q.z - 0.02 && b.foot.z > Q.z - r - 0.35 && b.foot.x > Q.x0 - 0.6 && b.foot.x < Q.x1 + 0.6) b.foot.z = Q.z - r - 0.35; } }   // 결전의 방 — 들어온 구멍으로는 못 나간다
  }
  // ── 보이기 · 그림 ──
  const CH_TD_SEE = [[0, 0], [0, -1], [1, 0], [0, 1], [-1, 0], [-1, -1], [1, -1], [1, 1], [-1, 1]];
  function chTdSee(eyes) {                   // 보스가 보이나 — 좀비 하나라도 인지거리 안에서 벽에 안 가리고 (몸 9곳 중 한 곳이라도)
    const P = chTdB; if (!P || P.dead) return; if (P.show || (P.mode === 'cage' && P.introDone)) { P.vis = true; return; }   // 격리 칸에 있는 동안은 (첫 연출로 한 번 본 뒤) 계속 보인다 — 벽을 치는 게 보여야 한다
    if ((P.seeN = (P.seeN || 0) + 1) % 2) return;
    const H = P.H - 0.25, c = Math.cos(P.a), s = Math.sin(P.a); let v = false;
    outer: for (const z of eyes) { const sn = z.sense || 0, dx = z.foot.x - P.x, dz = z.foot.z - P.z; if (Math.abs(dx) > sn + H * 1.5 || Math.abs(dz) > sn + H * 1.5) continue;
      for (const [lx, lz] of CH_TD_SEE) { const x = P.x + (lx * c - lz * s) * H, y = P.z + (lx * s + lz * c) * H; if (Math.hypot(x - z.foot.x, y - z.foot.z) <= sn && !blocked(z.foot.x, z.foot.z, x, y)) { v = true; break outer; } } }
    P.vis = v;
  }
  function chTdDraw() {                      // 그림 — 걸음과 따로 돈다 (멈춘 연출 중에도)
    const P = chTdB; if (!P || P.dead || !P.g) return; const now = performance.now() / 1000, k = P.k, S = P.saw, vis = !!(P.show || P.vis);
    P.g.visible = vis;
    if (!vis) { if (P.body.hpBar) P.body.hpBar.visible = false; for (const q of P.dr) if (q.c && q.c.hpBar) q.c.hpBar.visible = false; for (const q of P.sw) if (q.c && q.c.hpBar) q.c.hpBar.visible = false; return; }
    let oz = 0; if (P.introT) { const u = (performance.now() - P.introT) / 1000; for (const t0 of [0.3, 0.85]) { const q = u - t0; if (q > 0 && q < 0.4) oz += q < 0.28 ? 0.55 * (q / 0.28) * (2 - q / 0.28) : 0.55 * (1 - Math.pow((q - 0.28) / 0.12, 2)); } }   // 연출 — 벽을 두 번 들이받는다 (그림만)
    P.g.position.set(P.x, 0.03, P.z + oz); P.g.rotation.y = -P.a;
    const f = Math.floor(now * 16) & 1; for (const q of P.dr) { if (!q.on) continue; const t = P.art.drT[q.ph > 0.5 ? 1 - f : f], m = q.m.material; if (m.map !== t) m.map = t; }   // 드릴은 늘 돈다
    for (const q of P.sw) { if (!q.on) continue; q.g.position.z = (-70 + 27 * (1 - S.ext)) * k; q.ds[0].rotation.y = S.spin; q.ds[1].rotation.y = -S.spin; q.mo.visible = S.ext > 0.3; }
    const on = S.ext > 0.5 && P.sw.some((q) => q.on);
    for (let i = 0; i < 2; i++) { const m = P.art.rings[i]; m.visible = on; if (!on) continue; const u = (now * 0.7 + i * 0.5) % 1; m.scale.setScalar(1.05 - 0.5 * u); m.material.opacity = Math.sin(Math.PI * u) * 0.6 * S.ext; m.rotation.y = now * 0.4 * (i ? -1 : 1); }   // 빨아들이는 바람 — 고리가 안으로 줄어든다
    const aim = !!(P.dash && (P.dash.ph === 'aim' || P.dash.ph === 'back')), g = P.art.glow; g.material.opacity = (aim ? 0.75 : 0.5) + 0.25 * Math.sin(now * (aim ? 22 : 5)); g.scale.setScalar(aim ? 1.3 : 1);   // 핵 — 돌진을 겨눌 때는 빠르게 번쩍
    const zap = P.body.stunT > 0 && P.body.hp > 0, tint = zap && Math.floor(now * 14) % 2 === 0;   // 감전 — 푸르게 깜빡
    if (zap || P.zapOn) { P.zapOn = zap; P.g.traverse((m) => { if (m.isMesh && m.material && m.material.color && m !== g) m.material.color.setHex(tint ? 0x7fc8ff : 0xffffff); }); }
  }
  // ── 죽음 — 부품은 따로 터지고, 본체가 터지면 남은 부품도 같이 · 미션 완료 ──
  function chTdDie(c) {                      // chRobotDie 맨 앞에서
    const P = chTdB; if (!P) return;
    if (c.tdP) { const q = c.tdP; c.tcGd = null; if (!q.on) return; q.on = false;
      if (q.t === 'dr') { q.m.material.map = P.art.drB; q.m.material.needsUpdate = true; } else { q.g.visible = false; q.mo.visible = false; }
      debris(c.foot.x, c.foot.z, 10, [0x8d96a0, 0x4a525c, 0xe6eaee], 0.3, 6.5); return; }
    if (!c.tdB || P.dying) return; P.dying = true; P.vx = P.vz = 0; P.ram = null; P.dash = null; P.burst = 0;
    for (const q of P.dr.concat(P.sw)) { const pc = q.c; if (!q.on || !pc || pc.kind === 'gone') continue; if (!bodies.includes(pc)) bodies.push(pc); pc.hp = 0; }   // 남은 부품도 같이 터진다 (다음 걸음에)
    for (const m of P.art.rings) m.visible = false;
    for (let i = 0; i < 6; i++) boom(P.x + rand(-P.H, P.H) * 0.8, P.z + rand(-P.H, P.H) * 0.8);
    debris(P.x, P.z, 40, [0x505a64, 0x6d7884, 0xe0a12a, 0x2b3036, 0xff3b2f], 0.6, 10); chShake('b', P.x, P.z);
    if (!chSf.won && !chRunOver) chSf.won = true;   // 미션 완료 = 보스 파괴
  }
  // ── 시작 연출 — 카메라가 괴물에게 갔다가 '도망쳐!' → 돌아와서 시작 ──
  function chTdFogOpen(P) {                  // 격리 칸을 밝힌다 (안개 · 지붕)
    const F = chFog, U = P.U, C = P.cageC; if (C) for (const B of C.B) { B.open = true; if (B.roof) B.roof.visible = false; }
    if (!F) return; const x0 = P.x - U / 2 - 0.3, x1 = P.x + U / 2 + 0.3, z0 = P.z - U / 2 - 0.3, z1 = P.z + U / 2 + 0.3;
    const i0 = Math.max(0, Math.floor((x0 - F.x0) / F.cs)), i1 = Math.min(F.w - 1, Math.floor((x1 - F.x0) / F.cs)), j0 = Math.max(0, Math.floor((F.zt - z1) / F.cs)), j1 = Math.min(F.h - 1, Math.floor((F.zt - z0) / F.cs));
    for (let j = j0; j <= j1; j++) for (let i = i0; i <= i1; i++) { const q = j * F.w + i; F.seen[q] = 1; F.data[q * 4 + 3] = 0; } F.tex.needsUpdate = true;
  }
  function chTdIntro() {                     // 목표 창이 닫힌 뒤 — 시작했으면 true (끝나면 알아서 게임을 푼다)
    const P = chTdB; if (!P || P.dead || P.introDone || !me) return false; P.introDone = true;
    tutOpen = true; paused = true; stopInput(); P.show = true; P.vis = true; chTdFogOpen(P); visDirty = true;
    const end = () => { P.show = false; P.introT = 0; tutOpen = false; paused = false; last = 0; };
    const [sx, sy] = viewCenter(), to = centerOn(P.x, 0, P.z, sx, sy);
    panCam(to.x, to.z, () => {
      const el = document.createElement('div'); el.id = 'tdRun'; el.textContent = '도망쳐!';
      el.style.cssText = 'position:absolute;left:0;right:0;top:24%;text-align:center;font:900 58px/1 system-ui,sans-serif;color:#ff3b2f;-webkit-text-stroke:2px #1a0605;text-shadow:0 4px 0 #1a0605,0 0 22px rgba(255,59,47,.75);letter-spacing:3px;z-index:40;pointer-events:none;transform:scale(0.2);opacity:0;transition:transform .2s cubic-bezier(.2,1.7,.4,1),opacity .12s;';
      stage.appendChild(el); requestAnimationFrame(() => { el.style.transform = 'scale(1)'; el.style.opacity = '1'; });
      P.introT = performance.now();
      panCam(to.x, to.z, () => { el.style.opacity = '0'; setTimeout(() => el.remove(), 200); panCam(0, 0, end, 0.55, true); }, 1.45);   // 그 자리에서 잠깐 (그림은 계속 돈다)
    }, 0.75, true);
    return true;
  }
  // ── 걸음 ──
  function chTdTick(dt) {                    // 판 시계에서 (몸들이 움직이기 전)
    const P = chTdB; if (!P || P.dead || P.dying || !P.body || P.body.kind === 'gone' || !(P.body.hp > 0)) return;
    P.t += dt; const stun = P.body.stunT > 0, idle = chRunOver || chSf.won || !me || !isZombie(me);
    if (stun || idle) { P.vx = P.vz = 0; P.car.tkPh = ''; if (stun && (P.zapT = (P.zapT || 0) - dt) <= 0) { P.zapT = 0.22; if (P.vis) chSparks(P.x + rand(-P.H, P.H), P.z + rand(-P.H, P.H), 5, 0.8); } }
    else if (P.mode === 'arena') chTdArena(P, dt); else chTdChase(P, dt);
    chTdSaw(P, dt, stun || idle);
    P.car.vx = P.vx; P.car.vz = P.vz;
    chTdPin(P); chTdMark(P); chTdSmashAll(P);
  }
