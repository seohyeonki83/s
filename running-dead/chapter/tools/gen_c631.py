import pathlib
s = pathlib.Path('c630.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))
# c631: 건트럭 — 가려던 쪽으로 1초 넘게 못 움직이면 무조건 반대쪽으로 간다 (꽁무니가 앞이 된다). 그쪽도 1초 막히면 또 반대로. 속도 20% 더 줄임
rep("* (car.gt ? 0.85 : 1)   /* c628: 건트럭 15% 느리게 */", "* (car.gt ? 0.85 * 0.8 : 1)   /* c631: 20% 더 · c628: 건트럭 15% 느리게 */")
i = s.index("  function chGtMove(car, dt, spd) {"); j = s.index("  function chGtDraw(car, dt) {")
rep(s[i:j], r"""  function chGtMove(car, dt, spd) {
    const me0 = isZombie(me) ? me : bodies.find(isZombie);
    if (!me0) { car.tkV = 0; carSteer(car, 0, 0, CAR_ACCEL * dt); return; }
    const R = (car.gtP ? car.gtP.sight : SIGHT) * 0.85, dx = car.x - me0.foot.x, dz = car.z - me0.foot.z, d = Math.hypot(dx, dz) || 1e-3;
    if ((car.gtCk = (car.gtCk || 0) - dt) <= 0) {   // 0.5초마다 얼마나 움직였나 (거의 못 움직이면 막힌 것)
      car.gtCk = 0.5; const mv = car.gtLX === undefined ? 9 : Math.hypot(car.x - car.gtLX, car.z - car.gtLZ); car.gtLX = car.x; car.gtLZ = car.z;
      car.gtSt = mv < spd * 0.5 * 0.3 ? car.gtSt + 1 : 0;
    }
    const go = (wx, wz, fast) => { const l = Math.hypot(wx, wz); if (l > 1e-6) { car.gtWX = wx / l; car.gtWZ = wz / l; } const sp = Math.hypot(car.vx, car.vz); car.tkV = spd; carSteer(car, wx, wz, (fast && sp > spd * 1.5 ? 40 : CAR_ACCEL) * dt); chGtHead(car, dt); };
    if (car.gtSt >= 2 && car.gtWX !== undefined) {   // c631: 가려던 쪽으로 1초 못 움직였다 → 무조건 반대쪽으로 (앞뒤가 바뀐다) · 맴도는 방향도 바꾼다
      car.gtPh = 'back'; car.gtT = 1.8; car.gtBX = -car.gtWX; car.gtBZ = -car.gtWZ; car.gtB0X = car.x; car.gtB0Z = car.z; car.gtSt = 0; car.gtDir *= -1; car.tkPh = null;
      car.gtRevN = car.gtRvX !== undefined && Math.hypot(car.x - car.gtRvX, car.z - car.gtRvZ) < 4 ? (car.gtRevN || 0) + 1 : 1; car.gtRvX = car.x; car.gtRvZ = car.z;   // 같은 자리에서 몇 번째 막혔나
      if (car.gtRevN >= 3) car.gtBrkT = clock + 5;   // 같은 자리에서 세 번 막혔다 → 5초 동안은 닿는 벽을 조금씩 부순다
    }
    if (car.gtPh === 'back') {                 // 반대쪽으로 빠져나가기 — 1.8초 또는 5칸 (벽은 타고 미끄러진다)
      if ((car.gtT -= dt) <= 0 || Math.hypot(car.x - car.gtB0X, car.z - car.gtB0Z) >= 5) { car.gtPh = 'orbit'; car.gtSt = 0; car.gtSideT = 2.5; }   // 다시 갈 땐 2.5초 동안 옆으로 비켜 간다 (같은 길로 또 박지 않게)
      else { const v = spd * Math.max(0.5, car.loadK ?? 1); go(car.gtBX * v, car.gtBZ * v); return; }
    }
    if (car.gtPh === 'out') {                  // 빠져나가기 — 내 반대쪽으로 (조금 비스듬히)
      if ((car.gtT -= dt) <= 0 || d > R * 1.1) { car.gtPh = 'orbit'; car.gtSt = 0; car.tkPh = null; }
      else { car.tkPh = 'gtout'; chTankSmoke(car, dt); go(car.gtOx * spd, car.gtOz * spd); return; }   // 뚫고 나간다 — 무리에 느려지지 않는다
    }
    if (d < R * 0.45) { car.gtPh = 'out'; car.gtT = 2.5; const a = Math.atan2(dz, dx) + car.gtDir * 0.5; car.gtOx = Math.cos(a); car.gtOz = Math.sin(a); car.gtSt = 0; return; }   // 너무 안으로 들어왔다
    car.tkPh = null; let wx = 0, wz = 0; const v = spd * (car.loadK ?? 1);
    if (d > R * 1.3) {                         // 멀리 있으면 길을 따라 다가온다 — 가까우면 동료가 나한테 오는 길(흐름), 멀면 구역 길목
      let w = null; if (me0 === me) { cfFresh(); if (cfReady && cfDist(car.x, car.z) < Infinity) w = cfStep({ foot: { x: car.x, z: car.z } }); }
      const r = w || chRoute({ foot: { x: car.x, z: car.z }, laneK: 0 }, me0.foot.x, me0.foot.z), ex = r[0] - car.x, ez = r[1] - car.z, l = Math.hypot(ex, ez) || 1;
      wx = ex / l * v; wz = ez / l * v;
    } else {                                   // 둘레 원을 따라 돈다
      const a = Math.atan2(dz, dx) + car.gtDir * 0.55, tx = me0.foot.x + Math.cos(a) * R, tz = me0.foot.z + Math.sin(a) * R, ex = tx - car.x, ez = tz - car.z, l = Math.hypot(ex, ez) || 1;
      wx = ex / l * v; wz = ez / l * v;
    }
    if ((car.gtSideT = (car.gtSideT || 0) - dt) > 0) { const a = car.gtDir * 1.1, c = Math.cos(a), sn = Math.sin(a), rx = wx * c - wz * sn, rz = wx * sn + wz * c; wx = rx; wz = rz; }   // 옆으로 비켜 간다 (약 63°)
    go(wx, wz, true);
  }
""")
# 벽 부수기: 'back'(반대로 가기) 중에도 오래 막히면 조금씩 — 예전 규칙(밀고 나갈 때 · 오래 막혔을 때)은 그대로
rep("dt * (car.gt ? (car.gtPh === 'out' ? 0.6 : car.gtSt >= 2 ? 0.5 : 0) :", "dt * (car.gt ? (car.gtPh === 'out' ? 0.6 : clock < (car.gtBrkT || 0) ? 0.8 : 0) :   /* c631: 같은 자리에서 세 번 막히면 5초 동안 */")
pathlib.Path('c631_patch.py').write_text('C631_R = ' + repr(R) + '\n')
print(len(R))
