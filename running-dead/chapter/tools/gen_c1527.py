import pathlib
s = pathlib.Path('c1526.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
def between(a, b, new, keep_b=True):
    assert s.count(a) == 1, (s.count(a), a[:90])
    i = s.index(a); j = s.index(b, i + len(a)); assert j > i, b[:90]
    old = s[i:j] if keep_b else s[i:j + len(b)]
    rep(old, new)

# ── 십자 맵 치수 (팔각형 치수는 뺀다)
rep("CH_TC_A = 25.06 * 1.2 /* c1521: 맵 20% 크게 */ /* c1515: 타입 C 팔각형 맵 — 중심에서 변까지 (넓이 = 타입 A 큰 단락의 절반) */, CH_TC_R = CH_TC_A / Math.cos(Math.PI / 8) /* 중심에서 꼭짓점까지 */,",
    "CH_TC_W = 6.375, CH_TC_B = 22.5, CH_TC_L = 45 /* c1527: 타입 C 십자 맵 — 길 반폭 · 큰 사각형 반변 · 가운데에서 길 끝 */,")

# ── 맵 데이터 — 판마다 새로 짓는다 (건물 · 기물 자리 전부 랜덤)
GEN = r'''  function chWorldGenC(M) {   /* c1527: 타입 C 십자 맵 — 큰 사각형(한 변 45) + 십자 길(폭 12.75 · 끝까지 45). 네 귀퉁이 구역에 창고 · 집 2~3채와 기물 · 그 밖은 전부 산 */
    const W = CH_TC_W, Q = CH_TC_B, L = CH_TC_L, PAD = 30, S = Q - W, R = Math.random, rr = (a, b) => a + R() * (b - a), b = M.b, hs = [];
    M.mm = { x0: -(L + 1.5), z0: -(L + 1.5), x1: L + 1.5, z1: L + 1.5 };
    const hill = (x0, z0, x1, z1) => { const a = Math.min(x0, x1), c = Math.max(x0, x1), d = Math.min(z0, z1), e = Math.max(z0, z1); hs.push({ x: (a + c) / 2, z: (d + e) / 2, w: c - a, d: e - d, doors: [], locks: [], local: 0, block: -1, t: 'hill', zone: -1 }); };
    const PT = ['drum', 'drum', 'drum', 'crate', 'crate', 'box', 'box', 'bags', 'cone', 'bin', 'pile'];
    for (const sx of [-1, 1]) for (const sz of [-1, 1]) {
      hill(sx * W, sz * Q, sx * (L + PAD), sz * (L + PAD)); hill(sx * Q, sz * W, sx * (L + PAD), sz * Q);
      let put = [], want = 2, K = [];
      for (let tr = 0; tr < 80; tr++) {            // 건물 2~3채 — 창고 · 집 섞어서 · 크기 제각각 · 서로 · 구역 가장자리와 띄운다
        if (!tr) { want = R() < 0.5 ? 2 : 3; const q = R(), ns = q < 0.25 ? 2 : q < 0.75 ? 1 : 0; K = Array.from({ length: want }, (_, i) => i < ns ? 'store' : 'house'); }   // 창고 2 · 1 · 0채 (25 · 50 · 25%) + 나머지는 집
        const kinds = tr < 60 ? K : Array.from({ length: want }, () => 'house'); put = [];
        for (const t of kinds) for (let k = 0; k < 200; k++) {
          let w = t === 'store' ? rr(6.8, 9) : rr(4.1, 5.6), d = t === 'store' ? rr(5, 6.5) : rr(3.6, 5); if (R() < 0.5) [w, d] = [d, w];
          const u0 = rr(1.3, S - 1.7 - w), v0 = rr(1.3, S - 1.7 - d);
          if (put.some((p) => u0 < p.u1 + 2 && u0 + w > p.u0 - 2 && v0 < p.v1 + 2 && v0 + d > p.v0 - 2)) continue;
          put.push({ u0, v0, u1: u0 + w, v1: v0 + d, t }); break;
        }
        if (put.length >= (tr < 60 ? want : 2)) break;   // 정한 수(2 또는 3)가 다 들어갈 때까지 다시 놓아 본다
      }
      for (const p of put) {                       // 문 — 앞이 트인 벽 중에서 (길 쪽 벽 먼저)
        const cu = (p.u0 + p.u1) / 2, cv = (p.v0 + p.v1) / 2, open = (r) => r[0] >= 0 && r[1] >= 0 && r[2] <= S + (r.road ? 9 : 0) && r[3] <= S + (r.road ? 9 : 0) && !put.some((o) => o !== p && r[0] < o.u1 && r[2] > o.u0 && r[1] < o.v1 && r[3] > o.v0);
        const C = [['u-', [p.u0 - 2.4, cv - 1.2, p.u0, cv + 1.2], true], ['v-', [cu - 1.2, p.v0 - 2.4, cu + 1.2, p.v0], true], ['u+', [p.u1, cv - 1.2, p.u1 + 2.4, cv + 1.2], false], ['v+', [cu - 1.2, p.v1, cu + 1.2, p.v1 + 2.4], false]]
          .filter(([k, r, road]) => (road ? !put.some((o) => o !== p && r[0] < o.u1 && r[2] > o.u0 && r[1] < o.v1 && r[3] > o.v0) : open(r)));
        const rd = C.filter((c) => c[2]), P = rd.length && R() < 0.75 ? rd : C.length ? C : [['u-']], k = P[Math.floor(R() * P.length)][0];
        const side = k === 'u-' ? (sx > 0 ? 'w' : 'e') : k === 'u+' ? (sx > 0 ? 'e' : 'w') : k === 'v-' ? (sz > 0 ? 'n' : 's') : (sz > 0 ? 's' : 'n');
        b.push({ x: sx * (W + cu), z: sz * (W + cv), w: p.u1 - p.u0, d: p.v1 - p.v0, doors: [side], kinds: {}, local: b.length, block: -1, t: p.t, zone: 0, sideK: Math.floor(R() * 3) });
      }
      const pp = [];                               // 빈 땅 기물 — 드럼통 · 나무 상자 · 종이 상자 · 자루 · 고깔 · 쓰레기통 · 자재 더미
      for (let i = 0, n = 4 + Math.floor(R() * 4); i < n; i++) for (let k = 0; k < 60; k++) {
        const t = PT[Math.floor(R() * PT.length)], r = M.pr[t] || 0.4, u = rr(0.9, S - 0.9), v = rr(0.9, S - 0.9);
        if (put.some((p) => u > p.u0 - r - 1.5 && u < p.u1 + r + 1.5 && v > p.v0 - r - 1.5 && v < p.v1 + r + 1.5) || pp.some((q) => Math.hypot(q[0] - u, q[1] - v) < 1.7)) continue;
        pp.push([u, v]); M.props.push([t, sx * (W + u), sz * (W + v)]); break;
      }
    }
    hill(-W, L, W, L + PAD); hill(-W, -L, W, -L - PAD); hill(L, -W, L + PAD, W); hill(-L, -W, -L - PAD, W);
    for (const h of hs) { h.local = b.length; b.push(h); }
    return M;
  }
'''
rep('  const CH_MAP = CH_TYPEC ? {"seed":1,"mm":{"x0":-32.54,"z0":-32.54,"x1":32.54,"z1":32.54},',
    GEN + '  const CH_MAP = CH_TYPEC ? chWorldGenC({"seed":1,"mm":{"x0":-32.54,"z0":-32.54,"x1":32.54,"z1":32.54},')
rep('"spots":[]} /* c1331: 끝없는 맵 (지도 창이 나를 따라온다) · c1326: 넓이 절반 · c1320: 한계 도전 — 건물 없는 맵 (원은 따로) */ /* c1515: 타입 C — 팔각형 (빈 맵) */ :',
    '"spots":[]}) /* c1527: 타입 C — 십자 맵 (판마다 새로 짓는다) */ :')

# ── 팔각형 경계 그림은 뺀다 (경계는 산)
between("  if (CH_TYPEC) {   /* c1515: 타입 C 팔각형 경계 */", "  const MM_S = Math.min(", "")

# ── 목표 글 · 판 준비 (건물 안 사람 · 상자 6개 · 가구 · 주차된 차)
rep("(chC ? chC.fac.filter((M) => !M.dead).length : 8);   /* c1515 */", "(chC ? chC.fac.filter((M) => !M.dead).length : 4);   /* c1515 */")
rep("|| CH_TYPEC /* c1515: 시민 없음 */) chPopReset(); else { chPopulate(); chSpotPeople(); } if (!CH_LIM && !CH_TYPEC) chSafes();   /* c357: 사람 없는 맵 (거점 맵 — 지금은 사물·차만) */ if (!CH_LIM && !CH_TYPEC) chFurnPlace(); chDispReset(); chBarReset(); if (!CH_LIM && !CH_TYPEC) chDecoPlace();",
    "|| CH_TYPEC /* c1515: 길거리 시민 없음 */) chPopReset(); else { chPopulate(); chSpotPeople(); } if (CH_TYPEC) chTcPeople();   /* c1527: 건물 안 사람 (타입 A 창고 · 집 그대로) */ if (!CH_LIM && !CH_TYPEC) chSafes(); if (CH_TYPEC) chTcSafes();   /* c357: 사람 없는 맵 (거점 맵 — 지금은 사물·차만) */ if (!CH_LIM) chFurnPlace(); chDispReset(); chBarReset(); if (!CH_LIM) chDecoPlace(); if (CH_TYPEC) { chOrange10(); chWhiteY30(); chColorUp(); }   /* c1527: 색 비율도 타입 A처럼 */")
rep("chTcClamp(b.foot, b.vel, b.r || BODY, false); for (const car of cars) chTcClamp(car, car, CAR_L * ckl(car) / 2, true); }   /* c1515: 팔각형 밖으로 못 나간다 */",
    "chTcClamp(b.foot, b.vel, b.r || BODY, false); for (const car of cars) if (car.state !== 'parked') chTcClamp(car, car, 0.6, true); }   /* c1527: 십자 맵 밖으로 못 나간다 */")
rep("(CHAPTER && (b.tcTur || b.tcFac)) /* c1521 */", "(CHAPTER && (b.tcTur || b.tcFac || b.tcAn)) /* c1521 */")

# ── 방패 로봇 — 타입 C 붙박이
rep("    if (c.tbLdr) { chTbLdMove(c, dt); return; }   /* c1397: 진압대 방패 로봇 */",
    "    if (c.tcAn) { chTcShRMove(c, dt); return; }   /* c1527: 타입 C 공장 앞 붙박이 */\n    if (c.tbLdr) { chTbLdMove(c, dt); return; }   /* c1397: 진압대 방패 로봇 */")
rep("        if (Math.abs(b.foot.x - c.foot.x) > E || Math.abs(b.foot.z - c.foot.z) > E) continue;\n        const q = chTbShQ(c, b.foot.x, b.foot.z), m = (b.r || BODY) + CH_TB_SH_TH; if (q[2] >= m) continue;",
    "        if (Math.abs(b.foot.x - c.foot.x) > E || Math.abs(b.foot.z - c.foot.z) > E) continue;\n        if (c.tcAn && b.kind === 'citizen' && !isZombie(b)) continue;   /* c1527: 공장 앞 붙박이 방패 — 같은 편(공장 · 터렛 · 출동 병력)은 그냥 지나간다 */\n        const q = chTbShQ(c, b.foot.x, b.foot.z), m = (b.r || BODY) + CH_TB_SH_TH; if (q[2] >= m) continue;")
rep("    if (!c.mad && !c.tbLdr /* c1397: 진압대 방패 로봇은 안 떨군다 */) {", "    if (!c.mad && !c.tbLdr /* c1397: 진압대 방패 로봇은 안 떨군다 */ && !c.tcAn /* c1527: 공장 앞 붙박이도 */) {")

# ── 핵 고기 — 타입 C 보호 터렛은 공장 앞쪽으로 던진다
rep("    const S = chTbSense(), B = chB.base, Bm = 0.8, inB = (x, z) => x >= B.x0 + Bm && x <= B.x1 - Bm && z >= B.z0 + Bm && z <= B.z1 - Bm; let x = c.foot.x, z = c.foot.z;",
    "    const S = chTbSense(), B = chB.base, Bm = 0.8, inB = (x, z) => CH_TYPEC ? chTcWalk(x, z, Bm) && !spaceOf(x, z) /* c1527 */ : x >= B.x0 + Bm && x <= B.x1 - Bm && z >= B.z0 + Bm && z <= B.z1 - Bm; let x = c.foot.x, z = c.foot.z;")
rep("    for (let t = 0; t < 20; t++) { const a = Math.PI / 2 + rand(-Math.PI / 4, Math.PI / 4), r = S * rand(2 / 3, 1); x = c.foot.x + Math.cos(a) * r; z = c.foot.z + Math.sin(a) * r; if (inB(x, z)) break; }",
    "    for (let t = 0; t < 20; t++) { const a = (c.skA !== undefined ? c.skA /* c1527: 공장이 보는 쪽 */ : Math.PI / 2) + rand(-Math.PI / 4, Math.PI / 4), r = S * rand(2 / 3, 1); x = c.foot.x + Math.cos(a) * r; z = c.foot.z + Math.sin(a) * r; if (inB(x, z)) break; }\n    if (CH_TYPEC && !inB(x, z)) { x = c.foot.x + Math.cos(c.skA) * 4; z = c.foot.z + Math.sin(c.skA) * 4; }")

# ── 타입 C 본체
CORE = r'''  /* ── c1527: 타입 C 개편 — 십자 맵 · 길 끝마다 이동 공장 4 (3분 동안 굴러와 큰 사각형 바깥선에 등을 대고 선다) · 공장 4곳을 다 부수면 클리어
     공장 = 막사 디자인 · 출구 양옆 붙박이 터렛 2 · 그 앞 붙박이 방패 로봇 2 · 지붕 보호 터렛 1 (저격 · 고기 · 전기 · 넉백 — 판마다 랜덤 배정 · 공장이 부서져야 같이 부서진다)
     출동 = 공장 하나 40초 주기 (넷이 나눠 10초 · 부서질 때마다 조금씩 길어진다) · 공장 1 · 2 · 3번째가 부서질 때 건바이크 · 건잭 · 곡사포가 랜덤 순서로 하나씩 */
  const CH_TC_FAC_S = 3.4, CH_TC_MOVE = 180, CH_TC_D0 = CH_TC_L - 1.9, CH_TC_D1 = CH_TC_B - CH_TC_FAC_S / 2, CH_TC_CD = 40, CH_TC_CD_DN = 8, CH_TC_SN_R = SIGHT * 1.1 * 1.8 /* 저격 보호 터렛 사거리 = 타입 B 핵 */;
  let chC = null;
  const chTcWalk = (x, z, m) => { const ax = Math.abs(x), az = Math.abs(z); return (ax <= CH_TC_B - m && az <= CH_TC_B - m) || (az <= CH_TC_W - m && ax <= CH_TC_L - m) || (ax <= CH_TC_W - m && az <= CH_TC_L - m); };
  function chTcClamp(p, v, r, car) {           // 십자 맵 안으로 — 큰 사각형 · 가로 길 · 세로 길 중 가장 가까운 곳으로 되돌리고 밖으로 가는 속도는 버린다
    if (chTcWalk(p.x, p.z, r)) return;
    const W = CH_TC_W - r, Q = CH_TC_B - r, L = CH_TC_L - r; let bx = 0, bz = 0, bd = Infinity;
    for (const [hx, hz] of [[Q, Q], [L, W], [W, L]]) { const cx = Math.max(-hx, Math.min(hx, p.x)), cz = Math.max(-hz, Math.min(hz, p.z)), d = (cx - p.x) * (cx - p.x) + (cz - p.z) * (cz - p.z); if (d < bd) { bd = d; bx = cx; bz = cz; } }
    const nx = p.x - bx, nz = p.z - bz, l = Math.hypot(nx, nz) || 1; p.x = bx; p.z = bz;
    if (car) { const vn = (v.vx * nx + v.vz * nz) / l; if (vn > 0) { v.vx -= nx / l * vn; v.vz -= nz / l * vn; } } else if (v) { const vn = (v.x * nx + v.y * nz) / l; if (vn > 0) { v.x -= nx / l * vn; v.y -= nz / l * vn; } }
  }
  const chTcShuf = (a) => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  function chTcPeople() {                       // 건물 안 사람 — 타입 A 창고 · 집과 같은 인원 · 같은 색 확률 (길거리 몫은 없다)
    const R2 = (a, b) => a + Math.floor(Math.random() * (b - a + 1));
    const inPut = (B, type) => { let g = pickGoal(B); for (let t = 0; t < 30 && chSwNear(g.x, g.y, 1.0, chSwA).some((b) => Math.hypot(b.foot.x - g.x, b.foot.z - g.y) < 1.0); t++) g = pickGoal(B); return chPut(g.x, g.y, B, type, B); };
    const hs = chTcShuf(buildings.filter((B) => B.type === 'house')), empty = new Set(hs.slice(0, Math.round(hs.length / 3)));
    for (const B of buildings) {
      if (B.type === 'store') { for (const [type, lo, hi] of CH_INSIDE.store) { let k = R2(lo, hi); if (type === 'vig') k = chRedN(k); for (let i = 0; i < k; i++) inPut(B, type); } continue; }
      if (B.type !== 'house' || empty.has(B)) continue;
      const base = Math.max(1, Math.round((B.x1 - B.x0) * (B.z1 - B.z0) / CH_ROOM)), k = Math.max(1, base + Math.floor(Math.random() * 3) - 1);
      for (let i = 0; i < k; i++) { const q = Math.random(), t = q < 0.15 ? 'attacker' : q < 0.15 + 0.15 * CH_RED_K ? 'vig' : ''; B.res.push(inPut(B, t)); if (t === '' && Math.random() < 1 / 3) B.res.push(inPut(B, '')); }
    }
  }
  function chTcSafes() {                        // 상자 — 맵 전체에 딱 6개 · 건물 안 · 한 구역에 0~3개 (가능한 나눔 중 아무거나)
    const Z = [[], [], [], []]; for (const B of buildings) { B.safe = null; if (B.type === 'house' || B.type === 'store') Z[(B.x0 + B.x1 > 0 ? 2 : 0) + (B.z0 + B.z1 > 0 ? 1 : 0)].push(B); }
    const cap = Z.map((L) => Math.min(3, L.length)), all = [];
    for (let a = 0; a <= cap[0]; a++) for (let b = 0; b <= cap[1]; b++) for (let c = 0; c <= cap[2]; c++) { const d = 6 - a - b - c; if (d >= 0 && d <= cap[3]) all.push([a, b, c, d]); }
    const N = all.length ? all[Math.floor(Math.random() * all.length)] : cap;
    Z.forEach((L, i) => { for (const B of chTcShuf(L.slice()).slice(0, N[i])) { addSafe(B); const s = B.safe; s.B = B; s.loot = chLoot(B.type); s.dud = !s.loot; s.room = null;
      for (const c of chSwNear(s.foot.x, s.foot.z, 4, chSwB)) { if (c.kind !== 'citizen' || c.space !== B) continue; const R = s.r + BODY + 0.1; for (let t = 0; t < 40 && Math.hypot(c.foot.x - s.foot.x, c.foot.z - s.foot.z) < R; t++) { const g = pickGoal(B); c.foot.x = g.x; c.foot.z = g.y; } c.px = c.foot.x; c.pz = c.foot.z; } } });
  }
  const CH_TC_PT_X = 0.5;                       // 지붕 보호 터렛 자리 — 출구 바로 뒤
  function chTcPtMake(g, k, ry) {               // 보호 터렛 그림 — 핵보다 작고 단순 · 넷이 서로 다르다 (기술형 셋은 핵과 같은 분홍 둥근 게이지)
    const T = new THREE.Group(); T.position.set(CH_TC_PT_X, 0, 0); T.rotation.y = -ry; g.add(T);   // 공장이 어느 쪽을 보든 그림은 똑바로
    const add = (m, px = 0, pz = 0, par = T) => { m.position.set(px, 0, pz); par.add(m); return m; }, F = (w, h, col, ro, op) => chTbFlat(new THREE.PlaneGeometry(w, h).rotateX(-Math.PI / 2), col, ro, op), D = (r0, r1, n, col, ro, op) => chTbFlat((r0 ? new THREE.RingGeometry(r0, r1, n) : new THREE.CircleGeometry(r1, n)).rotateX(-Math.PI / 2), col, ro, op);
    const P = { k, T, skT: 0, G: null, gun: null, lz: null, atk: 0, lock: 0, tg: null };
    add(D(0, 0.62, 28, 0x15181b, -0.4295)); add(D(0, 0.56, 28, k === 'snipe' ? 0x856843 : 0x2a2420, -0.429));
    if (k === 'snipe') {                          // 저격 — 갈색 돔 + 긴 총열 (노리는 쪽으로 돈다)
      const gun = new THREE.Group(); add(gun); add(F(1.05, 0.16, 0x1a1d21, -0.4285), 0.62, 0, gun); add(F(0.16, 0.26, 0x1a1d21, -0.4284), 1.12, 0, gun); add(D(0, 0.3, 20, 0x5f6875, -0.428), 0, 0, gun); add(D(0, 0.1, 12, 0xff3030, -0.4275), 0, 0, gun);
      gun.rotation.y = ry; P.gun = gun;           // 처음엔 공장 앞쪽
      const lz = chTbFlat(new THREE.PlaneGeometry(1, 1).rotateX(-Math.PI / 2), 0xff2a2a, 6, 0.7); lz.visible = false; lz.frustumCulled = false; scene.add(lz); P.lz = lz;
      return P;
    }
    const G = chTbGauge(null); scene.remove(G); G.quaternion.identity(); G.rotation.set(-Math.PI / 2, 0, 0); G.position.set(0, 0, 0); G.scale.setScalar(0.56 / 0.46); G.visible = true; G.dot.visible = false;
    G.traverse((m) => { if (m.isMesh) m.renderOrder = -0.4288 + (m.renderOrder - UI - 2) * 0.0003; }); T.add(G); P.G = G;
    if (k === 'meat') { add(D(0, 0.27, 20, 0x7a3b2a, -0.428)); add(D(0, 0.15, 14, 0x5f7a2c, -0.4279), -0.06, 0.06); add(F(0.3, 0.09, 0xf3ead6, -0.4278), 0.12, -0.12).rotation.y = Math.PI / 4; }   // 고기 — 썩은 고깃덩이 + 뼈
    else if (k === 'taser') { add(D(0, 0.27, 20, 0x23435e, -0.428)); for (let i = 0; i < 3; i++) add(F(0.44, 0.08, 0xffe14a, -0.4279)).rotation.y = i * Math.PI / 3; add(D(0, 0.09, 12, 0xffffff, -0.4278)); }   // 전기 — 노란 전극
    else { add(D(0, 0.27, 20, 0x1d2a36, -0.428)); add(D(0.18, 0.24, 24, 0x8fd0ff, -0.4279)); add(D(0, 0.1, 14, 0xffffff, -0.4278)); }   // 넉백 — 하늘색 고리
    return P;
  }
  function chTcMachine(i, pk) {                 // 이동 공장 (막사) — 앞뒤 축 좌우 대칭 · 녹슨 철판 + 황동 띠 · 양옆으로 튀어나온 큰 바퀴 넷 · 뒤쪽 굴뚝 둘 · 앞(가운데 쪽) 출고 문
    const a = i * Math.PI / 2, ux = -Math.cos(a), uz = -Math.sin(a), S = CH_TC_FAC_S, H = S / 2, x = -ux * CH_TC_D0, z = -uz * CH_TC_D0, ry = -Math.atan2(uz, ux);
    const g = new THREE.Group(), P = (w, h) => new THREE.PlaneGeometry(w, h).rotateX(-Math.PI / 2), C = (r0, r1, n) => (r0 ? new THREE.RingGeometry(r0, r1, n) : new THREE.CircleGeometry(r1, n)).rotateX(-Math.PI / 2);
    const add = (m, px, pz, par = g) => { m.position.set(px, 0, pz); par.add(m); return m; }, F = (w, h, col, ro, op) => chTbFlat(P(w, h), col, ro, op), D = (r0, r1, n, col, ro, op) => chTbFlat(C(r0, r1, n), col, ro, op);
    const wh = [], WL = 1.45, WT = 0.8;
    for (const sx of [-1, 1]) add(F(0.42, S + 1.3, 0x2a2420, -0.4525), sx * H * 0.55, 0);   // 차축
    for (const sx of [-1, 1]) for (const sz of [-1, 1]) { const w = new THREE.Group(); add(w, sx * H * 0.55, sz * (H + 0.44)); add(F(WL + 0.1, WT + 0.1, 0x000000, -0.4522), 0, 0, w); add(F(WL, WT, 0x0d0f12, -0.452), 0, 0, w);
      const tr = []; for (let j = 0; j < 8; j++) tr.push(add(F(0.08, WT - 0.12, 0x41474e, -0.4518), 0, 0, w)); add(F(0.56, 0.28, 0xb8893a, -0.4516), 0, 0, w); add(D(0, 0.08, 10, 0x2a1d0a, -0.4514), 0, 0, w); wh.push(tr); }   // 바퀴 넷 — 두껍게 양옆으로 (굴러가면 홈이 흐른다)
    add(F(S + 0.16, S + 0.16, 0x1a1d21, -0.448), 0, 0); add(F(S, S, 0x5d4a36, -0.446), 0, 0); add(F(S - 0.44, S - 0.44, 0x7a6247, -0.444), 0, 0); add(F(S - 0.44, 0.24, 0xb8893a, -0.442, 0.85), 0, 0);   // 차대 · 녹슨 철판 지붕 · 가운데 황동 띠
    for (const sx of [-1, 1]) for (const sz of [-1, 1]) for (const t of [0.35, 0.75]) add(D(0, 0.06, 8, 0xd9b46a, -0.44), sx * H * 0.88, sz * H * t);   // 리벳
    const vent = []; for (const sz of [-1, 1]) for (let j = 0; j < 3; j++) { const px = -H * 0.45 + j * 0.45, pz = sz * H * 0.62; add(F(0.4, 0.24, 0xff9a2a, -0.441, 0.25), px, pz); vent.push(add(F(0.28, 0.14, 0xff9a2a, -0.44, 1), px, pz)); }   // 양옆 주황 환기구 3칸씩
    const stk = [[-H * 0.62, -H * 0.32], [-H * 0.62, H * 0.32]]; for (const [px, pz] of stk) { add(D(0, 0.34, 18, 0x2a2420, -0.441), px, pz); add(D(0.27, 0.34, 18, 0xb8893a, -0.44), px, pz); add(D(0, 0.2, 14, 0x0d0b0a, -0.439), px, pz); }   // 뒤쪽 굴뚝 둘 (대칭)
    add(D(0, 0.19, 16, 0x3a2f22, -0.441), -H * 0.62, 0); add(D(0, 0.15, 16, 0xe9e1cf, -0.44), -H * 0.62, 0); const ndl = new THREE.Group(); add(ndl, -H * 0.62, 0); add(F(0.13, 0.035, 0xc62828, -0.439), 0.055, 0, ndl);   // 굴뚝 사이 압력계
    add(F(0.5, 1.64, 0xf2c230, -0.438), H - 0.25, 0); for (let j = 0; j < 6; j++) add(F(0.1, 0.14, 0x15171a, -0.437), H - 0.45, -0.82 + 0.07 + j * 0.3);   // 앞 출고 문 — 노랑 · 검정 경고 문틀
    add(F(0.38, 1.36, 0x07090b, -0.436), H - 0.19, 0); const glow = add(F(0.38, 1.36, 0xff8a1e, -0.435, 0.3), H - 0.19, 0);
    const light = []; for (const sz of [-1, 1]) { add(D(0, 0.24, 14, 0xff3030, -0.438, 0.25), H - 0.25, sz * 1.04); light.push(add(D(0, 0.11, 14, 0xff3030, -0.437), H - 0.25, sz * 1.04)); }   // 출구 양옆 빨간 경고등
    g.rotation.y = ry; g.position.set(x, 0.05, z); scene.add(g);
    const pt = chTcPtMake(g, pk, ry);
    const nm = chNoMix; chNoMix = true; const b = addCitizen(x, z, square(x, z), 'robot');
    b.tbFac = true; b.tcFac = true; b.robot = true; chRobotAny = true; b.fixed = true; b.noLure = true; b.met = true; b.sleep = false; b.noMaster = true; b.master = null; b.evadeR = 0;
    if (b.aimGun) { b.mesh.remove(b.aimGun); b.aimGun = null; } if (b.tracer) b.tracer.visible = false; b.mesh.geometry = chREmpty; b.r = H * 1.05; b.halfH = 0.7; b.tbSg = false;
    b.hp = b.maxHp = MY_DAMAGE * 9.5 * chObjK() * 3 * 2 * 0.95; chTbBossBar(b); if (b.hpBar) { b.hpDisp = b.hp; b.hpBar.scale.x = barW(b, false); }   // 타입 B 공장과 같은 체력
    const M = { i, x, z, ux, uz, g, glow, light, vent, ndl, stk, wh, roll: 0, body: b, dead: false, sm: Math.random() * 0.3, ds: 0, pop: 0, gone: false, tur: [], shr: [], pt }; b.tbM = M;
    pt.A = { foot: new THREE.Vector3(x, 0, z), skA: Math.atan2(uz, ux), tzMe: 0 }; pt.skT = chTbSkT() * rand(0, 0.5);   // 게이지는 공장마다 따로 돈다 (처음 위치만 서로 어긋나게)
    for (const sd of [-1, 1]) { const lx = H + 0.25, lz = sd * 1.75, [tx, tz] = chTcW(M, lx, lz), t = addCitizen(tx, tz, square(tx, tz), 'soldier');   // 출구 양옆 붙박이 터렛 (검문소 터렛과 같은 것) · 공장과 같이 움직인다 · 따로 부술 수 있다
      chMakeTurret(t); t.met = true; t.sleep = false; t.tcTur = true; t.tcLx = lx; t.tcLz = lz; t.pin = [tx, tz]; M.tur.push(t);
      const sx = H + 2.4, sz = sd * 2.1, [qx, qz] = chTcW(M, sx, sz), r = chTbShield(qx, qz, null); r.tcAn = M; r.tcLx = sx; r.tcLz = sz; r.shA = Math.atan2(uz, ux); chTbShPlace(r); M.shr.push(r); }   // 터렛 앞 붙박이 방패 로봇
    chNoMix = nm;
    return M;
  }
  const chTcW = (M, lx, lz) => { const c = Math.cos(M.g.rotation.y), s = Math.sin(M.g.rotation.y); return [M.x + lx * c + lz * s, M.z - lx * s + lz * c]; };   // 공장 안 자리 → 맵 자리
  function chTcShRMove(c, dt) {                 // 붙박이 방패 로봇 — 스스로는 안 움직이고 좀비 무리 쪽으로 돌기만 한다 (도는 속도 = 방패 로봇 그대로) · 밀리면 제자리로 돌아온다
    const M = c.tcAn, [tx, tz] = chTcW(M, c.tcLx, c.tcLz);
    { const any = isZombie(me) || zombies.some((z) => z.hp > 0), hx = any ? chB.hP.x - c.foot.x : M.ux, hz = any ? chB.hP.z - c.foot.z : M.uz; let da = Math.atan2(hz, hx) - c.shA; da = Math.atan2(Math.sin(da), Math.cos(da)); c.shA += Math.max(-2.2 * dt, Math.min(2.2 * dt, da)); }
    const ex = tx - c.foot.x, ez = tz - c.foot.z, e = Math.hypot(ex, ez);
    if (e < 0.03) { steer(c.vel, wantV.set(0, 0), ACCEL * dt); return; }
    let F = 0; for (const z of zombies) { if ((z.foot.x - c.foot.x) * ex + (z.foot.z - c.foot.z) * ez <= 0) continue; if (chTbShQ(c, z.foot.x, z.foot.z)[2] < CH_TB_SH_TH + (z.r || BODY) + 0.12) F += z.force || 1; }
    const sp = (me && me.speed ? me.speed : MY_SPEED) / 5 * Math.min(1, e * 3) * (c.force / (c.force + F));
    steer(c.vel, wantV.set(ex / e * sp, ez / e * sp), ACCEL * dt);
  }
  function chTcPartGone(c) {                    // 공장이 터질 때 붙어 있던 것 (터렛 · 방패 로봇)도 같이 터진다 — 아무것도 안 떨군다
    if (c.kind !== 'citizen' || !bodies.includes(c)) return;
    if (c.shR) chTbShDie(c);
    boom(c.foot.x, c.foot.z); debris(c.foot.x, c.foot.z, 8, [0x785c31, 0x2a2f35, 0x151515], 0.35, 6); chTbGone(c);
  }
  function chTcFacEnd(M) {
    for (const t of M.tur.concat(M.shr)) chTcPartGone(t);
    if (M.pt.lz) { scene.remove(M.pt.lz); M.pt.lz = null; }
  }
  function chTcSnPick(M) {                      // 저격 보호 터렛 — 나 먼저 · 내가 사거리 밖이면 변이 좀비 · 그다음 다른 좀비 (가까운 순 · 사선이 막힌 건 뺀다)
    const A = M.pt.A.foot, R = CH_TC_SN_R, far = (q) => Math.hypot(q.foot.x - A.x, q.foot.z - A.z), clr = (q) => !fireBlocked(A.x, A.z, q.foot.x, q.foot.z);
    if (me && isZombie(me) && me.hp > 0 && far(me) <= R && clr(me)) return me;
    let best = null, bd = R, bm = false;
    for (const q of zombies) { if (q === me || !(q.hp > 0)) continue; const d = far(q), m = !!q.mut; if (d > R || (best && bm && !m) || (best && bm === m && d >= bd) || !clr(q)) continue; best = q; bd = d; bm = m; }
    return best;
  }
  function chTcPtTick(M, dt, live) {            // 지붕 보호 터렛
    const P = M.pt, A = P.A, [ax, az] = chTcW(M, CH_TC_PT_X, 0); A.foot.set(ax, 0, az);
    if (P.k !== 'snipe') {                        // 기술형 — 핵과 같은 게이지가 혼자 돈다 · 차면 제 기술 하나만
      const T = chTbSkT(), kk = { meat: 'meat', taser: 'taser', wave: 'wave' }[P.k];
      if (live) { P.skT += dt; if (P.skT >= T) { P.skT -= T; chTbSkill(A, kk); } }
      const p = Math.max(0, P.skT) / T, n = Math.floor(p * 24 + 1e-6), hot = p > 0.85 && Math.sin(clock * 18) > 0;
      for (let i = 0; i < 24; i++) { P.G.seg[i].visible = i < n; P.G.seg[i].material.color.setHex(hot ? 0xffffff : 0xff3df0); }
      return;
    }
    if (P.atk > 0) P.atk -= dt;                   // 저격 — 공격력 · 간격 · 넉백 = 저격수 · 사거리 = 핵
    const z = live ? chTcSnPick(M) : null; if (z !== P.tg) { P.tg = z; P.lock = 0; }
    if (!z) { P.lz.visible = false; return; }
    P.lock += dt; const dx = z.foot.x - ax, dz = z.foot.z - az, d = Math.hypot(dx, dz) || 1;
    P.gun.rotation.y = -Math.atan2(dz, dx);   // 그림 받침이 공장 회전을 이미 되돌려 놨다
    P.lz.visible = true; P.lz.position.set(ax + dx / 2, 0.5, az + dz / 2); P.lz.rotation.y = -Math.atan2(dz, dx); P.lz.scale.set(d, 1, 0.09); P.lz.material.opacity = 0.7 + 0.25 * Math.sin(clock * 20);
    if (P.atk <= 0 && P.lock >= 0.7) { const b = M.body, f = [b.sniper, b.police, b.robot, b.military, b.soldier], fx = b.foot.x, fz = b.foot.z;   // 공장 몸이 저격수처럼 쏜다 (총구 자리 = 보호 터렛)
      b.sniper = true; b.police = true; b.robot = false; b.military = true; b.soldier = false; b.foot.x = ax; b.foot.z = az;
      try { shoot(b, z); } finally { [b.sniper, b.police, b.robot, b.military, b.soldier] = f; b.foot.x = fx; b.foot.z = fz; b.recoilT = -1; }
      P.atk = HIT_EVERY * 4; }
  }
'''
between("  /* ── c1515: 타입 C — 팔각형 맵 · 꼭짓점마다 이동 공장", "  function chTcSetup() {", CORE)

SETUP = r'''  function chTcSetup() {
    me.foot.set(0, 0, 0); me.px = 0; me.pz = 0; me.space = null; explored.fill(1); mmDirty = true;   // 가운데에서 시작 · 지도는 처음부터 다 보인다
    chB = { tc: true, base: { x0: -CH_TC_L, z0: -CH_TC_L, x1: CH_TC_L, z1: CH_TC_L }, inside: [], cores: [], cz: 0, entered: false, inN: () => false, T: 0, lim: 0, zi: 0, hold: false, sqT: 0, sqN: 0, def: [], mk: [], act: true, actT: 0, sh: [], made: [], hT: 0, hP: { x: 0, z: 0 }, fx: [], gas: [], meat: [], skLog: [] };   /* c1527: 핵 기술 · 방패 로봇 코드가 쓰는 묶음 (타입 B 보스 진행은 안 돈다) */
    chC = { T: 0, fac: [], q: [], sp: 0, dn: 0, last: null, sh: [], hw: [], sh2: [], fx: [], dr: [], bq: chTcShuf(['b', 'j', 'h']) /* 중간 보스 순서 — 판마다 랜덤 */ };
    { const K = chTcShuf(['snipe', 'meat', 'taser', 'wave']); for (let i = 0; i < 4; i++) chC.fac.push(chTcMachine(i, K[i])); }   // 보호 터렛 4종 — 어느 공장에 뭐가 붙는지도 판마다 랜덤
'''
between("  function chTcSetup() {", "    { const a0 = Math.random() * Math.PI * 2, R = me.sense + 0.6;   /* c1526: 시작 훈련병 3", SETUP)

rep("function chTcPut(M, k, n) { const [x0, z0] = chTcW(M, CH_TC_FAC_S / 2 + 0.7, 0),", "function chTcPut(M, k, n) { const [x0, z0] = chTcW(M, CH_TC_FAC_S / 2 + 1.9 /* c1527: 출구 터렛 사이를 지나 방패 로봇 사이에서 */, 0),")

GONE = r'''  function chTcFacGone(M) {                     // 공장 파괴 — 1 · 2 · 3번째에 중간 보스 하나 (건바이크 · 건잭 · 곡사포, 순서는 판마다 랜덤) · 남은 공장 중 부서진 공장에서 가장 먼 곳(같으면 랜덤) 앞에서 나온다
    const L = chC.fac.filter((q) => !q.dead), u = chC.bq[chC.dn - 1]; if (!L.length || !u) return;
    let far = -1, F = []; for (const q of L) { const d = Math.hypot(q.x - M.x, q.z - M.z); if (d > far + 1e-4) { far = d; F = [q]; } else if (d > far - 1e-4) F.push(q); }
    const Q = F[Math.floor(Math.random() * F.length)], [x, z] = chTcW(Q, CH_TC_FAC_S / 2 + 3.6, 0);   // 방패 로봇 줄 앞
    if (u === 'b') chBossSpawn({ at: [x, z] }, 'gbike'); else if (u === 'j') chTcJack(x, z).mopHunt = true; else chTcHow(x, z);
    Q.pop = 0.6;
  }
  function chTcTick(dt) {
    if (!chC) return; const C = chC;
    if (CH_TBG && me) { me.hp = me.maxHp; me.knockT = 0; me.stunT = 0; }   // 무적 테스트
    const live = !chSf.won && !chRunOver;
    if (live) { C.T += dt; chB.actT += dt; }
    const D = CH_TC_D0 + (CH_TC_D1 - CH_TC_D0) * Math.min(1, C.T / CH_TC_MOVE), mv = live && C.T < CH_TC_MOVE, spd = (CH_TC_D0 - CH_TC_D1) / CH_TC_MOVE;   // 3분 동안 굴러와 큰 사각형 바깥선에 등을 대고 선다
    if ((chB.hT -= dt) <= 0) { chB.hT = 0.4; chTbHorde(); }
    for (const M of C.fac) {
      if (M.dead) { if (!M.gone) { M.gone = true; C.dn++; C.q = C.q.filter((q) => q !== M); chTcFacEnd(M); chTcFacGone(M); chTcDrop(M.x, M.z, true) /* 공장 — 무기 하나 확정 */; } continue; }
      const b = M.body; M.x = -M.ux * D; M.z = -M.uz * D; b.foot.x = M.x; b.foot.z = M.z; b.vel.set(0, 0);
      for (const t of M.tur) if (t.kind === 'citizen' && t.hp > 0) { const [tx, tz] = chTcW(M, t.tcLx, t.tcLz); t.foot.x = tx; t.foot.z = tz; t.pin = [tx, tz]; }   // 출구 옆 터렛도 같이
      M.g.position.x = M.x + (mv ? rand(-0.025, 0.025) : 0); M.g.position.z = M.z + (mv ? rand(-0.025, 0.025) : 0);   // 덜컹덜컹
      if (mv) M.roll = (M.roll + dt * spd * 2.5) % 0.18; for (const tr of M.wh) tr.forEach((m, j) => { m.position.x = -0.63 + j * 0.18 + M.roll; m.visible = m.position.x < 0.66; });
      const hot = M.pop > 0, bl = Math.sin(clock * (hot ? 14 : 4)) > 0;
      M.light[0].material.opacity = bl ? 1 : 0.15; M.light[1].material.opacity = bl ? 0.15 : 1;   // 경고등 번갈아
      M.vent.forEach((m, j) => { m.material.opacity = 0.55 + 0.45 * Math.sin(clock * (hot ? 16 : 7) + j * 1.7 + M.i); });   // 환기구 불빛이 일렁인다
      M.ndl.rotation.y = 0.9 + 0.35 * Math.sin(clock * 11 + M.i) + (hot ? 0.5 : 0);   // 압력계 바늘
      M.glow.material.opacity = hot ? 1 : 0.3 + 0.12 * Math.sin(clock * 3 + M.i); if (hot) M.pop -= dt;
      if (live && (M.sm -= dt) <= 0) { M.sm = hot ? 0.07 : mv ? 0.16 : 0.3; for (const [px, pz] of M.stk) { const [wx, wz] = chTcW(M, px, pz); puff(wx + rand(-0.06, 0.06), 0.9, wz, hot ? 0xf4f4f4 : mv ? 0x9a9a9a : 0xbdbdbd, 0.4, hot ? 1.7 : 1.3, hot ? 0.8 : 1.0, rand(-0.3, 0.3), hot ? rand(2.2, 3.0) : rand(1.4, 2.2), rand(-0.3, 0.3), hot ? 0.7 : 0.5); } }   // 굴뚝 — 늘 연기 · 출동할 땐 더 진하고 빠르게
      if (mv && (M.ds -= dt) <= 0) { M.ds = 0.22; for (const sz of [-1, 1]) { const [wx, wz] = chTcW(M, -CH_TC_FAC_S / 2 * 0.55 - 0.8, sz * (CH_TC_FAC_S / 2 + 0.44)); puff(wx + rand(-0.1, 0.1), 0.15, wz + rand(-0.1, 0.1), 0xb9ad96, 0.3, 0.9, 0.7, -M.ux * 0.5, 0.25, -M.uz * 0.5, 0.35); } }   // 뒷바퀴 흙먼지
      chTcPtTick(M, dt, live);
    }
    chTbShSync(); chTbFxTick(dt); chTbMeatTick(dt);   // 방패 로봇 체력 · 보호 터렛 기술 연출
    if (C.dn >= 4 && !chSf.won && !chRunOver) chSf.won = true;   // 공장 4곳을 다 부쉈다 — 클리어
    if (live) { const L = C.fac.filter((M) => !M.dead);
      if (L.length && (C.sp -= dt) <= 0) {   // 공장 하나 40초 주기 — 살아 있는 공장이 나눠 갖는다 (넷이면 10초 · 부서질 때마다 조금씩 길어진다) · 한 바퀴마다 순서 랜덤 (바퀴가 넘어갈 때 같은 공장이 연달아 안 나오게)
        if (!C.q.length) { C.q = chTcShuf(L.slice()); if (C.q.length > 1 && C.q[0] === C.last) { const j = 1 + Math.floor(Math.random() * (C.q.length - 1)); [C.q[0], C.q[j]] = [C.q[j], C.q[0]]; } }
        const M = C.q.shift(); C.last = M; chTcDispatch(M);
        C.sp += (CH_TC_CD - CH_TC_CD_DN * C.dn) / L.length * (C.T < CH_TC_EARLY ? 0.8 : 1.1) /* c1525: 처음 30초 20% 빠르게 · 뒤 10% 느리게 */; } }
    { const al = (c) => c.kind === 'citizen' && c.hp > 0 && !isZombie(c) && bodies.includes(c);   /* c1519: 중간 보스 드롭 — 죽은 자리에 무기 */
      for (let i = C.dr.length - 1; i >= 0; i--) { const d = C.dr[i]; if (al(d.c)) continue; C.dr.splice(i, 1); chTcDrop(d.c.foot.x, d.c.foot.z, d.w); } }
'''
between("  function chTcFacGone(M) {                     // 공장 파괴 보너스", "    for (let i = C.sh2.length - 1; i >= 0; i--) if (chTcHwFly(C.sh2[i], dt)) C.sh2.splice(i, 1);   // 곡사포 포탄", GONE)

rep("const [bx, bz] = chTcW(M, CH_TC_FAC_S / 2 + 0.2, (i - (F.length - 1) / 2) * 0.9), c = chTcGun(bx, bz, t);", "const [bx, bz] = chTcW(M, CH_TC_FAC_S / 2 + 1.3, (i - (F.length - 1) / 2) * 0.9), c = chTcGun(bx, bz, t);")

pathlib.Path('c1527_patch.py').write_text('C1527_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
