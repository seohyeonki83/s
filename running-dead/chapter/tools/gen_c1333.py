import pathlib
s = pathlib.Path('c1332.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
def cut(a, b):
    i = s.index(a); j = s.index(b, i); assert s.count(a) == 1, a; return s[i:j]
# 1. 그룹 80점 안 · 제한 시간 100초
rep("CH_LIM_TL = 60 /* 웨이브마다 제한 시간 */,", "CH_LIM_TL = 100 /* 웨이브마다 제한 시간 (c1333: 60 → 100) */,")
rep("CH_LIM_GAP = 5, CH_LIM_PT = 100;", "CH_LIM_GAP = 5, CH_LIM_PT = 80 /* c1333: 그룹 점수 상한 (전 100 언저리) */;")
rep(cut("  function chLimMakeG(T, must) {", "  function chLimMake(w) {"), """  function chLimMakeG(T, must) {   // 그룹 하나 — 2 ~ 3종 · c1333: 80점을 넘지 않게 (안 넘는 한 채운다)
    for (let t = 0; ; t++) { const n = 2 + Math.floor(Math.random() * 2), ts = T.slice().sort(() => Math.random() - 0.5).slice(0, n);
      if (must && !ts.includes(must)) ts[0] = must;
      let sc = ts.reduce((a, k) => a + CH_LIM_SC[k], 0); if (sc > CH_LIM_PT && t < 500) continue;
      const u = ts.slice(); for (;;) { const ok = ts.filter((k) => sc + CH_LIM_SC[k] <= CH_LIM_PT); if (!ok.length) break; const k = ok[Math.floor(Math.random() * ok.length)]; u.push(k); sc += CH_LIM_SC[k]; }
      return { u: u.sort(() => Math.random() - 0.5), s: sc }; }
  }
  const chLimFast = (b, x, z) => CH_LIM && b.limW && me && Math.hypot(x - me.foot.x, z - me.foot.z) > me.sense ? 5 : 1;   // c1333: 내 시야 밖 웨이브 적은 5배 빠르게 (시야 안에 들어오면 보통)
""")
# 2. 시야 밖 5배
rep("      if (c.state !== 'normal') c.state = 'normal'; toward(c, me.foot.x, me.foot.z, copSpeed(c));", "      if (c.state !== 'normal') c.state = 'normal'; toward(c, me.foot.x, me.foot.z, copSpeed(c) * chLimFast(c, c.foot.x, c.foot.z));")
rep("    } else if (CHAPTER && c.mopHunt && isZombie(me)) {   /* c1254: 미니맵 해골 적 — 배회하지 않고 나에게로 */\n      toward(c, me.foot.x, me.foot.z, copSpeed(c));", "    } else if (CHAPTER && c.mopHunt && isZombie(me)) {   /* c1254: 미니맵 해골 적 — 배회하지 않고 나에게로 */\n      toward(c, me.foot.x, me.foot.z, copSpeed(c) * chLimFast(c, c.foot.x, c.foot.z));")
rep("      const sp = CH_DRONE_SPEED * dt   /* c479: 둔화는 dt에 */,", "      const sp = CH_DRONE_SPEED * dt * (!t || dist > CH_DRONE_RANGE * 0.8 ? chLimFast(d, d.x, d.z) : 1)   /* c1333: 다가갈 때만 */   /* c479: 둔화는 dt에 */,")
rep("chDroneDraw(d, dt); continue; } }   // c505: 차에 붙어 온다\n      if (Math.hypot(d.x - me.foot.x, d.z - me.foot.z) > me.sense * 2.5) {", "chDroneDraw(d, dt); continue; } }   // c505: 차에 붙어 온다\n      if (!d.limW /* c1333: 웨이브 드론은 멀어도 안 사라진다 */ && Math.hypot(d.x - me.foot.x, d.z - me.foot.z) > me.sense * 2.5) {")
# 3. 동료 수 칭호 없음
rep("    while (rankNext < RANKS.length && armyN >= RANKS[rankNext].n) fxQueue.push(", "    while (!CH_LIM /* c1333 */ && rankNext < RANKS.length && armyN >= RANKS[rankNext].n) fxQueue.push(")
# 4. 왼쪽 위 = 이번 판에 얻은 것만
rep("disp: { gem: CH_SV.gem || 0, genes: CH_SV.genes || 0 },", "disp: {} /* c1333: 이번 판에 얻은 것만 */,")
rep("if (chLim.disp[key] === undefined) chLim.disp[key] = rw.k === 'enh' ? (CH_SV.enh && CH_SV.enh[rw.wp]) || 0 : 0;", "if (chLim.disp[key] === undefined) chLim.disp[key] = 0;")
rep("  function chLimGHud() { if (!chLimG) return; const h =", "  function chLimGHud() { if (!chLimG) return; chLimG.style.display = Object.keys(chLim.disp).length ? 'flex' : 'none'; const h =")
rep("  function chGeneAdd(n) { if (chRunOver) return;", "  function chGeneAdd(n) { if (chRunOver) return; if (CH_LIM && chLim) { chLim.disp.genes = (chLim.disp.genes || 0) + n; chLimGHud(); }   /* c1333: 한계 도전 — 잡아서 얻은 유전자도 왼쪽 위에 */")
import pathlib; pathlib.Path('c1333_patch.py').write_text('C1333_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
