import pathlib
s = pathlib.Path('c1518.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))

# ── 타입 C 드롭 — 건트럭 · 건바이크 · 건잭 = 무기 100% · 곡사포 = 장비나 무기 · 공장 = 무기 100% · 한 바퀴(공장마다 한 번씩) 출동한 적이 다 죽으면 마지막 한 명이 장비나 무기
rep("    chC = { T: 0, fac: [], q: [], sp: 0, dn: 0, last: null, sh: [], hw: [], sh2: [], fx: [] };",
    "    chC = { T: 0, fac: [], q: [], sp: 0, dn: 0, last: null, sh: [], hw: [], sh2: [], fx: [], dr: [], rd: 0, rds: [] };")
rep("  function chTcSet(c, t) {",
    "  function chTcDrop(x, z, w) {   /* c1519: 무기(w) 또는 장비 · 무기 중 랜덤 하나 — 끝까지 찬 것은 뺀다 */\n"
    "    const P = (w ? CH_WPN5 : CH_ITEMS).filter((k) => !chFull(k)); if (!P.length) return null;\n"
    "    const k = P[Math.floor(Math.random() * P.length)]; dropPickup(k, x, z, null); return k;\n  }\n"
    "  function chTcSet(c, t) {")
rep("c.tcJack = true; c.hp = c.maxHp = chTcBigHp();", "c.tcJack = true; if (chC) chC.dr.push({ c, w: true }) /* c1519: 죽으면 무기 */; c.hp = c.maxHp = chTcBigHp();")
rep("    chC.hw.push(c); return chTcSet(c, 'how');", "    chC.hw.push(c); chC.dr.push({ c, w: false }) /* c1519: 죽으면 장비나 무기 */; return chTcSet(c, 'how');")
rep("      c.wreck = true;\n", "      c.wreck = true;\n      if (CHAPTER && CH_TYPEC && c.gt && !c.tcDrop) { c.tcDrop = true; chTcDrop(c.x, c.z, true); }   /* c1519: 건트럭 · 건바이크 — 무기 */\n")
rep("      if (M.dead) { if (!M.gone) { M.gone = true; C.dn++; C.q = C.q.filter((q) => q !== M); chTcFacGone(M); } continue; }",
    "      if (M.dead) { if (!M.gone) { M.gone = true; C.dn++; C.q = C.q.filter((q) => q !== M); chTcFacGone(M); chTcDrop(M.x, M.z, true) /* c1519: 공장 — 무기 */; } continue; }")
rep("        if (!C.q.length) { C.q = L.slice();", "        if (!C.q.length) { C.rd++; C.rds.push({ rd: C.rd, done: false, lp: null, n: 0 }); C.q = L.slice();")
rep("        const M = C.q.shift(); C.last = M; chTcDispatch(M);",
    "        const M = C.q.shift(); C.last = M; const n0 = bodies.length; chTcDispatch(M); for (let i = n0; i < bodies.length; i++) if (bodies[i].kind === 'citizen') bodies[i].tcRd = C.rd;   /* c1519: 이번 바퀴 출동 */\n"
    "        if (!C.q.length) { const R = C.rds[C.rds.length - 1]; if (R) R.done = true; }")
rep("    for (let i = C.sh2.length - 1; i >= 0; i--) if (chTcHwFly(C.sh2[i], dt)) C.sh2.splice(i, 1);   // 곡사포 포탄",
    "    { const al = (c) => c.kind === 'citizen' && c.hp > 0 && !isZombie(c) && bodies.includes(c);   /* c1519: 드롭 — 죽은 자리 */\n"
    "      for (let i = C.dr.length - 1; i >= 0; i--) { const d = C.dr[i]; if (al(d.c)) continue; C.dr.splice(i, 1); chTcDrop(d.c.foot.x, d.c.foot.z, d.w); }\n"
    "      for (let i = C.rds.length - 1; i >= 0; i--) { const R = C.rds[i]; let n = 0; for (const b of bodies) if (b.tcRd === R.rd && al(b)) { n++; R.lp = [b.foot.x, b.foot.z]; } R.n = n;\n"
    "        if (R.done && !n) { C.rds.splice(i, 1); if (R.lp) chTcDrop(R.lp[0], R.lp[1], false); } } }   // 한 바퀴 출동이 다 죽었다 — 마지막 한 명 자리에 장비나 무기\n"
    "    for (let i = C.sh2.length - 1; i >= 0; i--) if (chTcHwFly(C.sh2[i], dt)) C.sh2.splice(i, 1);   // 곡사포 포탄")

pathlib.Path('c1519_patch.py').write_text('C1519_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
