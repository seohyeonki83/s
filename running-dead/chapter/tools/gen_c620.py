import pathlib
s = pathlib.Path('c619.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))

# ── ① 동료 자리 계산: 맵의 건물 전부(600여 채)를 자리마다 훑던 것 → 무리 둘레 건물만 (결과는 같다) ──
rep("    else for (const C of buildings) {\n", "    else for (const C of chSlotBs()) {   /* c620 */\n")
rep("  function slotOf(z) {\n", """  let chSlBF = -1, chSlBX = NaN, chSlBZ = NaN, chSlBK = 0; const chSlB = [], chSlQ = [];
  function chSlotBs() {                        // c620: 이번 걸음에 동료 자리가 걸칠 수 있는 건물만 (건물 목록 순서 그대로) — 걸음마다 한 번만 고른다
    if (!CHAPTER) return buildings;
    const ax = areaX(), az = areaZ();
    if (chSlBF === objFrame && chSlBX === ax && chSlBZ === az && chSlBK === armyK) return chSlB;
    chSlBF = objFrame; chSlBX = ax; chSlBZ = az; chSlBK = armyK;
    const r = Math.max(1.5 * NEAR, 3.7) * armyK + Math.hypot(me.foot.x - ax, me.foot.z - az) + 3, m = 0.7;   // 자리는 영역 중심에서 이 안 (가장 먼 자리 · 내 쪽으로 당기는 선 · 여유)
    let x0 = ax - r, z0 = az - r, x1 = ax + r, z1 = az + r, L = buildings;
    for (let k = 0; k < 8; k++) {             // 그 네모에 걸친 건물 밖으로 밀려난 자리가 옆 건물에 또 걸릴 수 있다 → 밀려날 수 있는 데까지 네모를 넓혀 다시 고른다 (더 안 늘 때까지)
      L = chBNear(x0 - 1, z0 - 1, x1 + 1, z1 + 1, chSlQ); let grew = false;
      for (const C of L) {
        if (C.x1 + m <= x0 || C.x0 - m >= x1 || C.z1 + m <= z0 || C.z0 - m >= z1) continue;
        const h = Math.min(C.x1 - C.x0, C.z1 - C.z0) / 2 + m + 0.01;   // 가장 가까운 벽 밖으로 밀려나는 거리는 이보다 길 수 없다
        if (C.x0 - m < x0 && C.x0 - m >= x0 - h) { x0 = C.x0 - m; grew = true; }
        if (C.x1 + m > x1 && C.x1 + m <= x1 + h) { x1 = C.x1 + m; grew = true; }
        if (C.z0 - m < z0 && C.z0 - m >= z0 - h) { z0 = C.z0 - m; grew = true; }
        if (C.z1 + m > z1 && C.z1 + m <= z1 + h) { z1 = C.z1 + m; grew = true; }
      }
      if (!grew) break;
      if (k === 7) L = buildings;            // 끝없이 늘면 (그럴 일은 없다) 전부
    }
    chSlB.length = 0; for (const C of L) chSlB.push(C);
    return chSlB;
  }
  function slotOf(z) {
""")

# ── ② 생각 예산제: 동료 50명까지는 매 프레임 (전과 같다) · 넘으면 한 프레임에 50명만 돌아가며 생각한다 ──
rep("    for (const b of bodies) if (isZombie(b)) updateZombie(b, dt);\n", """    if (CHAPTER) chThinkPlan();               // c620: 이번 걸음에 생각할 동료를 고른다
    for (const b of bodies) if (isZombie(b)) {
      if (b.thSkip) { b.thAcc = (b.thAcc || 0) + dt; b.thFrN = (b.thFrN || 0) + 1; if (b.objF === objFrame - 1) b.objF = objFrame; continue; }   // 이번 걸음은 쉰다 — 가던 대로 간다 (이동 · 충돌 · 때리는 모션은 걸음마다 그대로)
      if (b.thAcc) { const a = b.thAcc; b.thK = b.thFrN + 1; b.thAcc = 0; b.thFrN = 0; updateZombie(b, dt + a); b.thK = 1; }   // 쉰 만큼의 시간을 한 번에 넘긴다
      else updateZombie(b, dt);
    }
""")
rep("    if (z.atkT > 0) z.atkT -= dt * (z.rage ? 1 + rageK() : 1);   /* c19 · c22: 분노 바이러스 — 공격 속도 +5~15% */\n",
    """    if (z.atkT > 0) { const r = dt * (z.rage ? 1 + rageK() : 1); z.atkT -= r;   /* c19 · c22: 분노 바이러스 — 공격 속도 +5~15% */
      z.atkLate = z.thK > 1 && z.atkT <= 0 ? Math.floor(-z.atkT / (r / z.thK) + 1e-9) * (r / z.thK) : 0; }   /* c620: 쉬는 사이에 쿨타임이 찼다 — 걸음마다 생각했다면 몇 걸음 전에 쳤을지 (그만큼 다음 쿨타임에서 뺀다 = 공격 속도 그대로) */
    else z.atkLate = 0;
""")
rep("    if (z.atkT <= 0) { strike(z, c); z.atkT = HIT_EVERY; z.attacking = true; }   // 휘두르는 순간부터 공격 중\n",
    "    if (z.atkT <= 0) { strike(z, c); z.atkT = HIT_EVERY - (z.atkLate || 0); z.atkLate = 0; z.attacking = true; }   /* c620 */   // 휘두르는 순간부터 공격 중\n")
rep("    if (z.atkT <= 0) { strike(z, o); z.atkT = HIT_EVERY; z.attacking = true; }\n",
    "    if (z.atkT <= 0) { strike(z, o); z.atkT = HIT_EVERY - (z.atkLate || 0); z.atkLate = 0; z.attacking = true; }   /* c620 */\n")
rep("    strike(z, th); z.atkT = HIT_EVERY; z.stopT = CH_HIT_STOP; z.vel.set(0, 0);\n",
    "    strike(z, th); z.atkT = HIT_EVERY - (z.atkLate || 0); z.atkLate = 0;   /* c620 */ z.stopT = CH_HIT_STOP; z.vel.set(0, 0);\n")
rep("  function updateZombie(z, dt) {\n", """  // ── c620: 생각 예산제 — 동료가 많아져도 한 걸음에 '생각'하는 동료 수는 그대로 ──
  //   생각 = 목표 고르기 · 자리 · 길 찾기 · 둘레 사물 확인 · 방향 잡기. 이동 · 충돌 · 때리는 모션은 걸음마다 그대로다
  //   동료 CH_TH_N명까지는 전원 매 걸음 (전과 같다). 넘으면 오래 쉰 순서로 CH_TH_N명만 — 싸우는 동료(목표가 있는 동료)는 두 배 자주
  //   나 · 덮치는 중 · 무는 중 · 밀려나는 중 · 자폭 · 변이 동료 · 오작동 기계는 매 걸음. 아무리 많아도 CH_TH_MAX걸음 넘게 쉬지는 않는다
  const CH_TH_N = 50, CH_TH_MAX = 8, chThL = [];
  const chThCmp = (a, b) => b.thW - a.thW;
  function chThinkPlan() {
    chThL.length = 0;
    for (const z of zombies) {
      z.thSkip = false; if (z === me) continue;
      if (z.mode !== 'free' || z.knockT > 0 || z.mad || z.bombing || z.mut) { z.thWait = 0; z.thAcc = 0; z.thFrN = 0; continue; }
      chThL.push(z);
    }
    const n = chThL.length;
    if (n <= CH_TH_N || window.__lodOff) { for (let i = 0; i < n; i++) chThL[i].thWait = 0; return; }
    for (let i = 0; i < n; i++) { const z = chThL[i], w = (z.thWait || 0) + 1; z.thWait = w; z.thW = w >= CH_TH_MAX ? 1e6 + w : w * (z.pick || z.engaging ? 2 : 1); }
    chThL.sort(chThCmp);
    for (let i = 0; i < n; i++) { const z = chThL[i]; if (i < CH_TH_N || z.thW >= 1e6) z.thWait = 0; else z.thSkip = true; }
  }
  function updateZombie(z, dt) {
""")

# ── ③ 몸 충돌: 하는 일은 그대로, 헛도는 계산만 줄인다 ──
#   전: 맵 어딘가에 큰 금고(반지름 1.2)가 하나라도 있으면 모든 몸이 그 크기만큼 넓게 이웃을 훑었고, 닿는지 보기 전에 여러 조건부터 따졌다
#   후: 큰 몸(금고 · 덩치)은 따로 빼서 그것만 넓게 보고, 나머지는 제 크기만큼만 본다. 안 닿는 짝은 거리부터 보고 바로 넘긴다
#   (짝을 건너뛰는 방식은 재 보니 효과가 없어서 넣지 않았다 — 시간은 '닿는 짝 풀기'가 아니라 '이웃 훑기'에 들고 있었다)
old = s[s.index("    byX.length = 0;                            // x 순서로 늘어놓고"):s.index("    if (CHAPTER && chBigOut.length) chBigCollide();   // c85")]
rep(old, """    byX.length = 0; chColBig.length = 0;       // x 순서로 늘어놓고, x 차이가 닿을 수 있는 거리보다 크면 그 뒤는 안 본다 (지도가 커져서, v121)
    let rN = 0;                                // c620: 보통 몸 가운데 가장 큰 반지름 — 큰 몸(금고 · 덩치 …)은 따로 본다
    for (const b of bodies) if (!b.sleep) { if (b.r > 0.6) chColBig.push(b); else { byX.push(b); if (b.r > rN) rN = b.r; } }
    byX.sort((p, q) => p.foot.x - q.foot.x);
    for (let i = 0; i < byX.length; i++) {
      const a = byX[i], reach = a.r + rN + 0.05;
      for (let j = i + 1; j < byX.length; j++) {
        const b = byX[j], dx = b.foot.x - a.foot.x; if (dx > reach) break;
        const dz = b.foot.z - a.foot.z, min = a.r + b.r, d2 = dx * dx + dz * dz;
        if (d2 < min * min) chColPair(a, b, dx, dz, d2, min, dt, give);   // 안 닿는 짝은 여기서 끝 (거의 다)
      }
    }
    for (let g = 0; g < chColBig.length; g++) {   // 큰 몸 — 몇 안 된다. x 순서 목록에서 닿을 수 있는 구간만 본다 (왼쪽 몸을 먼저 넘기는 순서는 전과 같다)
      const G = chColBig[g], R = G.r + rN + 0.05, x0 = G.foot.x - R - 0.5;
      let lo = 0, hi = byX.length; while (lo < hi) { const m = (lo + hi) >> 1; if (byX[m].foot.x < x0) lo = m + 1; else hi = m; }
      for (let j = lo; j < byX.length; j++) {
        const b = byX[j], dx = b.foot.x - G.foot.x; if (dx > R + 0.5) break;
        const dz = b.foot.z - G.foot.z, min = G.r + b.r, d2 = dx * dx + dz * dz;
        if (d2 < min * min) { if (dx < 0) chColPair(b, G, -dx, -dz, d2, min, dt, give); else chColPair(G, b, dx, dz, d2, min, dt, give); }
      }
      for (let h = g + 1; h < chColBig.length; h++) {
        const H = chColBig[h], dx = H.foot.x - G.foot.x, dz = H.foot.z - G.foot.z, min = G.r + H.r, d2 = dx * dx + dz * dz;
        if (d2 < min * min) { if (dx < 0) chColPair(H, G, -dx, -dz, d2, min, dt, give); else chColPair(G, H, dx, dz, d2, min, dt, give); }
      }
    }
""")
rep("  function collide(dt) {\n", """  const chColBig = [];
  function chColPair(a, b, dx, dz, d2, min, dt, give) {   // c620: 닿은 두 몸을 떼어 놓는다 (하는 일은 전과 같다)
    if (a.fixed && b.fixed) return;
    if (a.target === b || b.target === a) return;   // 덮치는 중·무는 중엔 둘이 겹친다
    if (a.mode === 'pounce' || b.mode === 'pounce' || (a.bombing && a.bombing.pounce) || (b.bombing && b.bombing.pounce)) return;   // 덮치는 동안은 아무 몸이나 통과 (c353: 자폭 덮치기도)
    const d = Math.sqrt(d2), nx = d > 1e-6 ? dx / d : 1, nz = d > 1e-6 ? dz / d : 0;
    let push = min - d;
    if (a.split === b) push = Math.min(push, SPLIT * dt);   // 물기가 끝난 둘은 천천히 떨어진다
    let ka = 0.5;                            // a가 물러나는 몫 (나머지는 b)
    if (a.fixed) ka = 0;
    else if (b.fixed) ka = 1;
    else {
      const pa = Math.max(0, a.vel.x * nx + a.vel.y * nz), pb = Math.max(0, -(b.vel.x * nx + b.vel.y * nz));   // 서로 상대 쪽으로 움직이던 빠르기
      const yb = Math.min(1, give * a.force / b.force), ya = Math.min(1, give * b.force / a.force);   // a가 밀 때 b가 비켜나는 몫, b가 밀 때 a가 비켜나는 몫
      if (pa + pb > 1e-6) ka = (pa * (1 - yb) + pb * ya) / (pa + pb);
    }
    const kb = 1 - ka;
    a.foot.x -= nx * push * ka; a.foot.z -= nz * push * ka;
    b.foot.x += nx * push * kb; b.foot.z += nz * push * kb;
  }
  function collide(dt) {
""")
# ── 재는 글자(버전 글자를 누르면 뜨는 것)에 이번 걸음에 생각한 동료 수도 보여 준다 ──
rep("'ms · 동료 ' + Math.max(0, zombies.length - 1) + (CH_SEC ?", "'ms · 동료 ' + Math.max(0, zombies.length - 1) + ' · 생각 ' + zombies.filter((z) => z !== me && !z.thSkip).length + (CH_SEC ?")
pathlib.Path('c620_patch.py').write_text('C620_R = ' + repr(R) + '\n')
print(len(R))
