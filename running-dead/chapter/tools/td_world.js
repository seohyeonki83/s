  // ════════════════════════════════════════════════════════════════════════════════════════════
  // c1641: 타입 D 내용물 — 방마다 테마 (시민 방 · 전투 방 · 실험실 · 창고 · 빈 방) · 복도 구간 (바리케이트 줄 · 경찰 조 · 책상 더미 · 잡동사니)
  //        수조 (덩치 · 히드라) · 보물상자 · 강화제 박스 · 회복 화학통 · 결전의 방 (알몸 무기/장비 · 시민)
  //   칸 지도는 생성기가 넘긴다 (CH_MAP.tdG) — 어느 길이든 줄(BANDS)마다 방을 하나씩 지나므로, 수조 · 회복 화학통은 줄 단위 확률로 나눈다
  // ════════════════════════════════════════════════════════════════════════════════════════════
  const CH_TDC = {
    vatP: [0.8, 0.65, 0.15],                  // 수조가 놓이는 줄 셋의 확률 — 길 하나에 보통 1~2마리 · 운 좋으면 3 · 나쁘면 0
    healP: [1, 0.6],                         // 회복 화학통이 놓이는 줄 둘의 확률 — 길 하나에 1~2번
    healK: 0.2, healR: 7,                    // 화학통: 반지름 안 좀비 전부 (나 포함) 제 최대 체력의 20%
    chest: [[1, 0.5], [2, 0], [2, 0.5]],     // 방 칸 수(1 · 2 · 3)별 보물상자 = 기본 + 확률로 하나 더 → 길 하나 (방 5~7개)에 10개쯤
    cpGap: 8, sqGap: 6, postGap: 5, deskGap: 3,   // 바리케이트 구간 · 막고 선 병력 · 경찰 조 · 책상 더미끼리 떨어지는 칸 수
    sqP: 0.5, postP: 0.35, deskP: 0.3, junkP: 0.3, strayP: 0.3,   // 복도 칸 꾸밈 확률
    arenaItems: 5, arenaCit: 15,             // 결전의 방 — 알몸 무기/장비 5 · 시민 15 (하양 · 노랑 반반)
  };
  const CH_TDC_THEME = [                     // 줄 진행도별 방 테마 (무게) — 앞은 시민 위주, 뒤로 갈수록 전투
    { cit: 1 }, { store: 2, lab: 2, fight: 2 }, { fight: 3, cit: 1, empty: 1 }, { cit: 2, store: 2, lab: 1, empty: 1 }, { fight: 3, lab: 1, store: 1 }, { fight: 3, cit: 1 }];
  const CH_TDC_ROST = {                      // 방 테마별 인원 — n = 칸 수 · t = 진행도 0~1 (뒤로 갈수록 세다)
    cit: (n, t) => ({ '': 2 * n + 3, guard: t < 0.25 ? 1 : n + 1 }),                                   // 시민이 많은 방 — 하양 위주 (무리를 불리는 곳)
    fight: (n, t) => ({ attacker: 1 + Math.ceil(n / 2), vig: Math.round(t * n / 2), police: 2, soldier: t > 0.7 ? 1 : 0, '': Math.floor(Math.random() * 2) }),   // 전투가 벌어지는 방
    lab: (n, t) => ({ '': n + 1, guard: 1, police: t > 0.2 && Math.random() < 0.3 ? 2 : 0 }),
    store: (n, t) => ({ guard: n > 1 ? 2 : 1, attacker: t > 0.3 ? 1 : 0, police: t > 0.2 && Math.random() < 0.25 ? 2 : 0 }),
    empty: (n, t) => ({ '': Math.floor(Math.random() * 3) }),
  };
  const CH_TDC_WALL = {                      // 테마별 벽에 붙는 사물 · 바닥에 흩는 사물
    lab: [['vat', 'wcab', 'scope', 'tubes', 'jarEye', 'jarHand', 'jarBrain', 'monitor', 'server', 'cage'], ['iv', 'biodrum', 'gcyl']],
    cit: [['wcab', 'locker', 'cabinet', 'monitor', 'server', 'locker'], ['chair', 'chair', 'biodrum']],
    store: [['locker', 'cabinet', 'server', 'crate', 'gcyl', 'cage'], ['crate', 'crate', 'drum', 'biodrum', 'gcyl']],
    fight: [['wcab', 'locker', 'monitor', 'cabinet'], ['crate', 'drum', 'biodrum']],
    empty: [['wcab', 'locker', 'cabinet'], ['crate', 'chair']],
  };
  let chTdW = null;                          // 이번 판 — 칸 · 방 · 복도 구간
  const chTdOcc = [];                        // 한 구역을 채우는 동안 차지한 자리 [x, z, r]
  const chTdPick = (a) => a[Math.floor(Math.random() * a.length)];
  const chTdShuf = (a) => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)), q = a[i]; a[i] = a[j]; a[j] = q; } return a; };
  const chTdFree = (x, z, r, pad = 0.12) => { for (const o of chTdOcc) if (Math.hypot(o[0] - x, o[1] - z) < o[2] + r + pad) return false; return true; };
  function chTdGridInit() {
    const G = CH_MAP.tdG, U = G.U, cells = new Map(), rooms = new Map(), key = (x, y) => x + ',' + y;
    for (const q of G.cells) cells.set(q.k, { k: q.k, x: q.c[0], y: q.c[1], t: q.t, g: q.g, col: q.col, B: [], wx: (q.c[0] + 0.5) * U, wz: -(q.c[1] + 0.5) * U, nb: [], d0: -1, ar: -1 });
    for (const [k, L] of G.adj) for (const k2 of L) { const a = cells.get(k), b = cells.get(k2); if (!a || !b) continue; if (!a.nb.includes(b)) a.nb.push(b); if (!b.nb.includes(a)) b.nb.push(a); }
    for (const R of G.rooms) rooms.set(R.g, { g: R.g, kind: R.kind, ar: R.ar, DR: R.DR, cells: R.kind === 'battle' ? [] : R.cells.map((c) => cells.get(key(c[0], c[1]))).filter(Boolean), q: null });
    for (const Q of G.rq) { const R = rooms.get('q' + Q.id); if (R) R.q = Q; }
    for (const B of buildings) { if (!CH_TUTT.has(B.type)) continue; const c = cells.get(key(Math.floor((B.x0 + B.x1) / 2 / U), Math.floor(-(B.z0 + B.z1) / 2 / U))); if (c) { c.B.push(B); B.tdC = c; } }
    const S = [...cells.values()].find((c) => c.t === 'start'); S.d0 = 0; const q = [S]; while (q.length) { const u = q.shift(); for (const v of u.nb) if (v.d0 < 0) { v.d0 = u.d0 + 1; q.push(v); } }
    let dMax = 1; for (const c of cells.values()) if (c.d0 > dMax) dMax = c.d0;
    { for (const c of cells.values()) c.rp = 1e9; S.rp = 0; const dq = [S];   // 그 칸에 닿기까지 지나야 하는 방 수 (가장 적게 지나는 길) — 첫 방을 지나기 전에는 무장 병력을 안 둔다
      while (dq.length) { const u = dq.shift(); for (const v of u.nb) { const R = v.g && v.g !== u.g ? rooms.get(v.g) : null, w = R && R.kind === 'room' ? 1 : 0; if (u.rp + w < v.rp) { v.rp = u.rp + w; if (w) dq.push(v); else dq.unshift(v); } } } }
    chTdW = { U, cells, rooms, start: S, feat: new Map(), dMax, key };
  }
  function chTdPlan() {                      // 어디에 무엇을 — 방 테마 · 수조 · 회복 화학통 · 복도 구간
    const W = chTdW, BD = CH_MAP.tdG.bands, NB = BD.length, bandOf = (y) => BD.findIndex(([a, b]) => y >= a && y <= b);
    const RS = [...W.rooms.values()].filter((R) => R.kind === 'room' && R.cells.length);
    for (const R of RS) { R.n = R.cells.length; R.band = bandOf(R.cells[0].y); R.col = R.q ? R.q.col : -1; R.P = R.cells.flatMap((c) => c.B); R.vat = null; R.heal = false; R.tier = NB > 1 ? R.band / (NB - 1) : 0; }
    const order = chTdShuf([...BD.keys()].filter((b) => b >= 1 || NB < 4)), hl = chTdShuf(order.filter((b) => b >= 1));   // 수조 · 회복 화학통은 첫 줄 말고 (첫 줄 = 무리를 모으는 시민 방 · 아직 안 다쳤다)
    const vatP = new Map(CH_TDC.vatP.map((p, i) => [order[i], p])), healP = new Map(CH_TDC.healP.map((p, i) => [hl[i], p]));
    for (const R of RS) { if (Math.random() < (vatP.get(R.band) || 0)) R.vat = Math.random() < 0.5 ? 'avat' : 'hvat'; if (Math.random() < (healP.get(R.band) || 0)) R.heal = true; }
    for (const [b, p] of healP) { if (b === undefined) continue; const cs = [...W.cells.values()].filter((c) => c.t === 'c' && c.col !== undefined && bandOf(c.y) === b), cols = new Set(cs.map((c) => c.col));   // 그 줄에 방이 없는 갈래 — 복도 칸에 대신 놓는다
      for (const col of cols) { if (RS.some((R) => R.band === b && R.col === col)) continue; if (Math.random() >= p) continue; const L = cs.filter((c) => c.col === col).sort((a, c2) => a.y - c2.y); L[L.length >> 1].heal = true; } }
    const lastT = new Map();
    for (const R of RS.slice().sort((a, b) => a.band - b.band)) {
      const T = CH_TDC_THEME[NB > 1 ? Math.round(R.band / (NB - 1) * (CH_TDC_THEME.length - 1)) : 0], prev = lastT.get(R.col), ks = Object.keys(T), pool = [];
      for (const k of ks) if (k !== prev || ks.length === 1) for (let i = 0; i < T[k]; i++) pool.push(k);
      R.theme = R.vat ? 'lab' : chTdPick(pool); lastT.set(R.col, R.theme);
      R.dense = R.theme === 'empty' ? 0.35 : chTdPick([0.55, 0.55, 1, 1, 1, 1.5, 1.5]);   // 빽빽한 방 · 보통 · 듬성듬성
    }
    // 복도 구간 — 바리케이트 줄 (곧은 복도 · 서로 멀리) → 경찰 조 → 책상 더미 → 잡동사니 · 떠도는 시민
    const feat = W.feat, cor = [...W.cells.values()].filter((c) => (c.t === 'c' || c.t === 'b' || c.t === 'r') && c.B.length === 1);
    const axis = (c) => { if (c.nb.length !== 2) return null; const [a, b] = c.nb; return a.x === c.x && b.x === c.x ? 'v' : a.y === c.y && b.y === c.y ? 'h' : null; };
    const near = (c, kinds, n) => { const seen = new Set([c]); let fr = [c]; for (let d = 0; d < n; d++) { const nx = []; for (const u of fr) for (const v of u.nb) if (!seen.has(v)) { seen.add(v); if (kinds.includes(feat.get(v))) return true; nx.push(v); } fr = nx; } return false; };
    const edge = (c) => c.d0 < 3 || c.nb.some((v) => v.t === 'boss' || v.t === 'start');   // 시작 방 앞 · 결전의 방 입구 앞은 비운다
    const early = (c) => !(c.rp >= 1);       // 아직 방을 하나도 안 지났다 (무리가 없다) — 막고 선 병력을 안 둔다
    for (const c of chTdShuf(cor.slice())) { const ax = axis(c); if (!ax || edge(c) || early(c) || c.heal || c.B[0].locks.length || near(c, ['cp'], CH_TDC.cpGap)) continue; feat.set(c, 'cp'); c.ax = ax; }
    for (const c of chTdShuf(cor.slice())) { const ax = axis(c); if (feat.has(c) || !ax || edge(c) || early(c) || c.heal || Math.random() >= CH_TDC.sqP || near(c, ['sq'], CH_TDC.sqGap) || near(c, ['cp'], 3)) continue; feat.set(c, 'sq'); c.ax = ax; }   // 바리케이트 없이 길을 막고 선 병력
    for (const c of chTdShuf(cor.slice())) { if (feat.has(c) || edge(c) || early(c) || c.heal || Math.random() >= CH_TDC.postP || near(c, ['post'], CH_TDC.postGap) || near(c, ['cp', 'sq'], 2)) continue; feat.set(c, 'post'); c.ax = axis(c); }
    for (const c of chTdShuf(cor.slice())) { const ax = axis(c); if (feat.has(c) || !ax || edge(c) || c.heal || c.B[0].locks.length || Math.random() >= CH_TDC.deskP || near(c, ['desk'], CH_TDC.deskGap)) continue; feat.set(c, 'desk'); c.ax = ax; }
    for (const c of cor) { if (feat.has(c) || c.d0 < 2) continue; const r = Math.random(); if (r < CH_TDC.junkP) feat.set(c, 'junk'); else if (r < CH_TDC.junkP + CH_TDC.strayP && !edge(c)) feat.set(c, 'stray'); }
    for (const c of cor) if (c.heal && !feat.has(c)) feat.set(c, 'heal');
    W.RS = RS;
  }
  // ── 놓기 도구 — 한 조각(건물 칸 조각) 안에서, 이미 놓인 것과 문 앞을 피해서 ──
  function chTdDoorKeep(P) {                 // 문 앞 (좁은 문만) 양쪽 1칸은 비운다
    for (const B of P) for (const D of B.doors.concat(B.locks)) { const len = D.nx ? B.z1 - B.z0 : B.x1 - B.x0; if (D.w !== undefined && D.w > len - 0.6) continue; for (const s of [-1, 1]) chTdOcc.push([D.cx + D.nx * s * 0.95, D.cz + D.nz * s * 0.95, 1.2]); }
  }
  function chTdPut(B, type, x, z, k = 1) {   // 사물 하나 — 자리가 안 되면 null
    const P = CH_PROP[type], r = P.r * k; if (x < B.x0 + r + 0.12 || x > B.x1 - r - 0.12 || z < B.z0 + r + 0.12 || z > B.z1 - r - 0.12 || !chTdFree(x, z, r)) return null;
    const p = chAddProp(type, x, z); p.space = B; if (k !== 1) { p.mesh.scale.setScalar(k); p.r *= k; p.halfH *= k; } chTdOcc.push([x, z, r]); return p;
  }
  function chTdSlab(B, type, x, z, h) {      // 네모 사물 (실험대 · 침대) — 길이를 따라 원 여러 개로 자리를 잡는다
    const D = CH_SLAB[type], c = Math.cos(h), s = Math.sin(h), ex = D.L / 2 * Math.abs(c) + D.W / 2 * Math.abs(s), ez = D.L / 2 * Math.abs(s) + D.W / 2 * Math.abs(c), rr = D.W / 2, n = Math.max(1, Math.round(D.L / D.W)), pts = [];
    if (x < B.x0 + ex + 0.22 || x > B.x1 - ex - 0.22 || z < B.z0 + ez + 0.22 || z > B.z1 - ez - 0.22) return null;
    for (let i = 0; i < n; i++) { const u = n === 1 ? 0 : (i / (n - 1) - 0.5) * (D.L - D.W); pts.push([x + c * u, z + s * u]); }
    for (const [px, pz] of pts) if (!chTdFree(px, pz, rr, 0.05)) return null;
    const t = chAddSlab(type, x, z, h, B); t.m.renderOrder = -0.58;   // 타입 D 바닥 (-0.595) 위
    for (const [px, pz] of pts) chTdOcc.push([px, pz, rr]); return t;
  }
  function chTdSpot(B, r, tries = 40, m = 0.2) {   // 조각 안 빈자리 하나
    for (let t = 0; t < tries; t++) { const x = rand(B.x0 + r + m, B.x1 - r - m), z = rand(B.z0 + r + m, B.z1 - r - m); if (B.x1 - B.x0 < 2 * (r + m) || B.z1 - B.z0 < 2 * (r + m)) return null; if (chTdFree(x, z, r)) return [x, z]; }
    return null;
  }
  function chTdSolid(B, sd) { const len = sd === 'n' || sd === 's' ? B.x1 - B.x0 : B.z1 - B.z0; return !B.doors.some((D) => D.side === sd && (D.w === undefined ? DOOR : D.w) > len - 0.6); }   // 그 면이 벽인가 (통째로 트인 면이 아닌가)
  function chTdWallLine(B, types, n, sides) {   // 벽에 붙여 n개 — 위쪽(북쪽) 벽을 먼저 (세워 그린 사물이 벽에 기대 보인다)
    const S = (sides || ['n', 'n', 'n', 'w', 'e', 's']).filter((sd) => chTdSolid(B, sd)); if (!S.length) return 0; let done = 0;
    for (let i = 0; i < n; i++) for (let t = 0; t < 14; t++) { const sd = chTdPick(S), ty = chTdPick(types), P = CH_PROP[ty], hz = sd === 'n' || sd === 's', len = hz ? B.x1 - B.x0 : B.z1 - B.z0; if (len < 2 * P.r + 0.7) continue;
      const u = rand(P.r + 0.3, len - P.r - 0.3), off = P.r + (sd === 'n' ? 0.3 : 0.2), x = hz ? B.x0 + u : sd === 'w' ? B.x0 + off : B.x1 - off, z = hz ? (sd === 'n' ? B.z0 + off : B.z1 - off) : B.z0 + u;
      if (chTdPut(B, ty, x, z)) { done++; break; } }
    return done;
  }
  function chTdMan(B, type, x, z, r = 0.8) {   // 사람 하나 (튜토리얼과 같은 식) — 제자리 둘레만 돈다 · 경찰 · 군인 · 저격수는 그 자리를 지킨다
    const A = { x0: Math.max(B.x0 + 0.35, x - r), z0: Math.max(B.z0 + 0.35, z - r), x1: Math.min(B.x1 - 0.35, x + r), z1: Math.min(B.z1 - 0.35, z + r) }, vig = type === 'vig', c = addCitizen(x, z, A, vig ? 'attacker' : type);
    c.area = A; c.home = B; c.space = B; c.disc = true; if (vig) chVig(c);
    if (type === 'police' || type === 'soldier' || type === 'sniper') { c.post = c.area; if (type === 'soldier') c.noMaster = true; enterNormal(c); }
    chTdOcc.push([x, z, 0.42]); return c;
  }
  function chTdPeople(P, roster) {           // 인원 — 넓이대로 조각에 나눠 아무 빈자리 · 경찰은 둘씩 나란히
    const big = P.filter((B) => Math.min(B.x1 - B.x0, B.z1 - B.z0) >= 3.2), L = big.length ? big : P, area = (B) => (B.x1 - B.x0) * (B.z1 - B.z0), tot = L.reduce((a, B) => a + area(B), 0);
    const pickB = () => { let q = Math.random() * tot; for (const B of L) if ((q -= area(B)) < 0) return B; return L[L.length - 1]; };
    for (const type of Object.keys(roster)) { let n = roster[type];
      while (n > 0) { const B = pickB(), s = chTdSpot(B, 0.45, 40, 0.45); if (!s) { n--; continue; }
        if (type === 'police' && n >= 2) { const hz = Math.random() < 0.5, x2 = s[0] + (hz ? 0.95 : 0), z2 = s[1] + (hz ? 0 : 0.95); chTdMan(B, type, s[0], s[1], 0.5); if (x2 < B.x1 - 0.8 && z2 < B.z1 - 0.8 && chTdFree(x2, z2, 0.4, 0)) { chTdMan(B, type, x2, z2, 0.5); n--; } n--; continue; }
        chTdMan(B, type, s[0], s[1], type === '' || type === 'guard' ? 1.2 : 0.8); n--; } }
  }
  function chTdChest(B, x, z) {              // 보물상자 — 한 조각에 여럿이어도 된다 (둘째부터는 강화제 박스와 같은 목록)
    const old = B.safe; addSafe(B); const sf = B.safe; sf.foot.set(x, 0, z); sf.px = x; sf.pz = z; sf.space = B; sf.B = B; sf.room = null; sf.loot = chLoot('house'); sf.dud = !sf.loot;
    if (old) { B.safe = old; (B.bxs = B.bxs || []).push(sf); } chTdOcc.push([x, z, sf.r]); return sf;
  }
  function chTdEbox(B, x, z) {               // 강화제 박스 — 지금까지 가장 적게 깔린 종류부터
    const sup = chEbStat.sup; let m = Infinity; for (const k of CH_ENH_K) m = Math.min(m, sup[k] || 0);
    const k = chTdPick(CH_ENH_K.filter((q) => (sup[q] || 0) <= m + 1e-9)), big = Math.random() < CH_EB_BIG, ty = (big ? 'ebL_' : 'ebM_') + k, p = chTdPut(B, ty, x, z); if (!p) return null;
    sup[k] = (sup[k] || 0) + CH_EB_AVG[big ? 1 : 0]; chEbStat.n++; chEbInit(p, { S: B, box: { k, big } }); return p;
  }
  function chTdFixed(B, type, x, z) {        // 수조 · 회복 화학통 — 땅에 박혀 있고, 보물상자처럼 노린다
    const p = chTdPut(B, type, x, z); if (!p) return null; p.fixed = true; (B.bxs = B.bxs || []).push(p); return p;
  }
  function chTdBig(B, type) {                // 큰 것 하나 — 위쪽 벽 가운데부터, 안 되면 아무 자리
    const P = CH_PROP[type], cx = (B.x0 + B.x1) / 2, top = B.z0 + P.r + 0.35;
    if (chTdSolid(B, 'n')) for (const dx of [0, -1.6, 1.6, -3, 3]) { const p = chTdFixed(B, type, cx + dx, top); if (p) return p; }
    for (let t = 0; t < 30; t++) { const s = chTdSpot(B, P.r, 1, 0.3); if (s) { const p = chTdFixed(B, type, s[0], s[1]); if (p) return p; } }
    return null;
  }
  function chTdBenchRow(B, x, z, vert) {     // 긴 실험대 + 옆 의자 (튜토리얼 실험실)
    if (!chTdSlab(B, 'lbench', x, z, vert ? Math.PI / 2 : 0)) return false;
    for (const u of [-0.8, 0, 0.8]) if (Math.random() < 0.7) { const sd = Math.random() < 0.5 ? -1 : 1; chTdPut(B, 'chair', vert ? x + sd * 0.86 : x + u, vert ? z + u : z + sd * 0.86); }
    return true;
  }
  function chTdDeskLine(B, at, hz) {         // 가로막는 책상 한 줄 — 벽에서 벽까지 (밀거나 부숴야 지나간다)
    const D = CH_SLAB.lbench, len = hz ? B.x1 - B.x0 : B.z1 - B.z0, n = Math.floor((len - 0.5) / (D.L + 0.12)), step = (len - 0.5 - D.L) / Math.max(1, n - 1), o0 = (hz ? B.x0 : B.z0) + 0.25 + D.L / 2; let done = 0;
    for (let i = 0; i < n; i++) { const u = o0 + i * step, ty = Math.random() < 0.3 ? 'labtable2' : 'lbench'; if (chTdSlab(B, ty, hz ? u : at, hz ? at : u, hz ? 0 : Math.PI / 2)) done++; }
    return done;
  }
  function chTdRoom(R) {                     // 방 하나 — 테마대로 사물 · 수조 · 회복 화학통 · 보물상자 · 강화제 박스 · 사람
    const P = R.P; if (!P.length) return; chTdOcc.length = 0; chTdDoorKeep(P);
    const big = P.filter((B) => Math.min(B.x1 - B.x0, B.z1 - B.z0) >= 4.4), main = big.slice().sort((a, b) => (b.x1 - b.x0) * (b.z1 - b.z0) - (a.x1 - a.x0) * (a.z1 - a.z0)), [WL, FL] = CH_TDC_WALL[R.theme], dn = R.dense;
    // ① 큰 것부터: 수조 · 회복 화학통
    if (R.vat) for (const B of main) if (chTdBig(B, R.vat)) break;
    if (R.heal) for (const B of chTdShuf(main.slice())) if (chTdBig(B, 'hdrum')) break;
    // ② 보물상자 — ㄴ자 구석 자리가 있으면 거기부터
    { const [base, pMore] = CH_TDC.chest[Math.min(R.n, CH_TDC.chest.length) - 1]; let n = base + (Math.random() < pMore ? 1 : 0);
      for (const [x, z] of CH_MAP.tdBox || []) { if (n <= 0) break; const B = P.find((q) => x > q.x0 && x < q.x1 && z > q.z0 && z < q.z1); if (B && chTdFree(x, z, 1)) { chTdChest(B, x, z); n--; } }
      for (let t = 0; t < 60 && n > 0; t++) { const B = chTdPick(big.length ? big : P), r = 1.2 * 0.81, sd = chTdPick(['n', 'w', 'e', 's'].filter((q) => chTdSolid(B, q))); if (!sd) continue;
        const hz = sd === 'n' || sd === 's', len = hz ? B.x1 - B.x0 : B.z1 - B.z0; if (len < 2 * r + 0.8) continue; const u = rand(r + 0.35, len - r - 0.35), off = r + 0.3, x = hz ? B.x0 + u : sd === 'w' ? B.x0 + off : B.x1 - off, z = hz ? (sd === 'n' ? B.z0 + off : B.z1 - off) : B.z0 + u;
        if (chTdFree(x, z, r, 0.25)) { chTdChest(B, x, z); n--; } } }
    // ③ 테마 사물
    for (const B of big) { const w = B.x1 - B.x0, d = B.z1 - B.z0, cx = (B.x0 + B.x1) / 2, cz = (B.z0 + B.z1) / 2, full = w >= 7 && d >= 7, k = w * d / (chTdW.U * chTdW.U);
      if (R.theme === 'lab') { if (full) { const vert = Math.random() < 0.6; for (const o of dn > 1.2 ? [-2.2, 0, 2.2] : dn > 0.8 ? [-1.6, 1.6] : [0]) chTdBenchRow(B, vert ? cx + o : cx + rand(-0.5, 0.5), vert ? cz + rand(-0.6, 0.8) : cz + o, vert); }
        if (Math.random() < 0.7 * dn) { const s = chTdSpot(B, 1.2, 20, 0.5); if (s && chTdSlab(B, 'rbed', s[0], s[1], Math.random() < 0.5 ? 0 : Math.PI / 2)) chTdPut(B, 'iv', s[0] + 0.9, s[1] - 0.75); } }
      else if (R.theme === 'cit') { for (let i = 0, n = Math.round((full ? 3 : 1.5) * dn * k + 0.3); i < n; i++) { const s = chTdSpot(B, 1.15, 20, 0.6); if (!s || !chTdSlab(B, 'labtable2', s[0], s[1], Math.random() < 0.5 ? 0 : Math.PI / 2)) continue; for (const [ox, oz] of [[0, 0.95], [0, -0.95], [1.35, 0]]) if (Math.random() < 0.55) chTdPut(B, 'chair', s[0] + ox, s[1] + oz); } }
      else if (R.theme === 'store') { for (let i = 0, n = Math.round((full ? 3 : 1.5) * dn * k + 0.4); i < n; i++) { const s = chTdSpot(B, 1.3, 20, 0.5); if (!s) continue; for (let j = 0, m = 3 + Math.floor(Math.random() * 3); j < m; j++) chTdPut(B, chTdPick(FL), s[0] + rand(-1.1, 1.1), s[1] + rand(-0.9, 0.9)); } }
      else if (R.theme === 'fight') { if (full && Math.random() < 0.55) chTdDeskLine(B, (Math.random() < 0.5 ? cx : cz) + rand(-1.4, 1.4), Math.random() < 0.5); }
      chTdWallLine(B, WL, Math.round((R.theme === 'empty' ? 1.5 : 4) * dn * Math.max(0.4, k)));
      for (let i = 0, n = Math.round((R.theme === 'store' ? 1 : R.theme === 'empty' ? 0.6 : 2) * dn * k); i < n; i++) { const ty = chTdPick(FL), s = chTdSpot(B, CH_PROP[ty].r, 12, 0.3); if (s) chTdPut(B, ty, s[0], s[1]); } }
    for (const B of P) if (!big.includes(B) && Math.random() < 0.6 * dn) chTdWallLine(B, WL, 1 + Math.floor(Math.random() * 2));   // 좁은 조각 (칸막이 옆 띠)
    // ④ 강화제 박스 — 창고 2~3 · 실험실 1 · 나머지는 가끔
    { let n = R.theme === 'store' ? 2 + (Math.random() < 0.5 ? 1 : 0) : R.theme === 'lab' ? 1 : Math.random() < 0.35 ? 1 : 0;
      for (let t = 0; t < 40 && n > 0; t++) { const B = chTdPick(big.length ? big : P), s = chTdSpot(B, 0.8, 6, 0.3); if (s && chTdEbox(B, s[0], s[1])) n--; } }
    // ⑤ 사람
    chTdPeople(P, CH_TDC_ROST[R.theme](R.n, R.tier));
  }
  function chTdCorridor(c, kind) {           // 복도 칸 하나
    const B = c.B[0], W = chTdW, cx = c.wx, cz = c.wz, U = W.U, t = c.d0 / W.dMax; chTdOcc.length = 0; chTdDoorKeep([B]);
    const fw = c.nb.slice().sort((a, b) => b.d0 - a.d0)[0], fx = fw ? Math.sign(fw.wx - cx) : 0, fz = fw ? Math.sign(fw.wz - cz) : -1, hz = c.ax ? c.ax === 'v' : fx === 0;   // 앞 = 시작 방에서 더 먼 쪽 · hz = 줄이 가로로 놓이나
    const at = (f, l) => [cx + fx * f + (hz ? l : 0), cz + fz * f + (hz ? 0 : l)];   // 앞으로 f · 옆으로 l
    if (kind === 'cp') {                     // 바리케이트 한 줄 (벽에서 벽까지) + 뒤에 병력 (경찰 2~3 또는 저격수 2 · 군인이 가끔 섞인다)
      const n = Math.ceil(U / CAR_L), step = (U - CAR_L) / (n - 1);
      for (let i = 0; i < n; i++) { const l = -U / 2 + CAR_L / 2 + i * step, [x, z] = at(0, l), car = chParked(x, z, hz ? 0 : Math.PI / 2, true); car.tutS = B; chTdOcc.push([x, z, 1.05]); }
      const snipe = t > 0.45 && Math.random() < 0.5;
      if (snipe) { const sn = [-1.7, 1.7].map((l) => { const [x, z] = at(3.3, l); return chTdMan(B, 'sniper', x, z, 0.4); });   // 저격수 2 (+ 뒤쪽 구간이면 가끔 호위 군인 1)
        if (t > 0.6 && Math.random() < 0.5) { const [x, z] = at(1.9, 0), s = chTdMan(B, 'soldier', x, z, 0.5); s.noMaster = false; s.post = null; s.master = sn[0]; s.slotA = Math.random() * Math.PI * 2; s.slotK = rand(0.5, 1); enterNormal(s); } }
      else { for (const l of t < 0.4 || Math.random() < 0.5 ? [-1.5, 1.5] : [-2.4, 0, 2.4]) { const [x, z] = at(1.9, l); chTdMan(B, 'police', x, z, 0.4); }   // 경찰 2~3 — 앞쪽 구간은 늘 둘 (+ 뒤쪽 구간이면 가끔 군인 1)
        if (t > 0.5 && Math.random() < 0.4) { const [x, z] = at(3.2, 0); chTdMan(B, 'soldier', x, z, 0.5); } }
      return; }
    if (kind === 'sq') {                     // 바리케이트 없이 길을 막고 선 병력 — 먹을 것은 없다 (뒤로 갈수록 세다)
      const r = Math.random(), put = (ty, f, l) => { const [x, z] = at(f, l); return chTdMan(B, ty, x, z, 0.4); };
      if (t > 0.6 && r < 0.4) { for (const l of [-1.7, 1.7]) put('sniper', 2.6, l); for (const l of [-1.2, 1.2]) put('police', 0, l); }   // 저격수 2 + 앞줄 경찰 2
      else if (t > 0.4 && r < 0.75) { for (const l of [-1.2, 1.2]) put('police', 0, l); for (const l of t > 0.7 ? [-2.7, 2.7] : [0]) put('soldier', 1.7, l); }   // 경찰 2 + 군인 1~2
      else for (const l of t < 0.4 ? [-1.2, 1.2] : [-2.2, 0, 2.2]) put('police', 0, l);   // 경찰 2 (앞쪽 구간) ~ 3이 한 줄로
      return; }
    if (kind === 'post') { const side = c.ax ? 1 : 0; for (const l of [-0.6, 0.6]) { const [x, z] = side ? at(0, l) : [cx + l, cz]; chTdMan(B, 'police', x, z, 0.45); } return; }   // 경찰 둘 (쌍)
    if (kind === 'desk') { chTdDeskLine(B, (hz ? cz : cx) + rand(-1.6, 1.6), hz); for (let i = 0; i < 2; i++) { const s = chTdSpot(B, 0.5, 10, 0.3); if (s) chTdPut(B, chTdPick(['crate', 'chair', 'drum']), s[0], s[1]); } if (Math.random() < 0.5) chTdPeople([B], { '': 1, guard: 1 }); return; }
    if (kind === 'junk') { chTdWallLine(B, ['crate', 'drum', 'biodrum', 'cabinet', 'locker', 'server', 'gcyl', 'cage'], 2 + Math.floor(Math.random() * 3), ['n', 's', 'e', 'w']); if (Math.random() < 0.25) { const s = chTdSpot(B, 0.8, 12, 0.3); if (s) chTdEbox(B, s[0], s[1]); } return; }
    if (kind === 'stray') { chTdPeople([B], { '': 1 + Math.floor(Math.random() * 2), guard: Math.random() < 0.5 ? 1 : 0 }); return; }
    if (kind === 'heal') { chTdBig(B, 'hdrum'); return; }
  }
  function chTdSetup() {                     // 판 시작 — 사물 판을 비우고 (타입 D는 chFurnPlace를 안 탄다) 방 · 복도를 채운다
    chTdGridInit();
    for (const t of chSlabs) { scene.remove(t.m); t.m.geometry.dispose(); t.m.material.dispose(); if (t.obj.hpBar) scene.remove(t.obj.hpBar); }
    chSlabs.length = 0; chProps.length = 0; chFurnSpaces.length = 0; chFurnN = {}; chFurnT = 0;
    for (const B of buildings.concat(chTdArB)) { B.fs = []; B.fp = []; B.nav = null; B.navDirty = false; B.furnOn = false; chFurnSpaces.push(B); }
    chFurnPlan = []; chEbPlan(); chFurnPlan = null;
    chTdPlan();
    for (const R of chTdW.RS) chTdRoom(R);
    for (const [c, kind] of chTdW.feat) chTdCorridor(c, kind);
    { const S = chTdW.start.B; chTdOcc.length = 0; chTdDoorKeep(S); chTdOcc.push([chTdW.start.wx, chTdW.start.wz, 2.2]); for (const B of S) chTdWallLine(B, CH_TDC_WALL.lab[0], 3, ['n', 'w', 'e']); }   // 시작 방 — 벽 쪽 사물 몇 개만
    for (const p of chProps) if (p.space && p.space.fp) p.space.fp.push(p);
    updateCarObs();
    chTdBossInit();
  }
  function chTdArFill(A) {                   // 결전의 방이 열렸다 — 알몸 무기/장비 5 (지금 먹어도 되는 것만) · 시민 15 (하양 · 노랑 반반 · 공격하는 사람 없음)
    const W = A.x1 - A.x0; chTdOcc.length = 0;
    for (const q of A.fx || []) { const w = q.x1 - q.x0, d = q.z1 - q.z0, n = Math.max(1, Math.round(Math.max(w, d) / Math.max(0.6, Math.min(w, d)))); for (let i = 0; i < n; i++) { const f = n === 1 ? 0.5 : i / (n - 1); chTdOcc.push([w > d ? q.x0 + w * f : (q.x0 + q.x1) / 2, w > d ? (q.z0 + q.z1) / 2 : q.z0 + d * f, Math.min(w, d) / 2 + 0.2]); } }
    for (const B of buildings) if (B.tdAr === A.id && B.safe) chTdOcc.push([B.safe.foot.x, B.safe.foot.z, Math.max(B.safe.tdW, B.safe.tdD) / 2 + 0.3]);
    chTdOcc.push([A.lk[0], A.z1 - 2, 3]);   // 입구 앞
    const spot = (r) => { for (let t = 0; t < 80; t++) { const x = rand(A.x0 + 2, A.x1 - 2), z = rand(A.z0 + 2, A.z1 - 2); if (chTdFree(x, z, r, 0.3)) return [x, z]; } return null; };
    const has = (k) => items.some((it) => it.kind === k), newW = new Set(pickups.filter((p) => CH_WPN5.includes(p.kind) && !has(p.kind)).map((p) => p.kind));   // 무기 칸 — 가진 무기 + 바닥에 놓인 새 무기
    const okW = (k) => !CH_WPN5.includes(k) || has(k) || newW.has(k) || items.filter((it) => CH_WPN5.includes(it.kind)).length + newW.size < chToolCap();
    for (let i = 0; i < CH_TDC.arenaItems; i++) { const s = spot(1.2); if (!s) continue; const sp = chTdArBld(A, s[0], s[1]) || null, pool = CH_ITEMS.filter((k) => ITEM[k] && !chFull(k) && okW(k)), un = pool.filter((k) => !chCopies(k)), k = chTdPick(un.length && Math.random() < 0.5 ? un : pool); if (k && CH_WPN5.includes(k) && !has(k)) newW.add(k);   // 끝까지 올린 것 · 자리가 없는 새 무기는 안 나온다 (바닥에 이미 놓인 것까지 센다)
      chTdOcc.push([s[0], s[1], 1.2]); if (k) dropPickup(k, s[0], s[1], sp); else if (Math.random() < 0.5) chHeartDrop(s[0], s[1], sp); else chGeneDrop(s[0], s[1], sp); }
    const types = chTdShuf(Array.from({ length: CH_TDC.arenaCit }, (_, i) => i % 2 ? 'guard' : ''));
    for (const ty of types) { const s = spot(0.5); if (!s) continue; const B = chTdArBld(A, s[0], s[1]); if (B) chTdMan(B, ty, s[0], s[1], 1.4); }
  }
  // ── 회복 화학통 — 반짝이는 큰 통. 터지면 초록 액체가 퍼지고, 그 둘레 좀비 전부 (나 포함) 제 최대 체력의 20%가 찬다 ──
  function chTdHealBurst(b) {
    const x = b.foot.x, z = b.foot.z, R = CH_TDC.healR; if (b.glowS) { scene.remove(b.glowS); b.glowS = null; } for (const s of b.twS || []) scene.remove(s); b.twS = null;
    for (let i = 0; i < 36; i++) { const a = i / 36 * Math.PI * 2 + rand(-0.08, 0.08), sp = rand(4, 9.5); puff(x, 0.5, z, i % 3 ? 0x3dff9a : 0xbfffe0, 0.55, rand(1.4, 2.2), rand(0.55, 0.9), Math.cos(a) * sp, rand(0.4, 1.6), Math.sin(a) * sp, 0.9); }
    for (let i = 0; i < 14; i++) { const a = Math.random() * 6.28, d = rand(0.6, R * 0.8); puff(x + Math.cos(a) * d, 0.25, z + Math.sin(a) * d, 0x2fe08a, 0.9, rand(1.6, 2.4), rand(1.2, 1.9), 0, 0.15, 0, 0.55, rand(0.1, 0.35)); }   // 바닥에 고인 액체
    { const f = puffA(x, 0.8, z, 0x9dffd0, 1.2, R * 2.3, 0.4, 0, 0, 0, 0.9); f.s.material.map = flashTex; f.peak = true; }
    for (const q of bodies) { if (!isZombie(q) || Math.hypot(q.foot.x - x, q.foot.z - z) > R) continue; const n = Math.min(q.maxHp - q.hp, q.maxHp * CH_TDC.healK); if (n > 0.5) { q.hp += n; chHealPop(q.foot.x, q.foot.z, n, 1.5); }
      for (let i = 0; i < 5; i++) puff(q.foot.x + rand(-0.3, 0.3), rand(0.3, 1.1), q.foot.z + rand(-0.3, 0.3), 0x7dffb8, 0.22, 0.05, rand(0.5, 0.8), 0, rand(1.2, 2), 0, 0.95, rand(0, 0.25)); }
  }
  function chTdFx() {                        // 수조 (튜토리얼 그대로) + 회복 화학통 반짝이
    chTutFx(); const t = performance.now() / 1000;
    for (const b of chProps) { if (b.prop !== 'hdrum' || b.dead || !bodies.includes(b)) continue;
      if (!b.glowS) { b.glowS = new THREE.Sprite(new THREE.SpriteMaterial({ map: flashTex, color: 0x6dffb4, transparent: true, blending: THREE.AdditiveBlending, depthTest: false, depthWrite: false })); b.glowS.renderOrder = -0.3; scene.add(b.glowS);
        b.twS = [0, 1, 2, 3].map(() => { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: diamondMat.map, color: 0xeafff4, transparent: true, blending: THREE.AdditiveBlending, depthTest: false, depthWrite: false })); s.renderOrder = UI; scene.add(s); return s; }); }
      const H = (b.halfH || 1) * 2, on = b.mesh.visible; b.glowS.visible = on; b.glowS.position.copy(b.foot).addScaledVector(UP, H / 2); b.glowS.scale.setScalar(3.6 + 0.5 * Math.sin(t * 5)); b.glowS.material.opacity = 0.35 + 0.4 * (0.5 + 0.5 * Math.sin(t * 6));
      b.twS.forEach((s, i) => { const ph = (t * 1.3 + i * 0.25) % 1, k = Math.sin(ph * Math.PI), a = i * 2.4 + Math.floor(t * 1.3 + i * 0.25) * 1.7; s.visible = on; s.position.copy(b.foot).addScaledVector(UP, H * (0.25 + 0.6 * ((i * 0.37 + Math.floor(t * 1.3 + i * 0.25) * 0.31) % 1))); s.position.x += Math.cos(a) * 0.55; s.scale.setScalar(0.12 + 0.5 * k); s.material.opacity = k; });
    }
  }
