import pathlib, re
s = pathlib.Path('c1066.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b) if n == 1 else (a, b, n))
def line(anchor):
    assert s.count(anchor) == 1, (anchor[:90], s.count(anchor))
    i = s.index(anchor); a = s.rfind('\n', 0, i) + 1; b = s.find('\n', i); return s[a:b]
def subs(anchor, pairs):
    L = line(anchor); N = L
    for x, y in pairs:
        assert N.count(x) == 1, (anchor[:60], x[:80], N.count(x)); N = N.replace(x, y)
    rep(L, N)
def sub(anchor, x, y): subs(anchor, [(x, y)])

# c1067: 단락 열기(출동 가속 · 로봇 섞임) 없앰 → 팀 Z
rep("chDispT -= dt * chZoneHeat() /* c1063 */;", "chDispT -= dt;")
rep("(chPolN += (chZoneHeat(), 0.2 + 0.3 * chHeatT) /* c1065: 단락 열기 — 10명 중 2 → 5 */", "(chPolN += 0.2")
TZ = r'''
  // ── c1067: 팀 Z — 내 단락 보물상자 70% 파괴 → 그 수의 70%만큼 팀 (바리케이트 3 부채꼴 + 군인 3 + 진압 로봇 2). 속도 = 나의 2/10 · 나·동료가 안 볼 때만 스폰 · 이동 · 회전 ──
  let chTz = { zones: {}, teams: [], fAt: -9, F: null }; const chTzQ = [];
  const CH_TZ_R = 2.5, CH_TZ_A = 0.62, CH_TZ_CELL = 2, CH_TZ_HOLD = 6;
  function chTzFrac(zi) { let n = 0, d = 0; const L = [];
    for (const B of buildings) { if (B.parent || !(B.safe || B.done)) continue; const bz = B.zone >= 0 ? B.zone : chZoneAt((B.x0 + B.x1) / 2, (B.z0 + B.z1) / 2); if (bz !== zi) continue; n++; L.push(B); if (B.done) d++; }
    return { n, d, L }; }
  const chTzSeen = (x, z, r) => onView(x, z, r) || zombies.some((zb) => !zb.dead && Math.hypot(zb.foot.x - x, zb.foot.z - z) < (zb.sense || SIGHT) + r);
  const chTzFree = (x, z, m) => !spaceOf(x, z) && !chNearRiver(x, z, m) && chTzClear(x, z, m);
  function chTzClear(x, z, m) { for (const B of chBNear(x - m, z - m, x + m, z + m, chTzQ)) if (!(x <= B.x0 - m || x >= B.x1 + m || z <= B.z0 - m || z >= B.z1 + m)) return false; return true; }
  function chTzHome(B) {                       // 보물상자 건물 정문 바깥 3~6칸 — 문 바로 앞은 피한다
    const D = B.front || (B.locks || [])[0] || (B.doors || [])[0], cx = (B.x0 + B.x1) / 2, cz = (B.z0 + B.z1) / 2;
    let nx = 0, nz = 0, px = cx, pz = cz;
    if (D) { px = D.cx; pz = D.cz; nx = D.side === 'e' ? 1 : D.side === 'w' ? -1 : 0; nz = D.side === 's' ? 1 : D.side === 'n' ? -1 : 0; }
    if (!nx && !nz) { const dx = me.foot.x - cx, dz = me.foot.z - cz; if (Math.abs(dx) * (B.z1 - B.z0) > Math.abs(dz) * (B.x1 - B.x0)) { nx = Math.sign(dx) || 1; px = nx > 0 ? B.x1 : B.x0; pz = cz; } else { nz = Math.sign(dz) || 1; pz = nz > 0 ? B.z1 : B.z0; px = cx; } }
    const fit = (x, z) => { const T = { x, z, f: Math.atan2(me.foot.z - z, me.foot.x - x), a: CH_TZ_A }; return chTzFit(T); };
    for (let d = 4; d <= 12; d += 1) for (const s of [0, 1.5, -1.5, 3, -3, 4.5, -4.5]) { const x = px + nx * d + nz * s, z = pz + nz * d + nx * s; if (chTzFree(x, z, 2.2) && fit(x, z)) return { x, z }; }
    for (let d = 3; d <= 16; d += 1) for (let a = 0; a < 6.28; a += 0.4) { const x = px + Math.cos(a) * d, z = pz + Math.sin(a) * d; if (chTzFree(x, z, 1.4) && fit(x, z)) return { x, z }; }
    for (let d = 3; d <= 14; d += 1) for (let a = 0; a < 6.28; a += 0.5) { const x = px + Math.cos(a) * d, z = pz + Math.sin(a) * d; if (chTzFree(x, z, 1.4)) return { x, z }; }
    return { x: px + nx * 4, z: pz + nz * 4 };
  }
  function chTzTrigger(zi) {
    const { n, d, L } = chTzFrac(zi); if (!n || d / n < 0.7 - 1e-9) return;
    chTz.zones[zi] = true; const k = Math.max(1, Math.round(n * 0.7)), pick = [];
    let far = null, fd = -1; for (const B of L) { const q = Math.hypot((B.x0 + B.x1) / 2 - me.foot.x, (B.z0 + B.z1) / 2 - me.foot.z); if (q > fd) { fd = q; far = B; } }
    if (far) pick.push(far);
    while (pick.length < Math.min(k, L.length)) { let bb = null, bd = -1;   // 가장 먼 점 고르기 — 고르게
      for (const B of L) { if (pick.includes(B)) continue; const cx = (B.x0 + B.x1) / 2, cz = (B.z0 + B.z1) / 2; const q = Math.min(...pick.map((P) => Math.hypot((P.x0 + P.x1) / 2 - cx, (P.z0 + P.z1) / 2 - cz))); if (q > bd) { bd = q; bb = B; } }
      pick.push(bb); }
    for (let i = 0; i < k; i++) { const h = chTzHome(pick[i % pick.length]); chTz.teams.push({ home: h, x: h.x, z: h.z, f: 0, a: CH_TZ_A, cars: [], men: [], up: false, zi }); }
  }
  function chTzPlace(T) {                      // 팀 모양 그대로 옮긴다 (바리케이트 부채꼴 · 뒤에 사람)
    const ux = Math.cos(T.f), uz = Math.sin(T.f), vx = -uz, vz = ux;
    T.cars.forEach((car, i) => { if (car.wreck) return; const a = T.f + (i - 1) * T.a, x = T.x + Math.cos(a) * CH_TZ_R, z = T.z + Math.sin(a) * CH_TZ_R, h = a + Math.PI / 2;
      car.x = x; car.z = z; car.h = h; car.vx = car.vz = 0; car.foot.set(x, 0, z); if (car.obj) car.obj.foot.set(x, 0, z); car.g.position.set(x, 0.05, z); car.g.rotation.y = -h; });
    for (const c of T.men) { if (!chTzLive(c)) continue; const x = T.x + ux * c.tzU + vx * c.tzV, z = T.z + uz * c.tzU + vz * c.tzV;
      c.foot.x = x; c.foot.z = z; c.px = x; c.pz = z; if (c.vel) c.vel.set(0, 0); }
  }
  const chTzLive = (c) => c.kind === 'citizen' && !c.dead && chExists(c);
  const CH_TZ_MEN = [['sg', 0.2, -0.85], ['sg', 0.2, 0.85], ['soldier', -1.3, -1.5], ['soldier', -1.3, 0], ['soldier', -1.3, 1.5]];   // 진압 로봇이 앞 · 군인이 그 뒤
  function chTzSpawn(T) {
    T.x = T.home.x; T.z = T.home.z; T.f = Math.atan2(me.foot.z - T.z, me.foot.x - T.x); T.a = CH_TZ_A; T.up = true; T.cars = []; T.men = [];
    for (let i = 0; i < 3; i++) { const car = chParked(T.x, T.z, 0, true); car.tz = T; T.cars.push(car); }
    chNoMix = true;
    for (const [t, u, v] of CH_TZ_MEN) { const c = addCitizen(T.x, T.z, square(T.x, T.z), t === 'sg' ? 'police' : 'soldier'); if (t === 'sg') chMakeSg(c);
      c.tz = T; c.tzU = u; c.tzV = v; c.fixed = true; c.noLure = true; c.met = true; c.sleep = false; T.men.push(c); }
    chNoMix = false;
    chTzFit(T); chTzPlace(T);
  }
  function chTzOk(T, x, z, f, a) {             // 그 자리 · 방향 · 펼침으로 놓을 수 있나 (건물 · 강에 안 걸리게)
    const ux = Math.cos(f), uz = Math.sin(f), vx = -uz, vz = ux;
    for (let i = 0; i < 3; i++) { const q = f + (i - 1) * a; if (!chTzFree(x + Math.cos(q) * CH_TZ_R, z + Math.sin(q) * CH_TZ_R, 0.9)) return false; }
    for (const [, u, v] of CH_TZ_MEN) if (!chTzFree(x + ux * u + vx * v, z + uz * u + vz * v, 0.5)) return false;
    return true;
  }
  function chTzFit(T) { for (const a of [CH_TZ_A, 0.42, 0.25, 0.12]) if (chTzOk(T, T.x, T.z, T.f, a)) { T.a = a; return true; } return false; }
  function chTzField() {                       // 나까지 길 거리 (2칸 격자 BFS — 건물 · 강을 돌아서)
    const pts = [[me.foot.x, me.foot.z]].concat(chTz.teams.filter((T) => T.up).map((T) => [T.x, T.z]));
    const x0 = Math.min(...pts.map((p) => p[0])) - 24, z0 = Math.min(...pts.map((p) => p[1])) - 24, x1 = Math.max(...pts.map((p) => p[0])) + 24, z1 = Math.max(...pts.map((p) => p[1])) + 24;
    const W = Math.ceil((x1 - x0) / CH_TZ_CELL), H = Math.ceil((z1 - z0) / CH_TZ_CELL); if (W * H > 200000) return null;
    const D = new Float32Array(W * H).fill(1e9), ok = new Uint8Array(W * H), Q = new Int32Array(W * H);
    const at = (x, z) => { const c = Math.floor((x - x0) / CH_TZ_CELL), r = Math.floor((z - z0) / CH_TZ_CELL); return c >= 0 && r >= 0 && c < W && r < H ? r * W + c : -1; };
    for (let r = 0; r < H; r++) for (let c = 0; c < W; c++) { const x = x0 + (c + 0.5) * CH_TZ_CELL, z = z0 + (r + 0.5) * CH_TZ_CELL; ok[r * W + c] = chTzFree(x, z, 1.0) ? 1 : 0; }
    const s = at(me.foot.x, me.foot.z); if (s < 0) return null; let qh = 0, qt = 0; D[s] = 0; Q[qt++] = s; ok[s] = 1;
    while (qh < qt) { const i = Q[qh++], c = i % W, r = (i - c) / W;
      for (let dr = -1; dr <= 1; dr++) for (let dc = -1; dc <= 1; dc++) { if (!dr && !dc) continue; const cc = c + dc, rr = r + dr; if (cc < 0 || rr < 0 || cc >= W || rr >= H) continue; const j = rr * W + cc; if (!ok[j]) continue;
        if (dr && dc && (!ok[r * W + cc] || !ok[rr * W + c])) continue; const nd = D[i] + (dr && dc ? 1.414 : 1) * CH_TZ_CELL; if (nd < D[j]) { D[j] = nd; Q[qt++] = j; } } }
    return { D, ok, W, H, x0, z0, at };
  }
  function chTzCost(F, T, x, z) {              // 길 거리 + 다른 팀과 겹침 벌점 (거리 · 나에게서 본 방향 둘 다) — 길목을 나눠 맡는다
    const i = F.at(x, z); if (i < 0 || !F.ok[i] || F.D[i] >= 1e9) return Infinity;
    let p = 0; const ba = Math.atan2(z - me.foot.z, x - me.foot.x), dm = Math.hypot(x - me.foot.x, z - me.foot.z);
    for (const O of chTz.teams) { if (O === T || !O.up) continue; const d = Math.hypot(O.x - x, O.z - z); p += 14 * Math.exp(-(d * d) / 80);
      let da = Math.abs(Math.atan2(O.z - me.foot.z, O.x - me.foot.x) - ba); if (da > Math.PI) da = 2 * Math.PI - da; const k = Math.min(dm, Math.hypot(O.x - me.foot.x, O.z - me.foot.z)) / 10; p += 6 * k * Math.exp(-(da * da) / 0.18); }
    return F.D[i] + p;
  }
  function chTzTick(dt) {
    if (!CH_RUN || !me || !isZombie(me)) return;
    const zi = chZoneAt(me.foot.x, me.foot.z); if (zi >= 0 && !chTz.zones[zi] && (chTz.chk = (chTz.chk || 0) - dt) <= 0) { chTz.chk = 0.5; chTzTrigger(zi); }
    if (!chTz.teams.length) return;
    if (clock - chTz.fAt > 0.6 || clock < chTz.fAt) { chTz.fAt = clock; chTz.F = chTzField(); }
    const F = chTz.F, sp = me.speed * 0.2;
    for (const T of chTz.teams) {
      if (T.up) { T.men = T.men.filter(chTzLive); for (const c of T.men) if (c.state !== 'held') c.fixed = true;
        if (!T.men.length) { T.up = false; for (const car of T.cars) car.tz = null; T.cars = []; } }   // 인원 전멸 → 바리케이트는 그 자리에 두고 다시 스폰 대기
      if (!T.up) { if (!chTzSeen(T.home.x, T.home.z, 4)) chTzSpawn(T); continue; }
      if (chTzSeen(T.x, T.z, CH_TZ_R + 1.5) || T.men.some((c) => c.state === 'held')) continue;   // 보이면 이동 · 회전 멈춤
      const want = Math.atan2(me.foot.z - T.z, me.foot.x - T.x); let df = want - T.f; df = Math.atan2(Math.sin(df), Math.cos(df));
      const f2 = T.f + Math.sign(df) * Math.min(Math.abs(df), 1.2 * dt);
      let nx = T.x, nz = T.z;
      if (F && Math.hypot(me.foot.x - T.x, me.foot.z - T.z) > CH_TZ_HOLD) {
        const c0 = chTzCost(F, T, T.x, T.z); let bx = 0, bz = 0, bc = c0;
        for (let k = 0; k < 16; k++) { const a = k * Math.PI / 8, x = T.x + Math.cos(a) * CH_TZ_CELL, z = T.z + Math.sin(a) * CH_TZ_CELL, c = chTzCost(F, T, x, z); if (c < bc - 0.05) { bc = c; bx = Math.cos(a); bz = Math.sin(a); } }
        if (bx || bz) { nx = T.x + bx * sp * dt; nz = T.z + bz * sp * dt; }
      }
      const ox = T.x, oz = T.z, of = T.f, oa = T.a; T.x = nx; T.z = nz; T.f = f2;
      const ok0 = chTzOk(T, ox, oz, of, 0.12);   // 지금 자리가 이미 좁으면(끼었으면) 빠져나가는 걸음은 막지 않는다
      if (!chTzFit(T)) { T.f = of; T.a = oa; if (!chTzFit(T)) { if (ok0) { T.x = ox; T.z = oz; T.f = f2; if (!chTzFit(T)) { T.f = of; T.a = oa; } } else T.a = 0.12; } }
      chTzPlace(T);
    }
  }
  window.__tz = () => chTz;   // 테스트용
'''
rep("  let chHeatC = 1, chHeatAt = -9, chHeatT = 0;", TZ + "  let chHeatC = 1, chHeatAt = -9, chHeatT = 0;")
rep("if (CHAPTER) chDispatchTick(dt);   // c46", "if (CHAPTER) chDispatchTick(dt);   // c46\n    if (CHAPTER) chTzTick(dt);   // c1067")

pathlib.Path('c1067_patch.py').write_text('C1067_R = ' + repr(R) + '\n')
print(len(R))
