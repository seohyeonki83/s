import pathlib
s = pathlib.Path('c624.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))

# ── c625: 건트럭 — 구석에 박혀도 빠져나온다 ──
#   ① 앞뒤가 없다: 가는 쪽이 꽁무니에 더 가까우면 돌아서지 않고 꽁무니를 앞세워 간다 (그 뒤로는 그쪽이 앞)
#   ② 막히면(1초 동안 거의 못 움직이면) 지나온 길을 되짚어 6칸쯤 물러나고, 맴도는 방향을 바꾼다. 그래도 바로 또 막히면 전처럼 밀고 나간다 (이때만 벽을 조금씩 부순다)
#   ③ 벽에 걸렸을 때 통째로 멈추지 않는다: 돌지 않고 → 가로만 → 세로만 → 제자리 순으로 되는 만큼만 간다 (벽을 타고 미끄러진다)
rep("      if (car.tkPX !== undefined) { car.x = car.tkPX; car.z = car.tkPZ; car.h = car.tkPH; car.foot.set(car.x, 0, car.z); if (o) o.foot.set(car.x, 0, car.z); }\n",
    "      if (car.tkPX !== undefined) { if (car.gt) chGtSlide(car);   /* c625: 건트럭은 되는 만큼만 간다 */ else { car.x = car.tkPX; car.z = car.tkPZ; car.h = car.tkPH; } car.foot.set(car.x, 0, car.z); if (o) o.foot.set(car.x, 0, car.z); }\n")
rep("(car.load > 0 || clock < car.ldT)) chCarLoad(car, fx, fz);", "(car.load > 0 || clock < car.ldT)) chCarLoad(car, car.gtRev ? -fx : fx, car.gtRev ? -fz : fz);   /* c625: 꽁무니를 앞세워 갈 땐 그쪽을 막은 몸을 센다 */")
rep("        if (mov && u > 0 && sp > 1.5 && Math.abs(v) < hv) chSkid(b, chDt);   // c79: 범퍼에 끌려간다",
    "        if (mov && (car.gtRev ? -u : u) > 0 && sp > 1.5 && Math.abs(v) < hv) chSkid(b, chDt);   // c79: 범퍼에 끌려간다 (c625: 꽁무니가 앞일 땐 꽁무니 쪽)")
i = s.index("  function chGtMove(car, dt, spd) {\n"); j = s.index("  function chGtDraw(car, dt) {")
rep(s[i:j], r"""  const chGtQ = [];
  function chGtHit(car, x, z, h) {             // c625: 그 자세의 차 네모가 벽에 걸치나 (chTankWalls와 같은 판정 — 피해는 안 쌓는다)
    const fx = Math.cos(h), fz = Math.sin(h), hu = CAR_L * car.kl / 2 * 0.92, hv = CAR_W * car.kw / 2 * 0.92, R = hu + hv;
    for (const B of chBNear(x - R, z - R, x + R, z + R, chGtQ)) {
      if (B.type === 'hill' || B.type === 'jail' || x < B.x0 - R || x > B.x1 + R || z < B.z0 - R || z > B.z1 + R) continue;
      for (const sg of B.walls) if (!sg.noBrk && chSegBox(sg, x, z, fx, fz, hu, hv)) return true;
    }
    return false;
  }
  function chGtSlide(car) {                    // c625: 벽에 걸렸다 — 돌지 않고 → 가로만 → 세로만 → 제자리 (되는 만큼만 간다)
    const nx = car.x, nz = car.z, px = car.tkPX, pz = car.tkPZ, ph = car.tkPH;
    car.h = ph;
    if (!chGtHit(car, nx, nz, ph)) { /* 도는 것만 막혔다 */ }
    else if (!chGtHit(car, nx, pz, ph)) car.z = pz;
    else if (!chGtHit(car, px, nz, ph)) car.x = px;
    else { car.x = px; car.z = pz; }
    car.tkPX = car.x; car.tkPZ = car.z; car.tkPH = car.h;
  }
  function chGtHead(car, dt) {                 // c625: 앞뒤가 없다 — 가는 쪽이 꽁무니에 더 가까우면 돌아서지 않고 꽁무니를 앞세운다
    car.rev = true;                            // 머리 돌리기는 여기서 한다 (공용 코드는 앞으로만 돌린다)
    if (Math.hypot(car.vx, car.vz) < 0.3) return;
    let d = Math.atan2(car.vz, car.vx) - car.h; d = Math.atan2(Math.sin(d), Math.cos(d));
    if (Math.abs(d) > Math.PI / 2 * (car.gtRev ? 0.8 : 1.2)) { car.gtRev = true; d = Math.atan2(Math.sin(d - Math.PI), Math.cos(d - Math.PI)); } else car.gtRev = false;   // 한번 바꾸면 쉽게 안 뒤집힌다 (72° · 108°)
    const st = 2.2 * dt, nh = car.h + (Math.abs(d) <= st ? d : Math.sign(d) * st);
    if (!chGtHit(car, car.x, car.z, nh)) car.h = nh;   // 돌다가 벽에 걸리면 이번 걸음엔 안 돈다
  }
  function chGtMove(car, dt, spd) {
    const me0 = isZombie(me) ? me : bodies.find(isZombie);
    if (!me0) { car.tkV = 0; carSteer(car, 0, 0, CAR_ACCEL * dt); return; }
    const R = (car.gtP ? car.gtP.sight : SIGHT) * 0.85, dx = car.x - me0.foot.x, dz = car.z - me0.foot.z, d = Math.hypot(dx, dz) || 1e-3;
    const Tr = car.gtTr || (car.gtTr = []);   // c625: 지나온 길 (0.7칸마다 · 12칸쯤) — 막히면 이 길로 물러난다
    if (car.gtPh !== 'back') { const L = Tr[Tr.length - 1]; if (!L || Math.hypot(car.x - L[0], car.z - L[1]) >= 0.7) { Tr.push([car.x, car.z]); if (Tr.length > 18) Tr.shift(); } }
    if ((car.gtCk = (car.gtCk || 0) - dt) <= 0) {   // 0.5초마다 얼마나 움직였나 (거의 못 움직이면 막힌 것)
      car.gtCk = 0.5; const mv = car.gtLX === undefined ? 9 : Math.hypot(car.x - car.gtLX, car.z - car.gtLZ); car.gtLX = car.x; car.gtLZ = car.z;
      car.gtSt = mv < spd * 0.5 * 0.3 ? car.gtSt + 1 : 0;
    }
    const out = () => { car.gtPh = 'out'; car.gtT = 2.5; const a = Math.atan2(dz, dx) + car.gtDir * 0.5; car.gtOx = Math.cos(a); car.gtOz = Math.sin(a); car.gtSt = 0; };
    if (car.gtPh === 'back') {                 // c625: 물러나기 — 지나온 길을 되짚는다 (꽁무니가 앞이 된다)
      car.gtBk += Math.hypot(car.x - car.gtBX, car.z - car.gtBZ); car.gtBX = car.x; car.gtBZ = car.z;
      while (Tr.length && Math.hypot(Tr[Tr.length - 1][0] - car.x, Tr[Tr.length - 1][1] - car.z) < 0.6) Tr.pop();
      if ((car.gtT -= dt) <= 0 || car.gtBk >= 6 || !Tr.length) { car.gtPh = 'orbit'; car.gtSt = 0; car.gtBackAt = clock; }
      else if (car.gtSt >= 2) { out(); return; }   // 되짚는 길도 막혔다 (무리가 뒤를 막았다) → 밀고 나간다
      else {
        const q = Tr[Tr.length - 1], ex = q[0] - car.x, ez = q[1] - car.z, l = Math.hypot(ex, ez) || 1, v = spd * (car.loadK ?? 1);
        car.tkPh = null; car.tkV = spd; carSteer(car, ex / l * v, ez / l * v, CAR_ACCEL * dt); chGtHead(car, dt); return;
      }
    }
    if (car.gtPh === 'out') {                  // 빠져나가기 — 내 반대쪽으로 (조금 비스듬히)
      if ((car.gtT -= dt) <= 0 || d > R * 1.1) { car.gtPh = 'orbit'; car.gtSt = 0; car.tkPh = null; }
      else {   // 뚫고 나간다 — 무리에 느려지지 않는다 (돌진 피해 배율은 없음 · 미는 힘은 무게 그대로)
        car.tkPh = 'gtout'; car.tkV = spd; chTankSmoke(car, dt); carSteer(car, car.gtOx * spd, car.gtOz * spd, CAR_ACCEL * dt); chGtHead(car, dt); return;
      }
    }
    if (d < R * 0.45) { out(); return; }   // 너무 안으로 들어왔다
    if (car.gtSt >= 2) {                       // 1초 동안 막혔다
      if (Tr.length >= 3 && clock - (car.gtBackAt ?? -9) > 2.5) { car.gtPh = 'back'; car.gtT = 3; car.gtBk = 0; car.gtBX = car.x; car.gtBZ = car.z; car.gtSt = 0; car.gtDir *= -1; return; }   // 지나온 길로 물러나고, 맴도는 방향을 바꾼다
      out(); return;                           // 방금 물러났는데 또 막혔다 → 밀고 나간다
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
    car.tkV = spd;
    const sp = Math.hypot(car.vx, car.vz);
    carSteer(car, wx, wz, (sp > spd * 1.5 ? 40 : CAR_ACCEL) * dt); chGtHead(car, dt);
  }
""")
pathlib.Path('c625_patch.py').write_text('C625_R = ' + repr(R) + '\n')
print(len(R))
