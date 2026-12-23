# c1720: 땅에 떨어진 아이템 — 손을 떼고 있으면 주황 시민과 같은 순위로 먹으러 간다 · 알아채는 거리 = 보물상자의 2배
import io
S = io.open('c1719.mjs', encoding='utf-8').read(); R = []
def rep(o, n):
    global S
    assert S.count(o) == 1, (S.count(o), o[:110]); S = S.replace(o, n); R.append((o, n))
rep("  function pickupTick(dt) {", """  const CH_SAFE_R = 1.2 * 0.9 * 0.9, CH_PK_SEE = (MELEE + CH_SAFE_R) * 2, CH_PK_TIER = 2, CH_PK_GIVE = 3, CH_PK_REST = 5;   // c1720: 상자를 알아채는 거리(가운데끼리)의 2배 · 주황 순위 · 3초 안에 못 먹으면 5초 동안 잊는다
  let chPkT = null, chPkS = 0;
  function chMePick(dt) {                     // c1720: 내가 먹으러 갈 가장 가까운 아이템 (끌려오는 중 · 막 튀어나오는 중 · 바리케이트 너머는 빼고)
    let best = null, bd = CH_PK_SEE;
    for (const p of pickups) {
      if (p.mag || p.t < 0.45 || p.pkOff > clock) continue;
      const d = Math.hypot(p.x - me.foot.x, p.z - me.foot.z); if (d >= bd) continue;
      if (!(chSameSp(me.space, p.space) || !fireBlocked(me.foot.x, me.foot.z, p.x, p.z)) || chWallCut(me.foot.x, me.foot.z, p.x, p.z)) continue;
      bd = d; best = p;
    }
    return best;
  }
  function chMePickGo(p, go, ob, sf, lk, shot, dt) {   // 주황과 똑같이 견준다 — 저격수 · 드론 · 치던 문/상자가 먼저, 나머지는 가까운 쪽 (히드라는 위험도 먼저)
    if (!p || lk || (go && (go.drone || go.sniper))) return false;
    const g = Math.hypot(p.x - me.foot.x, p.z - me.foot.z) - RADIUS, dg = go && go.foot ? Math.hypot(go.foot.x - me.foot.x, go.foot.z - me.foot.z) - RADIUS : Infinity;
    if (shot && chTier(go) !== CH_PK_TIER ? chTier(go) > CH_PK_TIER : dg <= g) return false;
    if ((ob && objGap(ob, me) <= g) || (sf && Math.hypot(sf.foot.x - me.foot.x, sf.foot.z - me.foot.z) - sf.r <= g)) return false;
    if (chPkT !== p) { chPkT = p; chPkS = 0; }
    if ((chPkS += dt) > CH_PK_GIVE) { p.pkOff = clock + CH_PK_REST; chPkT = null; return false; }
    return true;
  }
  function pickupTick(dt) {""")
rep("        if (ob && (forced || meLk === ob ||", """        const pkG = CHAPTER && z === me && !(t && t === aimed) ? chMePick(dt) : null;   /* c1720 */
        if (pkG && chMePickGo(pkG, go, ob, sf, !!meLk && (meLk === ob || meLk === sf), hydShot, dt)) steer(z.vel, toward(z, pkG.x, pkG.z, z.speed), ACCEL * dt);
        else if (ob && (forced || meLk === ob ||""")
rep("  function chTc2Gt(car) {", "  const CH_GT2_CD = 5 * 1.15, CH_GT2_ST = 2.5 * 2 / 3;   // c1720: 건트럭2 전기 — 쿨타임 15% 느리게 · 감전 3분의 2\n  function chTc2Gt(car) {")
rep("    car.zT = 5; if (chC) chC.t2.push(car);", "    car.zT = CH_GT2_CD; if (chC) chC.t2.push(car);")
rep("continue; } car.zT = 5;", "continue; } car.zT = CH_GT2_CD;")
rep("z.tbStun = 2.5; z.tbEnd = clock + 2.5; z.tcDz = 0;", "z.tbStun = CH_GT2_ST; z.tbEnd = clock + CH_GT2_ST; z.tcDz = 0;")
rep("if (d.p && d.c.tcNoDr) continue;", "if (d.p && d.c.tcNoDr && !(d.c.tcTur && C.dn < C.fac.length)) continue; /* c1720: 공장째 터질 때 달려 있던 터렛도 떨군다 (마지막 공장은 판이 끝나니 빼고) */")
S = S.replace('chMePick(dt) {', 'chMePick() {').replace('chMePick(dt) :', 'chMePick() :')
R[:] = [(o, n.replace('chMePick(dt) {', 'chMePick() {').replace('chMePick(dt) :', 'chMePick() :')) for o, n in R]
io.open('c1720_patch.py', 'w', encoding='utf-8').write('C1720_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
