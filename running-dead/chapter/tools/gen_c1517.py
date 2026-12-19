import pathlib
s = pathlib.Path('c1516.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))

# ── 한계 도전 — 웨이브 적이 화면 밖이면 가장자리에 빨간 해골 (오는 쪽 표시) · 미니맵은 그대로
rep("    const on = CH_TYPEC ? !!chC && !chSf.won && !chRunOver /* c1515 */ :",
    "    const on = CH_LIM ? !!chLim && !chRunOver /* c1517: 한계 도전 — 웨이브 적 */ : CH_TYPEC ? !!chC && !chSf.won && !chRunOver /* c1515 */ :")
rep("    for (const [x, z] of chObjPts()) {\n      if (!CH_TYPEB && chMopFar({ x, z })) continue;",
    "    for (const [x, z] of CH_LIM ? chLimFoes() : chObjPts()) {\n      if (!CH_TYPEB && !CH_LIM && chMopFar({ x, z })) continue;")
rep("  function chObjPts() {",
    "  function chLimFoes() {   /* c1517: 한계 도전 — 살아 있는 웨이브 적 중 가장 가까운 한 명 */\n"
    "    const P = []; if (!chLim || !me) return P;\n"
    "    for (const b of bodies) if (b.limW && b.kind === 'citizen' && b.hp > 0 && !isZombie(b)) P.push([b.foot.x, b.foot.z]);\n"
    "    for (const d of chDrones) if (d.limW && !d.dead) P.push([d.x, d.z]);\n"
    "    let q = null, m = Infinity; for (const p of P) { const d = Math.hypot(p[0] - me.foot.x, p[1] - me.foot.z); if (d < m) { m = d; q = p; } }   /* 가장 가까운 한 명만 */\n"
    "    return q ? [q] : [];\n  }\n  function chObjPts() {")

# ── 타입 C — 공장 출동 쿨타임 2배 (20초 − 2초×부서진 수 → 40초 − 4초×부서진 수)
rep("CH_TC_CD = 20, CH_TC_CD_DN = 2;", "CH_TC_CD = 40, CH_TC_CD_DN = 4 /* c1517: 쿨타임 2배 */;")
rep("// 쿨타임 (20초 − 부서진 공장 × 2초)을", "// 쿨타임 (40초 − 부서진 공장 × 4초 · c1517: 2배)을")

pathlib.Path('c1517_patch.py').write_text('C1517_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
