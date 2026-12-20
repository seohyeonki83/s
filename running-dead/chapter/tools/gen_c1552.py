import pathlib
s = pathlib.Path('c1551.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
# ── 보스 변신 3번 (전 4번) — 모습 0 → 2 → 3 → 4 (1단계 모습은 건너뛴다) · 15초부터 175초까지 셋으로 나눈다 ─────────────
rep("CH_TC_STP = 40 /* c1543: 40초마다 (0:55 · 1:35 · 2:15 · 2:55) */", "CH_TC_STP = 160 / 3 /* c1552: 3번 — 약 68 · 121 · 175초 (전 40초마다 4번) */, CH_TC_LV = [0, 2, 3, 4] /* c1552: 변신 단계 → 보스 모습 단계 (1단계 모습은 건너뛴다) */")
rep("Math.max(0, Math.min(4, Math.floor((chC.T - CH_TC_ST0) / CH_TC_STP)))", "Math.max(0, Math.min(3, Math.floor((chC.T - CH_TC_ST0) / CH_TC_STP)))")
rep("    if (C.stg >= 4) return;\n", "    if (C.stg >= 3) return;\n")
rep("chC.cdOn && chC.stg < 4 && !chSf.hide", "chC.cdOn && chC.stg < 3 && !chSf.hide")
rep("tcUp = typeof bk === 'string' && /^tc[1-4]$/.test(bk) ? +bk[2] : 0", "tcUp = typeof bk === 'string' && /^tc[1-3]$/.test(bk) ? +bk[2] : 0")
# 출동 — 변신 단계를 모습 단계로 읽는다 · 첫 단계는 반반 (훈련병 2 / 훈련병 + 군사 로봇)
rep("    const k = chTcStg();   /* c1540:", "    const k = CH_TC_LV[chTcStg()];   /* c1552: 모습 단계로 읽는다 · c1540:")
rep("const F = k === 0 ? ['tr', 'tr'] /* c1546: 첫 단계 훈련병 2 (전 1) */ :", "const F = k === 0 ? (Math.random() < 0.5 ? ['tr', 'tr'] : ['tr', 'robot']) /* c1552: 첫 단계 — 반반 훈련병 2 / 훈련병 + 군사 로봇 */ :")
# 변신 — 한 번에 여러 모습 단계를 건너도 (0 → 2) 그 사이에 붙는 것을 다 같이 보여 준다
rep("    try {\n      if (k === 1 || k === 4) for (const t of M.rts)", "    const has = (j) => M.lv < j && j <= k;   /* c1552: 이번 변신에 들어가는 모습 단계 */\n    try {\n      if (has(1) || has(4)) for (const t of M.rts)")
rep("      if (k === 1) for (const sd of [-1, 1]) { const t = chTcRoofTur(", "      if (has(1)) for (const sd of [-1, 1]) { const t = chTcRoofTur(")
rep("      if (k === 2) for (const sd of [-1, 1]) { const t = M.mkGun(sd);", "      if (has(2)) for (const sd of [-1, 1]) { const t = M.mkGun(sd);")
rep("      if (k === 3) for (const t of M.tur) {", "      if (has(3)) for (const t of M.tur) {")
rep("      if (k === 4) for (const sd of [-1, 1]) { const P = chTcSnMk(M, sd);", "      if (has(4)) for (const sd of [-1, 1]) { const P = chTcSnMk(M, sd);")
rep("M.ex.filter((e) => e.lv === k).forEach(", "M.ex.filter((e) => has(e.lv)).forEach(")
rep("M.dk[k - 1].forEach((q) => pops.push(", "M.dk.filter((L, j) => has(j + 1)).flat().forEach((q) => pops.push(")
rep("inn.forEach((q, j) => pops.push(Object.assign(q, { u0: 0.72 + j * 0.09,", "inn.forEach((q, j) => pops.push(Object.assign(q, { u0: 0.72 + j * Math.min(0.09, 0.24 / inn.length),")
rep("if (k === 1) M.hatch.visible = true;", "if (has(1)) M.hatch.visible = true;")
rep("if (k === 1) M.hatch.scale.setScalar(", "if (has(1)) M.hatch.scale.setScalar(")
# 변신 연출 시작 — 알람의 변신 단계를 모습 단계로 · 건너뛰는 단계도 한 번에
rep("    const L = chC && !chRunOver ? chC.fac.filter((M) => !M.dead && M.lv < k) : [], set = (M) => { for (let j = M.lv + 1; j <= k; j++) chTcLvGo(M, j).end(); };",
    "    k = CH_TC_LV[k];   /* c1552: 변신 단계 → 모습 단계 */\n    const L = chC && !chRunOver ? chC.fac.filter((M) => !M.dead && M.lv < k) : [], set = (M) => chTcLvGo(M, k).end();")
rep("    for (let j = M0.lv + 1; j < k; j++) chTcLvGo(M0, j).end();\n", "    { const pv = CH_TC_LV.filter((j) => j > M0.lv && j < k).pop(); if (pv !== undefined) chTcLvGo(M0, pv).end(); }   /* c1552: 놓친 변신이 있으면 바로 그 앞 모습까지 */\n")
pathlib.Path('c1552_patch.py').write_text('C1552_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
