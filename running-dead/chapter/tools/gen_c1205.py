import pathlib
s = pathlib.Path('c1204.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))

# ── 건트럭 (쉬움 보스): 덩치 4분의 1 줄임 (× 0.75) — 보이는 크기 · 충돌 같이 (c1129 와 같은 방식)
#    지붕 기관포도 같은 비율로 줄이고 자리 (짐칸 가운데) 도 같이 당긴다. 서 있는 터렛은 그대로.
rep("car.kw = CH_TK_K * 0.8 * 0.9; car.kl = CH_TK_KL * 0.8 * 0.9 /* c1129: 덩치 · 충돌 10% ↓ */;",
    "car.kw = CH_TK_K * 0.8 * 0.9 * 0.75; car.kl = CH_TK_KL * 0.8 * 0.9 * 0.75 /* c1205: 덩치 · 충돌 4분의 1 ↓ */ /* c1129: 덩치 · 충돌 10% ↓ */;")
rep("CH_GT_BACK = 0.45;", "CH_GT_BACK = 0.45 * 0.75 /* c1205 */;")
rep("(car.gt ? 0.8 * 0.9 : 1)", "(car.gt ? 0.8 * 0.9 * 0.75 /* c1205: 그림도 4분의 1 ↓ */ : 1)", 2)   # 그림 크기 (car.g) — 충돌 (kw · kl) 과 따로 적혀 있다
rep("tz = -CH_GT_BACK / (CH_TK_K * 0.8 * 0.9);", "tz = -CH_GT_BACK / (CH_TK_K * 0.8 * 0.9 * 0.75 /* c1205 */);")   # 짐칸의 기관포 자리 그림 (차 그림 안 좌표 — 전과 같은 자리)
# 연기 · 먼지가 나오는 자리도 건트럭 크기에 맞춘다 (전엔 장갑차 크기 그대로라 차 밖에서 나왔다)
rep("rx = -fz, rz = fx, hl = CAR_L * CH_TK_KL / 2, hw = CAR_W * CH_TK_K / 2 * 0.85;",
    "rx = -fz, rz = fx, hl = CAR_L * (car.gt ? car.kl : CH_TK_KL) / 2, hw = CAR_W * (car.gt ? car.kw : CH_TK_K) / 2 * 0.85;   /* c1205: 건트럭은 제 크기 */")
rep("dust(car.x + Math.cos(car.h) * CAR_L * CH_TK_KL / 2, car.z + Math.sin(car.h) * CAR_L * CH_TK_KL / 2, 8, 1.2);",
    "dust(car.x + Math.cos(car.h) * CAR_L * (car.gt ? car.kl : CH_TK_KL) / 2, car.z + Math.sin(car.h) * CAR_L * (car.gt ? car.kl : CH_TK_KL) / 2, 8, 1.2);")
rep("if (L.geometry === chTurLeg) t.mesh.remove(L); t.r = BODY * 1.35;",
    "if (L.geometry === chTurLeg) t.mesh.remove(L); t.r = BODY * 1.35 * 0.75; t.halfH = RADIUS * 1.35 * 0.75; t.mesh.scale.setScalar(1.35 * 0.75);   /* c1205: 건트럭 덩치에 맞춰 4분의 1 ↓ */")

# ── 건트럭 민첩 — 제 속도가 안 나면 바로 다른 쪽을 시도한다 (옆으로 꺾기 · 비스듬히 · 반대로 = 후진)
#    전: 가려던 쪽을 막은 좀비 무게만큼 스스로 속도를 줄여 그대로 밀고 갔고 (질질 끌기), 0.5초에 제 속도의 30%도 못 가는 게
#        두 번 (1~1.5초) 이어져야 반대로 빠졌다.
#    후: 0.1초마다 실제로 간 빠르기를 잰다. 제 속도의 70%가 0.3초째 안 나면 8방향 (가려던 쪽에서 45°씩) 가운데
#        벽 · 맵 끝 (산) · 강 · 좀비 무리가 가장 덜 막은 쪽을 골라 2.2칸쯤 (0.6~1.2초) 꺾어 간다 (가속 30 — 보통 14, 도는 빠르기 1.5배).
#        느려진 까닭은 안 가린다 (실제로 간 거리로 잰다) — 좀비 무리 · 벽 · 맵 끝 · 다른 차 모두.
#        꺾어 가기가 끝난 자리에서 원래 길이 아직 막혀 있으면 서지 않고 바로 다음 쪽을 고른다.
#        안 되던 쪽은 1.5초 동안 뒤로 미룬다. 꺾은 쪽에 맞춰 맴도는 방향도 바꾼다 (왔다 갔다 하지 않게).
#        멀리서 다가오는 중 (둘레 1.3배 밖) 에도 똑같이 꺾는다. 다만 꺾은 뒤 '원래 길이 트였나' 는 무리만 본다 (벽은 길 찾기가 맡는다 — 건물을 뚫어야 올 수 있는 길도 있어서).
#        벽에 닿은 채 같은 자리 (4칸) 에서 4초 넘게 여섯 번 꺾었으면 5초 동안 닿는 벽을 부순다 (갇혔을 때 — 전의 '세 번 막히면' 과 같은 뜻).
#        꺾을 쪽을 고를 때 건물 안 (열린 문 · 뚫린 벽 너머) 은 막힌 쪽으로 친다 — 작아진 차가 문으로 들어가 건물 안에서 맴돌지 않게.
#        내 둘레를 맴도는 중엔 가려는 쪽 1.2칸 앞이 건물 안이면 닿기 전에 꺾는다 (벽에 박고 나서 꺾지 않게 · 열린 문으로 안 들어가게).
#        벽을 부수는 중엔 '들이받는다 → 온 쪽으로 0.5초 물러난다 → 다시 들이받는다' (벽 앞에 서서 밀지 않는다).
#        그래도 건물 안에 3초 넘게 있으면 (차 한가운데가 건물 네모 안) 나갈 때까지 벽 부수기를 켠다. 벽을 부수는 동안엔 벽을 '막힌 쪽' 으로 안 친다
#        (피해 다니면 영영 못 뚫는다 — 가려던 쪽 벽을 들이받고, 속도가 죽으면 꺾었다가, 다시 들이받는다. 벽은 닿은 뒤 1.2초까지 피해가 쌓인다).
rep("    const go = (wx, wz, fast) => { const l = Math.hypot(wx, wz); if (l > 1e-6) { car.gtWX = wx / l; car.gtWZ = wz / l; } const sp = Math.hypot(car.vx, car.vz); car.tkV = spd; carSteer(car, wx, wz, (fast && sp > spd * 1.5 ? 40 : CAR_ACCEL) * dt); chGtHead(car, dt); };",
    "    const go = (wx, wz, fast, snap) => { const l = Math.hypot(wx, wz); if (l > 1e-6) { car.gtWX = wx / l; car.gtWZ = wz / l; } const sp = Math.hypot(car.vx, car.vz); car.tkV = spd; carSteer(car, wx, wz, (snap ? CH_GT_SNAP /* c1205 */ : fast && sp > spd * 1.5 ? 40 : CAR_ACCEL) * dt); chGtHead(car, dt * (snap ? 1.5 : 1)); };")
rep("    if (car.gtPh === 'back') {                 // 반대쪽으로 빠져나가기 — 1.8초 또는 5칸 (벽은 타고 미끄러진다)",
    """    {                                          // c1205: 민첩 — 0.1초마다 실제로 간 빠르기를 본다
      if ((car.gtAk = (car.gtAk || 0) + dt) >= 0.1) {
        const v1 = car.gtAX === undefined ? spd : Math.hypot(car.x - car.gtAX, car.z - car.gtAZ) / car.gtAk; car.gtAX = car.x; car.gtAZ = car.z; car.gtAk = 0;
        if (car.gtWX !== undefined) { if (car.gtA0X !== undefined && car.gtWX * car.gtA0X + car.gtWZ * car.gtA0Z < 0.7 && (car.gtV1 === undefined || car.gtV1 >= spd * 0.7)) car.gtAgG = clock + 0.3; car.gtA0X = car.gtWX; car.gtA0Z = car.gtWZ; }   // 제 속도로 가다가 가려는 쪽이 45° 넘게 바뀌었다 → 속도가 붙을 0.3초는 봐준다 (못 가고 있는데 가려는 쪽만 왔다 갔다 하는 건 안 봐준다 — 둘레 경계 · 건물 모서리)
        car.gtV1 = v1;
        car.gtSlow = clock < (car.gtAgG || 0) || v1 >= spd * (car.gtPh === 'dodge' ? 0.35 : 0.7) ? 0 : (car.gtSlow || 0) + 1;
        if (car.gtPh === 'dodge') car.gtBK = chGtLoadK(car, car.gtBX, car.gtBZ, chGtNear(car), true);   // 꺾어 가는 쪽 길을 막은 무게 (차 머리가 아직 덜 돌았어도 가는 쪽으로 잰다)
        { const inB = chGtInB(car.x, car.z);
          if (!inB) car.gtInB = null; else { if (car.gtInB !== inB || clock < car.gtInT) { car.gtInB = inB; car.gtInT = clock; } if (clock - car.gtInT >= 3) car.gtBrkT = Math.max(car.gtBrkT || 0, clock + 1); } }   // 건물 안에 3초 넘게 들어와 있다 (문 · 뚫린 벽으로 들어왔는데 나갈 길을 못 찾는다) → 나갈 때까지 벽을 들이받아 부순다 (안에서 맴돌지 않게)
        if (!car.gtInB && d <= R * 1.3 && car.gtPh !== 'dodge' && car.gtPh !== 'back' && car.gtPh !== 'out' && car.gtWX !== undefined && clock >= (car.gtBrkT || 0) && chGtInB(car.x + car.gtWX * 1.2, car.z + car.gtWZ * 1.2)) car.gtSlow = 9;   // 맴도는 길이 건물 안으로 들어간다 (벽 · 열린 문) → 닿기 전에 꺾는다 (멀리서 다가오는 길은 길 찾기에 맡긴다)
      }
      if (car.gtSlow >= (car.gtPh === 'dodge' || (car.loadK ?? 1) < 0.7 || (car.gtWallT !== undefined && clock - car.gtWallT < 0.12 && clock >= car.gtWallT) ? 2 : 3) && car.gtWX !== undefined) {   // 제 속도의 70%가 0.3초째 안 난다 (무리에 눌렸거나 벽에 닿은 게 분명하면 0.2초 · 꺾어 가는 중엔 35% · 0.2초) → 다른 쪽
        car.gtSlow = 0; (car.gtBad = car.gtBad || [0, 0, 0, 0, 0, 0, 0, 0])[Math.round(Math.atan2(car.gtWZ, car.gtWX) / (Math.PI / 4)) & 7] = clock + 1.5;   // 안 되던 쪽은 1.5초 동안 뒤로 미룬다
        if (car.gtWallT !== undefined && clock - car.gtWallT < 0.3 && clock >= car.gtWallT) {   // 벽에 닿은 채 같은 자리에서 자꾸 꺾는다 = 갇혔다 → 5초 동안 닿는 벽을 부순다
          if (car.gtAnX === undefined || Math.hypot(car.x - car.gtAnX, car.z - car.gtAnZ) > 4 || clock - car.gtAnT > 12 || clock < car.gtAnT) { car.gtAnX = car.x; car.gtAnZ = car.z; car.gtAnT = clock; car.gtAnN = 1; }
          else if (++car.gtAnN >= 6 && clock - car.gtAnT >= 4) { car.gtBrkT = clock + 5; car.gtAnX = undefined; }
        }
        if (clock < (car.gtBrkT || 0) && car.gtWallT !== undefined && clock - car.gtWallT < 0.3 && clock >= car.gtWallT) { car.gtPh = 'dodge'; car.gtT = 0.5; car.gtBX = -car.gtWX; car.gtBZ = -car.gtWZ; car.gtBK = 1; car.gtAgG = clock + 0.3; car.tkPh = null; }   // 벽을 부수는 중에 들이받았다 → 온 쪽으로 0.5초 물러났다가 다시 들이받는다 (벽은 닿은 뒤 1.2초까지 피해가 쌓인다)
        else chGtDodge(car, spd, R, d, dx, dz, car.gtWX, car.gtWZ, 0);
      }
    }
    if (car.gtPh === 'dodge') {                // c1205: 꺾어 가기 — 2.2칸쯤 (0.6~1.2초 · 무리에 눌려도 제 속도의 절반은 낸다 — 후진과 같게)
      if ((car.gtT -= dt) <= 0) { car.gtPh = 'orbit'; car.gtChk = true; }   // 끝났다 → 원래 가려던 길이 트였나 본다 (맨 아래) · 아니면 또 고른다
      else { const v = spd * Math.max(0.5, car.gtBK ?? 1); go(car.gtBX * v, car.gtBZ * v, false, true); return; }
    }
    if (car.gtPh === 'back') {                 // 반대쪽으로 빠져나가기 — 1.8초 또는 5칸 (벽은 타고 미끄러진다)""")
rep("   // 옆으로 비켜 간다 (약 63°)\n    go(wx, wz, true);\n  }",
    """   // 옆으로 비켜 간다 (약 63°)
    if (car.gtChk) { car.gtChk = false; const l = Math.hypot(wx, wz); if (l > 1e-6 && chGtDodge(car, spd, R, d, dx, dz, wx / l, wz / l, d <= R * 1.3 ? 1 : 2)) { const v2 = spd * Math.max(0.5, car.gtBK ?? 1); go(car.gtBX * v2, car.gtBZ * v2, false, true); return; } }   /* c1205: 꺾어 가기가 끝난 자리 — 원래 길이 아직 막혔으면 서지 않고 바로 다음 쪽으로 */
    go(wx, wz, true);
  }""")
rep("  function chGtMove(car, dt, spd) {\n",
    """  const CH_GT_SNAP = 30, chGtAgA = [], chGtAgB = [], chGtAgQ = [];   // c1205: 꺾을 때 가속 (보통 14) · 임시 목록
  function chGtFree(car, ux, uz) {             // c1205: 그쪽으로 몇 칸까지 벽 · 맵 끝 (산) · 강에 안 걸리나 (0 · 1.2 · 2.4 · 3.6) — 그쪽을 본 자세든 지금 자세든 하나만 되면 간다
    const ha = Math.atan2(uz, ux), m = CAR_W * car.kw / 2 * 2 / 3 * CH_CC + 0.2, brk = clock < (car.gtBrkT || 0); let free = 0;   // brk: 벽을 부수는 중 — 벽은 막힌 것으로 안 친다 (들이받아 뚫는다)
    if (!brk && chGtHit(car, car.x + ux * 0.35, car.z + uz * 0.35, car.h)) return 0;   // 지금 자세 그대로는 그쪽으로 한 발도 못 간다 (모서리에 비스듬히 끼었다 — 돌아설 자리도 없다)
    for (let q = 1.2; q < 3.7; q += 1.2) { const x = car.x + ux * q, z = car.z + uz * q;
      if (!brk && chGtHit(car, x, z, ha) && chGtHit(car, x, z, car.h)) break;
      if (chNearRiver(x, z, CAR_W * car.kw / 3 + 0.2)) break;
      let hill = false; for (const B of chBNear(x - m, z - m, x + m, z + m, chGtAgQ)) {
        if (B.type === 'hill') { if (x > B.x0 - m && x < B.x1 + m && z > B.z0 - m && z < B.z1 + m) { hill = true; break; } }
        else if (!brk && B !== car.gtInB && B.type !== 'jail' && !B.fence && !B.parent && x > B.x0 && x < B.x1 && z > B.z0 && z < B.z1) { hill = true; break; } }   // 건물 안으로는 안 꺾는다 (열린 문 · 뚫린 벽으로 들어가지 않게 — 이미 그 건물 안이면 뺀다)
      if (hill) break; free = q; }
    return free;
  }
  function chGtInB(x, z) { for (const B of chBNear(x, z, x, z, chGtAgQ)) if (B.type !== 'hill' && B.type !== 'jail' && !B.fence && !B.parent && x > B.x0 && x < B.x1 && z > B.z0 && z < B.z1) return B; return null; }   // c1205: 그 점이 들어 있는 건물 (산 · 철창 · 울타리 · 방은 뺀다)
  function chGtNear(car) { const rr = CAR_L * car.kl / 2 * MOVING_K + 4.8; nearIn(zCells, car.x, car.z, rr, chGtAgA); const n0 = chGtAgA.length; nearIn(cCells, car.x, car.z, rr, chGtAgB); for (let i = 0; i < chGtAgB.length; i++) chGtAgA[n0 + i] = chGtAgB[i]; return n0 + chGtAgB.length; }   // c1205: 둘레 몸들 (좀비 · 사람) → chGtAgA
  function chGtLoadK(car, ux, uz, n, touch) {  // c1205: 그쪽 길 (차 폭) 을 막은 몸들 무게 → 낼 수 있는 빠르기 비율 (chCarLoad 와 같은 셈 — 방향만 고른다). 고를 땐 앞 3.2칸을 내다보고, touch: 꺾어 가는 속도는 범퍼에 닿은 몸 (앞 0.9칸) 만
    const hl = CAR_L * car.kl / 2 * MOVING_K, hw = CAR_W * car.kw / 2 * MOVING_K; let load = 0;
    for (let i = 0; i < n; i++) { const b = chGtAgA[i]; if (b.fixed || b.sleep || b.space) continue;
      const dx = b.foot.x - car.x, dz = b.foot.z - car.z, u = dx * ux + dz * uz, v = -dx * uz + dz * ux;
      if (u < hl * 0.4 || u > hl + (touch ? 0.9 : 3.2) || Math.abs(v) > hw + b.r * 0.6 + (touch ? 0 : 0.35)) continue;
      load += chCarW(b) * (u < hl + 1.6 ? 1 : 0.5); }
    return Math.max(0, 1 - load / chCarCap(car));
  }
  function chGtDodge(car, spd, R, d, dx, dz, wx, wz, self) {   // c1205: 8방향 (가려던 쪽 wx, wz 에서 45°씩) 가운데 가장 트인 쪽으로 꺾는다 — self 0: 가려던 쪽은 뺀다 · 1: 가려던 쪽이 트였으면 (무리 · 벽) 그대로 간다 (false) · 2: 무리만 본다 (멀리서 다가오는 길 — 벽은 길 찾기가 맡는다)
    const n = chGtNear(car), sp = Math.hypot(car.vx, car.vz), rk0 = Math.max(-1, Math.min(1, (R - d) / (R * 0.5))), rk = rk0 > 0 ? rk0 * 1.2 : rk0 * 0.5;   // 둘레 안쪽이면 바깥으로 (1.2), 바깥이면 안으로 조금 (0.5 — 무리를 뚫고 다가오진 않는다)
    if (self && chGtLoadK(car, wx, wz, n) >= 0.7 && (self === 2 || chGtFree(car, wx, wz) >= 2.4)) return false;
    let best = -1, bs = -1e9, bx = 0, bz = 0;
    for (let i = self ? 0 : 1; i < 8; i++) { const a = i * Math.PI / 4, c = Math.cos(a), s = Math.sin(a), ux = wx * c - wz * s, uz = wx * s + wz * c;
      const free = chGtFree(car, ux, uz), k = chGtLoadK(car, ux, uz, n);
      let sc = 4 * k * Math.min(1, free / 2.4) + 0.8 * free / 3.6 + rk * (ux * dx + uz * dz) / d + (sp > 0.3 ? 0.4 * (ux * car.vx + uz * car.vz) / sp : 0) + Math.random() * 0.25;
      if (car.gtBad && car.gtBad[Math.round(Math.atan2(uz, ux) / (Math.PI / 4)) & 7] > clock) sc -= 3;   // 방금 해 봤는데 안 되던 쪽
      for (const o of chTanks) if (o !== car && !o.wreck) { const ox = o.x - car.x, oz = o.z - car.z, u = ox * ux + oz * uz; if (u > 0 && u < 4 && Math.abs(-ox * uz + oz * ux) < CAR_W * car.kw * MOVING_K) sc -= 3; }   // 다른 건트럭과 부딪힐 쪽
      if (sc > bs) { bs = sc; best = i; bx = ux; bz = uz; } }
    if (best <= 0) return false;                // 그래도 가려던 쪽이 제일 낫다
    car.gtPh = 'dodge'; car.gtT = Math.max(0.6, Math.min(1.2, 2.2 / spd)) /* 2.2칸쯤 */; car.gtBK = chGtLoadK(car, bx, bz, n, true); car.gtBX = bx; car.gtBZ = bz; car.gtAgG = clock + 0.3; car.gtSlow = 0; car.tkPh = null;
    const t = dx * bz - dz * bx; if (Math.abs(t) > d * 0.3) car.gtDir = t > 0 ? 1 : -1;   // 꺾은 쪽으로 계속 돈다
    return true;
  }
  function chGtMove(car, dt, spd) {
""")

# ── 건트럭 속도 3분의 1 줄임 (× 2/3) — 민첩해진 만큼 (전에는 둔해서 빠르기로 버텼다)
rep("(car.gt ? 0.85 * 0.8 * 0.8 : 1)", "(car.gt ? 0.85 * 0.8 * 0.8 * (2 / 3) /* c1205: 민첩해진 대신 3분의 1 느리게 */ : 1)")

pathlib.Path('c1205_patch.py').write_text('C1205_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
