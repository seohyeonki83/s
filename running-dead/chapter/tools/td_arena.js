  // ── c1635: 타입 D 결전의 방 (시안) — 6×6칸. 갈래마다 하나씩 있고 서로 겹친다 → 처음엔 전부 꺼 두고, 입구 문이 부서진 방 하나만 켠다 (나머지 입구는 부술 수 없는 벽) ──
  function chTdArTick() { if (chTdArOn >= 0 || !CH_MAP.tdAr) return;
    for (const A of CH_MAP.tdAr) {
      if (A.o === undefined) { const B = buildings.find((q) => q.type === 'labc' && Math.abs((q.x0 + q.x1) / 2 - A.lk[0]) < 0.01 && Math.abs((q.z0 + q.z1) / 2 - A.lk[1]) < 0.01), L = B && B.locks.find((q) => q.side === 'n'); A.o = (L && L.obj) || null; }
      if (A.o && A.o.dead) { chTdArGo(A); return; } } }
  function chTdArGo(A) { chTdArOn = A.id;
    for (const B of chTdArB) { if (B.tdAr !== A.id) continue; buildings.push(B); walls.push(...B.walls); for (const sg of B.walls) if (sg.m) sg.m.visible = true; for (const D of B.doors) { if (D.gm) D.gm.visible = true; if (D.see && !seeDoors.includes(D)) seeDoors.push(D); } rebuildSight(B); }
    chBG = null; for (const m of chTdArF[A.id] || []) m.visible = true;
    for (const Q of CH_MAP.tdAr) if (Q !== A && Q.o && !Q.o.dead) { Q.o.off = true; for (const m of (Q.o.L && Q.o.L.arw) || []) m.visible = false; }   // 다른 결전의 방 입구 = 그냥 벽 (화살표도 지운다)
    chTdArFurn(A); }
  const CH_TDAR_PROP = [   // 기물 (방 안 비율 x0 z0 x1 z1 · 위 = 북쪽) — 부서지지 않는다
    ['bench', 0.025, 0.02, 0.28, 0.075], ['bench', 0.72, 0.02, 0.975, 0.075], ['con', 0.38, 0.017, 0.48, 0.068], ['con', 0.515, 0.017, 0.615, 0.068],
    ['conv', 0.006, 0.245, 0.052, 0.345], ['conv', 0.948, 0.245, 0.994, 0.345],
    ['tank', 0.018, 0.458, 0.102, 0.542], ['tank', 0.018, 0.558, 0.102, 0.642], ['tank', 0.898, 0.458, 0.982, 0.542], ['tank', 0.898, 0.558, 0.982, 0.642],
    ['pipe', 0, 0.76, 0.13, 0.775], ['pipe', 0.115, 0.775, 0.13, 0.935], ['pipe', 0, 0.935, 0.13, 0.95], ['pipe', 0.87, 0.76, 1, 0.775], ['pipe', 0.87, 0.775, 0.885, 0.935], ['pipe', 0.87, 0.935, 1, 0.95]];
  const CH_TDAR_BOX = { L: [0.165, 0.12], M: [0.105, 0.105], S: [0.09, 0.08] };   // 철박스 크기 3종
  const CH_TDAR_RING = 0.254;   // 바닥 경고선 (보스 시작 자리) 반지름 — 방 한 변 비율
  const chTdBoxHp = () => { const o = chWallObjs.find((q) => q.B && q.B.type === 'lab'); return 5 * (o ? o.maxHp : MY_DAMAGE * 3.5 * chObjK() * CH_WALL_T.house * 0.75 * 1.2 * 1.25); };   // 칸막이 한 토막 체력의 5배 (칸막이가 없는 판이면 같은 식으로)
  function chTdArBld(A, x, z) { return buildings.find((B) => B.tdAr === A.id && x >= B.x0 && x <= B.x1 && z >= B.z0 && z <= B.z1); }
  function chTdArRect(A, x0, z0, x1, z1) {   // 네모 콜라이더 — 네 변을 벽으로 (그 자리 칸 건물 벽에도 넣어서 부딪힘이 바로 먹게)
    const segs = [[x0, z0, x1, z0], [x1, z0, x1, z1], [x0, z1, x1, z1], [x0, z0, x0, z1]], B = chTdArBld(A, (x0 + x1) / 2, (z0 + z1) / 2);
    for (const q of segs) { q.noBrk = true; walls.push(q); if (B) B.walls.push(q); } return { segs, B }; }
  function chTdArUnrect(R) { for (const q of R.segs) { let j = walls.indexOf(q); if (j >= 0) walls.splice(j, 1); if (R.B) { j = R.B.walls.indexOf(q); if (j >= 0) R.B.walls.splice(j, 1); } } chBG = null; }
  function chTdArFurn(A) {
    const W = A.x1 - A.x0, X = (f) => A.x0 + f * W, Z = (f) => A.z0 + f * W, PX = 1024, k = PX / W;
    const tex = chTexOf(PX, PX, (g) => {   // 바닥 위 그림 한 장 — 경고선 · 기물
      const p = (f) => f * PX;
      g.save(); g.setLineDash([p(0.035), p(0.025)]); g.lineWidth = p(0.012); g.strokeStyle = 'rgba(224,170,60,0.75)'; g.beginPath(); g.arc(p(0.5), p(0.5), p(CH_TDAR_RING), 0, Math.PI * 2); g.stroke(); g.restore();
      for (const [t, a, b, c, d] of CH_TDAR_PROP) { const x = p(a), y = p(b), w = p(c - a), h = p(d - b);
        if (t === 'bench') { g.fillStyle = '#e9edf1'; g.strokeStyle = '#2a2e35'; g.lineWidth = 4; g.fillRect(x, y, w, h); g.strokeRect(x, y, w, h); const C = ['#7fe3ff', '#a6f07a', '#ff9be0', '#7fe3ff', '#a6f07a']; C.forEach((col, i) => { g.fillStyle = col; g.beginPath(); g.arc(x + w * (0.1 + i * 0.2), y + h / 2, h * 0.24, 0, 7); g.fill(); g.stroke(); }); }
        else if (t === 'con' || t === 'conv') { g.fillStyle = '#3a414b'; g.strokeStyle = '#1d2026'; g.lineWidth = 4; g.fillRect(x, y, w, h); g.strokeRect(x, y, w, h); g.fillStyle = '#1e6b86';
          if (t === 'con') { g.fillRect(x + w * 0.1, y + h * 0.2, w * 0.55, h * 0.6); g.fillStyle = '#ff4a3a'; g.beginPath(); g.arc(x + w * 0.8, y + h * 0.33, h * 0.1, 0, 7); g.fill(); g.fillStyle = '#7dff8a'; g.beginPath(); g.arc(x + w * 0.8, y + h * 0.67, h * 0.1, 0, 7); g.fill(); }
          else { g.fillRect(x + w * 0.18, y + h * 0.1, w * 0.64, h * 0.6); g.fillStyle = '#7dff8a'; g.beginPath(); g.arc(x + w * 0.33, y + h * 0.85, w * 0.1, 0, 7); g.fill(); g.fillStyle = '#ff4a3a'; g.beginPath(); g.arc(x + w * 0.67, y + h * 0.85, w * 0.1, 0, 7); g.fill(); } }
        else if (t === 'tank') { const r = w / 2; g.fillStyle = '#4fbf86'; g.strokeStyle = '#1f3d2c'; g.lineWidth = 4; g.beginPath(); g.arc(x + r, y + r, r, 0, 7); g.fill(); g.stroke(); g.fillStyle = '#8ff0bf'; g.beginPath(); g.arc(x + r, y + r, r * 0.75, 0, 7); g.fill(); g.fillStyle = 'rgba(255,255,255,0.85)'; g.beginPath(); g.arc(x + r * 0.7, y + r * 0.7, r * 0.16, 0, 7); g.fill(); }
        else if (t === 'pipe') { g.fillStyle = '#8f96a0'; g.fillRect(x, y, w, h); } }
      for (const sx of [0.123, 0.877]) { g.fillStyle = '#e0a030'; g.strokeStyle = '#3a2a10'; g.lineWidth = 3; g.beginPath(); g.arc(p(sx), p(0.855), p(0.016), 0, 7); g.fill(); g.stroke(); }   // 밸브
    });
    const ov = new THREE.Mesh(new THREE.PlaneGeometry(W, W).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ map: tex, transparent: true, depthTest: false, depthWrite: false })); ov.position.set((A.x0 + A.x1) / 2, 0.022, (A.z0 + A.z1) / 2); ov.renderOrder = -0.59; scene.add(ov); A.ov = ov;
    for (const [, a, b, c, d] of CH_TDAR_PROP) chTdArRect(A, X(a), Z(b), X(c), Z(d));
    // 철박스 5개 — 크기 3종 · 자리 랜덤 (가운데 경고선 안 · 기물 · 입구 앞은 피한다). 안에 든 것은 시안 그대로 다섯 가지
    const fx = (A.lk[0] - A.x0) / W, used = CH_TDAR_PROP.map(([, a, b, c, d]) => [a, b, c, d]), out = [], loot = ['enh', 'wpn', 'wup', 'gear', 'none'].sort(() => Math.random() - 0.5), KS = Object.keys(CH_TDAR_BOX);
    const hit = (r, m) => used.concat(out.map((o) => o.r)).some((q) => r[0] < q[2] + m && r[2] > q[0] - m && r[1] < q[3] + m && r[3] > q[1] - m);
    for (const lt of loot) { for (let t = 0; t < 400; t++) { const [w, d] = CH_TDAR_BOX[KS[Math.floor(Math.random() * KS.length)]], cx = 0.12 + Math.random() * 0.76, cz = 0.12 + Math.random() * 0.7, r = [cx - w / 2, cz - d / 2, cx + w / 2, cz + d / 2];
        if (Math.hypot(cx - 0.5, cz - 0.5) < CH_TDAR_RING * 0.75 + Math.max(w, d) / 2) continue; if (cz + d / 2 > 0.8 && Math.abs(cx - fx) < 0.16 + w / 2) continue; if (hit(r, 0.05)) continue;
        const B = chTdArBld(A, X(cx), Z(cz)); if (!B || B.safe) continue; out.push({ r, B, lt, w, d, cx, cz }); break; } }
    for (const o of out) { const B = o.B, x = X(o.cx), z = Z(o.cz), w = o.w * W, d = o.d * W;
      addSafe(B); const b = B.safe; b.foot.set(x, 0, z); b.px = x; b.pz = z; b.space = B; b.B = B; b.room = null; b.r = Math.min(w, d) / 2; b.hp = b.maxHp = chTdBoxHp(); b.loot = o.lt; b.dud = o.lt === 'none'; b.tdLoot = o.lt; b.tdW = w; b.tdD = d;
      b.mesh.geometry = new THREE.PlaneGeometry(0.001, 0.001);
      const bt = chTexOf(Math.round(w * k), Math.round(d * k), (g, cw, ch) => { const e = Math.min(cw, ch) * 0.07; g.fillStyle = '#2c3138'; g.fillRect(0, 0, cw, ch); g.fillStyle = '#7f8893'; g.fillRect(e, e, cw - 2 * e, ch - 2 * e); g.strokeStyle = '#4b535d'; g.lineWidth = e * 0.9; g.beginPath(); g.moveTo(e * 1.5, e * 1.5); g.lineTo(cw - e * 1.5, ch - e * 1.5); g.moveTo(cw - e * 1.5, e * 1.5); g.lineTo(e * 1.5, ch - e * 1.5); g.stroke(); g.fillStyle = '#2c3138'; for (const [px, py] of [[2, 2], [cw - 2, 2], [2, ch - 2], [cw - 2, ch - 2]]) { g.beginPath(); g.arc(px + (px < cw / 2 ? 1 : -1) * e, py + (py < ch / 2 ? 1 : -1) * e, e * 0.45, 0, 7); g.fill(); } });
      b.tdM = new THREE.Mesh(new THREE.PlaneGeometry(w, d).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ map: bt, transparent: true, depthTest: false, depthWrite: false })); b.tdM.position.set(x, 0.025, z); b.tdM.renderOrder = -0.585; scene.add(b.tdM);
      b.tdR = chTdArRect(A, x - w / 2, z - d / 2, x + w / 2, z + d / 2); }
    A.boxes = out.length; }
  function chTdArLoot(b) {   // 철박스가 부서졌다 — 든 것이 나온다 (빈 박스 = 연기만)
    if (b.tdM) { scene.remove(b.tdM); b.tdM = null; } if (b.tdR) { chTdArUnrect(b.tdR); b.tdR = null; }
    const x = b.foot.x, z = b.foot.z, sp = b.space, pick = (P) => P.length ? P[Math.floor(Math.random() * P.length)] : null;
    if (b.tdLoot === 'none') { dust(x, z, 16, 1.4); for (let i = 0; i < 8; i++) { const a = Math.random() * 6.28; puff(x, 0.8, z, 0x6a6a6a, 0.8, rand(2, 3), rand(1.2, 2), Math.cos(a) * 0.6, rand(0.6, 1.2), Math.sin(a) * 0.6, 0.6, rand(0, 0.3)); } return; }
    dust(x, z, 16, 1.4);
    if (b.tdLoot === 'enh') { chEnhDrop(pick(CH_ENH_K), 5 + Math.floor(Math.random() * 4), x, z, sp, 1.6, 3.4); return; }   // 강화제 — 수송차와 같은 5~8개
    const own = CH_WPN5.filter((k) => items.some((it) => it.kind === k) && !chFull(k)), wpn = CH_WPN5.filter((k) => !chFull(k)), gear = CH_ITEMS.filter((k) => !CH_WPN5.includes(k) && !chFull(k));
    const k = b.tdLoot === 'wup' ? pick(own) || pick(wpn) : b.tdLoot === 'wpn' ? pick(wpn.filter((q) => !chCopies(q))) || pick(wpn) : pick(gear.filter((q) => !chCopies(q))) || pick(gear);
    if (k) dropPickup(k, x, z, sp); else if (Math.random() < 0.5) chHeartDrop(x, z, sp); else chGeneDrop(x, z, sp); }
  function chTdBoxGap(b, z) { const u = Math.abs(z.foot.x - b.foot.x) - b.tdW / 2, v = Math.abs(z.foot.z - b.foot.z) - b.tdD / 2; return Math.hypot(Math.max(u, 0), Math.max(v, 0)); }   /* c1636: 철박스 겉면까지 (네모) */
  function chTdBoxLim(z, b) { if (z === me) return chReach(z) * 0.7; return b.meT !== undefined && clock - b.meT < 1.5 && clock >= b.meT ? 4 * MELEE : clock - chWallAny < 1.5 && clock >= chWallAny ? chReach(z) : chRealSlow(z) ? chReach(z) : -1; }   /* c1636: 벽 치는 거리 규칙 그대로 (chWallLim) — 나 = 손 닿는 거리의 70% · 동료 = 내가 이 박스를 치는 중이면 근접 4배, 내가 벽을 치는 중이거나 거의 멈춰 있으면 손 닿는 거리, 아니면 안 친다 */
