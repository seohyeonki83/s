import pathlib, re
s = pathlib.Path('c1635.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("  let CH_TL = false", "  const CH_MIS_EZ = 0.8, CH_MIS_EZT = 1.2, chMisEzN = (v) => Math.round(v * CH_MIS_EZ), chMisEzT = (v) => Math.round(v * CH_MIS_EZT / 5) * 5;   /* c1636: 서브 미션 20% 쉽게 — 개수 ×0.8 (반올림) · 시간 ×1.2 (5초 단위 반올림) */\n  let CH_TL = false")
rep("const chMisChest = (n, d) =>", "const chMisChest = (n, d) => chMisEzN(chMisChest0(n, d)), chMisChest0 = (n, d) =>")
rep("chMisAlly = (n, d) => CH_TC ?", "chMisAlly = (n, d) => chMisEzN(chMisAlly0(n, d)), chMisAlly0 = (n, d) => CH_TC ?")
for T in ('TB', 'TC'):
    rep('CH_%s_SUBT[CH_DIF]' % T, 'chMisEzT(CH_%s_SUBT[CH_DIF])' % T)
    rep('CH_%s_SUBT[d]' % T, 'chMisEzT(CH_%s_SUBT[d])' % T, 2)

rep("if (Math.hypot(b.foot.x - z.foot.x, b.foot.z - z.foot.z) - (CHAPTER || z !== me ? b.r : 0) <= (CHAPTER ? (z !== me && !b.dud && hotObj(b) ? 4 * MELEE : MELEE) : z === me || hotObj(b) ? z.sense : OBJ_SEE) && (b.space === z.space || chSafeReach(z, b))) { const nd = Math.hypot(b.foot.x - z.foot.x, b.foot.z - z.foot.z) - b.r;",
    "if (b.tdLoot ? chTdBoxGap(b, z) <= chTdBoxLim(z, b) : Math.hypot(b.foot.x - z.foot.x, b.foot.z - z.foot.z) - (CHAPTER || z !== me ? b.r : 0) <= (CHAPTER ? (z !== me && !b.dud && hotObj(b) ? 4 * MELEE : MELEE) : z === me || hotObj(b) ? z.sense : OBJ_SEE) && (b.space === z.space || chSafeReach(z, b))) { const nd = b.tdLoot ? chTdBoxGap(b, z) : Math.hypot(b.foot.x - z.foot.x, b.foot.z - z.foot.z) - b.r;   /* c1636: 결전의 방 철박스 = 가벽 — 벽처럼 거의 붙어야 친다 */")
rep("if (v.kind === 'obj' && v.type === 'wall' && !v.dead) { if (a === me) {", "if (v.tdLoot && a === me && !v.dead) { v.meT = clock; chWallAny = clock; }   /* c1636: 철박스 = 벽 */\n    if (v.kind === 'obj' && v.type === 'wall' && !v.dead) { if (a === me) {")
rep("b.tdLoot = o.lt;", "b.tdLoot = o.lt; b.tdW = w; b.tdD = d;")
rep("  function chTdArLoot(b) {", '  function chTdBoxGap(b, z) { const u = Math.abs(z.foot.x - b.foot.x) - b.tdW / 2, v = Math.abs(z.foot.z - b.foot.z) - b.tdD / 2; return Math.hypot(Math.max(u, 0), Math.max(v, 0)); }   /* c1636: 철박스 겉면까지 (네모) */\n  function chTdBoxLim(z, b) { if (z === me) return chReach(z) * 0.7; return b.meT !== undefined && clock - b.meT < 1.5 && clock >= b.meT ? 4 * MELEE : clock - chWallAny < 1.5 && clock >= chWallAny ? chReach(z) : chRealSlow(z) ? chReach(z) : -1; }   /* c1636: 벽 치는 거리 규칙 그대로 (chWallLim) — 나 = 손 닿는 거리의 70% · 동료 = 내가 이 박스를 치는 중이면 근접 4배, 내가 벽을 치는 중이거나 거의 멈춰 있으면 손 닿는 거리, 아니면 안 친다 */\n' + "  function chTdArLoot(b) {")
pathlib.Path('c1636_patch.py').write_text('C1636_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
