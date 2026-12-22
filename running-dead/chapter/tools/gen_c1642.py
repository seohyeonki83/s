import pathlib
s = pathlib.Path('c1641.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))

# ── c1642: 타입 E — 대도시 (타입 A 바탕 · 단락 5장이 통으로 붙은 맵 · 건널목 없음) ──

# 1) 깃발
rep("let CH_TL = false /* c1616", "let CH_TE = false /* c1642: 타입 E — 대도시 (타입 A 바탕 · 단락이 통으로 붙은 맵) */; let CH_TL = false /* c1616")
a = "const CH_TYPEC = CH_RUN && CH_TC && !CH_TB && !CH_LIM;"
rep(a, a + " const CH_TYPEE = CH_RUN && CH_TE && !CH_TB && !CH_TC && !CH_LIM;   /* c1642 */")

# 2) 테스트 단추 (셋째 줄) · 누르면 타입 E · 다시 하기
ln = [l for l in s.split('\n') if 'class="nd tbn" data-tb="2"' in l]
assert len(ln) == 1
rep(ln[0], ln[0] + '\n' + ln[0].replace('data-tb="2"', 'data-tb="3"').replace('top:38px', 'top:70px') + '   /* c1642: E 테스트 */')
rep("CH_TC = true /* c1515: 타입 C 미리 보기 (전: 타입 B 테스트) */;",
    "if (nd.dataset.tb === '3') { CH_TE = true; CH_TBG = cb.dataset.tbd === 'g'; ov.remove(); go(1, CH_TBG ? 'e' : cb.dataset.tbd); return; }   /* c1642: E 테스트 */ CH_TC = true /* c1515: 타입 C 미리 보기 (전: 타입 B 테스트) */;")
a = "    if (nm.startsWith('rd-tl:')) {"
rep(a, "    if (nm === 'rd-te:g') { CH_TE = true; CH_TBG = true; CH_STG = 1; CH_DIF = 'e'; res('m'); return; }   /* c1642: 타입 E '다시 하기' */\n"
       "    if (nm.startsWith('rd-te:') && CH_DIF_NM[nm.slice(6)]) { CH_TE = true; CH_STG = 1; CH_DIF = nm.slice(6); res('m'); return; }\n" + a)
a = "CH_TYPEC ? (CH_TL ? 'rd-tl:' : CH_TD ? 'rd-td:' : 'rd-tc:') + (CH_TBG ? 'g' : CH_DIF)"
rep(a, "CH_TYPEE ? 'rd-te:' + (CH_TBG ? 'g' : CH_DIF) /* c1642 */ : " + a)

# 3) 맵
rep(": chWorldGen(CH_BIGMAP, CH_SEED))", ": CH_TYPEE ? chWorldGenE(CH_BIGMAP, CH_SEED) /* c1642 */ : chWorldGen(CH_BIGMAP, CH_SEED))")
a = "  function chWorldGenB3(M, seed0) {"
rep(a, pathlib.Path('te_gen.js').read_text() + a)
rep("c.hill = c.pr ? c.pr.hill : near(c.xc, c.zc); if (c.hill) ha += c.a; }", "c.hill = M.teLand ? 1 /* c1642: 타입 E — 빈 곳은 전부 산 */ : c.pr ? c.pr.hill : near(c.xc, c.zc); if (c.hill) ha += c.a; }")
rep("      if (ha / tot >= 0.42 && ha / tot <= 0.58) break;", "      if (M.teLand || (ha / tot >= 0.42 && ha / tot <= 0.58)) break;")

# 4) 시작 자리 — 가운데 단락 한가운데 (대로 네거리 · 차가 서 있으면 그 옆)
a = "    if (CH_TL && CH_MAP.tdStart) return CH_MAP.tdStart.slice();"
rep(a, "    if (CH_TYPEE && CH_MAP.teStart) { const [sx, sz] = CH_MAP.teStart; for (let r = 0; r < 12; r += 0.6) for (let k = 0; k < (r ? 12 : 1); k++) { const an = k / 12 * Math.PI * 2 + r, x = sx + Math.cos(an) * r, z = sz + Math.sin(an) * r; if (!spaceOf(x, z) && freeSpot(x, z, null) && !cars.some((c) => Math.abs(c.x - x) < 2.2 && Math.abs(c.z - z) < 2.2)) return [x, z]; } return [sx, sz]; }   /* c1642: 타입 E */\n" + a)

# 5) 결과 창 — 미리 보기 (클리어 보상 없음)
a = "    else if (CH_TYPEC && !CH_BR && win) { if (chMisLeft(0) > 0) chMis[0].done = true;"
rep(a, "    else if (CH_TYPEE && !CH_BR && win) { if (chMisKind(0) === 'nodie' && !chDieN && !me.dead) chMis[0].done = true; R.push(['★', (CH_TBG ? '무적 테스트 ' : '') + '타입 E · ' + CH_DIF_NM[CH_DIF] + ' 클리어 (미리 보기 · 클리어 보상 없음)', 0, false]); R.push([`<span style=\"display:inline-flex\">${CH_DIA(chMis[0].done, 18)}</span>`, '서브 미션 ' + (chMis[0].done ? '달성' : '실패'), 0, false]); }   /* c1642: 타입 E 미리 보기 */\n" + a)
a = "CH_TYPEC ? (CH_TL ? '타입 D' : '타입 C') + ' (미리 보기) · ' + CH_DIF_NM[CH_DIF]"
rep(a, "CH_TYPEE ? '타입 E (미리 보기) · ' + CH_DIF_NM[CH_DIF] /* c1642 */ : " + a)


# ── 규칙 ──
# 6) 수치 한 곳에 · 보스 안내
a = "  const chBossI = (n, d) => n === CH_B_STG ? CH_STG_INFO[2].boss : CH_BOSS_D[d];"
rep(a, "  const CH_TEC = { street: 2, disp: 2, dozN: 2, bossN: 4 };   /* c1642: 타입 E — 길거리 하양 · 노랑 배수 · 경찰(진압 로봇 포함) 출동 배수 · 특공대 차례에 오는 불도저 수 · 보스 장갑차 수 */\n"
       "  const CH_TE_BOSS = ['장갑차 ' + CH_TEC.bossN + '대', '기관총을 쏘며 밀고 오는 장갑차 ' + CH_TEC.bossN + '대', 'tank'];\n"
       "  const chBossI = (n, d) => CH_TE ? CH_TE_BOSS /* c1642 */ : n === CH_B_STG ? CH_STG_INFO[2].boss : CH_BOSS_D[d];")
rep(": CH_STORY[k] && !CH_LIM ? '<div class=\"st\">' + CH_STORY[k] + '</div>' : '')",
    ": CH_TE ? '<div class=\"st\">사람이 넘치는 대도시. 거리마다 무리를 불릴 사람이 가득하다. 불도저가 길을 밀고 들어오고, 끝에는 장갑차 ' + CH_TEC.bossN + '대가 온다. 전부 부숴라.</div>' /* c1642 */ : CH_STORY[k] && !CH_LIM ? '<div class=\"st\">' + CH_STORY[k] + '</div>' : '')")

# 7) 길거리 하양 · 노랑 2배
rep("nY2 = chRoundP(nY * 0.8); k < nY2; k++)", "teMix = CH_TYPEE ? groups.flat().filter((t) => t === 'guard').length : 0, nY2 = chRoundP(CH_TYPEE ? (nY * 0.8 + teMix) * CH_TEC.street - teMix /* c1642: 타입 E — 길거리 노랑(혼자 + 무리에 섞인 노랑) 전체가 2배가 되게, 늘어난 몫은 혼자 다니는 노랑으로 */ : nY * 0.8); k < nY2; k++)")
a = "const whiteOut = chRoundP((CH_WHITE_OUT + houseOut) * 1.15 * CH_ONE_K * 1.2 * 0.775 * 0.75);"
rep(a, "const whiteOut = chRoundP((CH_WHITE_OUT + houseOut) * 1.15 * CH_ONE_K * 1.2 * 0.775 * 0.75 * (CH_TYPEE ? CH_TEC.street : 1) /* c1642: 타입 E — 길거리 하양 2배 */);")

# 8) 경찰 출동 2배 — 팀이 하나 더 (다른 자리에서)
rep("  function chGuardCar(B) {", "  function chGuardCar(B, more) {\n    if (CH_TYPEE && !more) for (let k = 1; k < CH_TEC.disp; k++) chGuardCar(B, true);   /* c1642: 타입 E — 사수 경찰차가 한 대 더 (다른 자리에서) */")
rep("    if (!B.firstSpot) B.firstSpot = p;", "    if (CH_TYPEE) { for (let t = 0; t < 20 && B.teSp && B.teSp.some((s) => Math.hypot(p.x - s.x, p.z - s.z) < 15); t++) p = chEdgeSpot(zi); (B.teSp = B.teSp || []).push(p); }   /* c1642: 타입 E — 한 건물에 온 차끼리 자리가 안 겹치게 */\n    if (!B.firstSpot) B.firstSpot = p;")
rep("    for (let left = n; left > 0;) {", "    for (let te = CH_TYPEE ? CH_TEC.disp : 1 /* c1642: 타입 E — 같은 출동이 한 번 더 (팀이 하나 더 · 팀마다 다른 자리) */; te > 0; te--) for (let left = n; left > 0;) {")
rep("  function chRoboOut(n, sg = false) {", "  function chRoboOut(n, sg = false) { if (CH_TYPEE && sg && !chTeRe) { chTeRe = true; for (let k = 1; k < CH_TEC.disp; k++) chRoboOut(n, true); chTeRe = false; }   /* c1642: 타입 E — 진압 로봇 팀이 하나 더 (다른 자리에서) */")

# 9) 특공대 차례 = 불도저 2대 · 보스 차례 = 장갑차 4대 (저마다 다른 방향)
rep("        if (chSf.n < chBossN()) chQueueTeam(chSf.n - 1);", "        if (chSf.n < chBossN()) { if (CH_TYPEE) chTeDozQ(); /* c1642 */ else chQueueTeam(chSf.n - 1); }")
a = "        else { teamsSpawned++; chBanner.push('boss'); teamWait.push({ boss: true, kind: chBossKind(), t: 0, seg: teamSeg(), hold: true }); }"
rep(a, "        else if (CH_TYPEE) chTeBossQ();   /* c1642: 타입 E — 장갑차 4대 · 저마다 다른 방향 */\n" + a)
rep("const w = teamWait.splice(i, 1)[0]; if (w.boss) { chSf.bossOut = true;",
    "const w = teamWait.splice(i, 1)[0]; if (w.teDz) { chBossSpawn(w.seg); cars[cars.length - 1].teW = w.teDz; }   /* c1642: 타입 E 중간 보스 — 불도저 */ else if (w.boss) { chSf.bossOut = true;")
a = "  function chQueueTeam(i) {"
rep(a, pathlib.Path('te_rules.js').read_text() + a)

# 10) 보상 — 불도저(중간 보스)는 강화제 없이 한 차례(2대)를 다 잡으면 무기 · 장비 하나 · 장갑차는 저마다 타입 A 어려움 장갑차 보상
a = "if (CHAPTER && CH_RUN && c.tank && !c.gbike /* c1562: 건바이크는 보스 강화제 없음 (무기 · 장비 하나만) */ && !c.bossLoot) {"
rep(a, "if (CHAPTER && CH_RUN && c.tank && !c.gbike /* c1562: 건바이크는 보스 강화제 없음 (무기 · 장비 하나만) */ && !(CH_TYPEE && c.teW) /* c1642: 타입 E 불도저(중간 보스)는 강화제 없음 */ && !c.bossLoot) {")
rep("if (pool.length && chTanks.every((t) => t.wreck || t === car)) dropPickup(",
    "if (pool.length && (CH_TYPEE && car.teW ? chTanks.every((t) => t.teW !== car.teW || t.wreck || t === car) /* c1642: 타입 E — 같은 차례의 불도저를 다 잡으면 */ : chTanks.every((t) => t.wreck || t === car))) dropPickup(")

# 11) 글
rep("s = !bossNext ? (chSf.n === 0 ? '특공대 도착까지 ' : '다음 특공대 출동까지 ') + left + '초'",
    "s = !bossNext ? (CH_TYPEE ? (chSf.n === 0 ? '불도저 도착까지 ' : '다음 불도저 출동까지 ') /* c1642 */ : chSf.n === 0 ? '특공대 도착까지 ' : '다음 특공대 출동까지 ') + left + '초'")
rep("boss = bk === 'boss', tbq = bk === 'tb',", "boss = bk === 'boss', tez = bk === 'tedz' /* c1642 */, tbq = bk === 'tb',")
rep("<b>${tcq ? tcq[0] : boss ? '보스 출동' : tbq ? '진압대 출동' : '특공대 출동'}</b><i>${tcq ? tcq[1] : tbq ? '진압대가 이쪽으로 온다' :",
    "<b>${tcq ? tcq[0] : boss ? '보스 출동' : tez ? '불도저 출동' : tbq ? '진압대 출동' : '특공대 출동'}</b><i>${tcq ? tcq[1] : tez ? '불도저 ' + CH_TEC.dozN + '대가 이쪽으로 온다' : tbq ? '진압대가 이쪽으로 온다' :")

# 12) 미니맵 해골 — 불도저(중간 보스)도
a = "    } else if (chSf.bossOut) {\n      for (const t of chTanks) if (!t.wreck) P.push([t.x, t.z]);"
rep(a, "    } else if (CH_TYPEE && !chSf.bossOut) { for (const t of chTanks) if (!t.wreck) P.push([t.x, t.z]);   /* c1642: 타입 E — 보스 전에 온 불도저 */\n" + a)

# 13) 미리 보기 — 에너지 안 씀
a = "(CH_TYPEC && !CH_BR) /* c1515: 타입 C 미리 보기 */ || CH_LIM /* c1320 */ || chRunOver || chSf.won) return 0;"
rep(a, "(CH_TYPEC && !CH_BR) /* c1515: 타입 C 미리 보기 */ || (CH_TYPEE && !CH_BR) /* c1642 */ || CH_LIM /* c1320 */ || chRunOver || chSf.won) return 0;")
rep("${CH_TUT || (CH_TYPEB && !CH_BR) /* c1385: 테스트 맵은 에너지 안 씀 */ ?", "${CH_TUT || (CH_TYPEB && !CH_BR) /* c1385: 테스트 맵은 에너지 안 씀 */ || (CH_TYPEE && !CH_BR) /* c1642 */ ?")


# 14) 단락이 겹치는 자리 (한 겹 순환도로) — 겹친 단락 중 하나라도 깨어 있으면 깨어 있는 곳 (안 겹치는 맵에서는 전과 같다)
a = "    for (let i = 0; i < chSecs.length; i++) { const S = chSecs[i]; if (x >= S.x0 && x <= S.x1 && z >= S.z0 && z <= S.z1) return S.live; }"
rep(a, "    { let ins = false; for (let i = 0; i < chSecs.length; i++) { const S = chSecs[i]; if (x >= S.x0 && x <= S.x1 && z >= S.z0 && z <= S.z1) { if (S.live) return true; ins = true; } } if (ins) return false; }   /* c1642: 겹친 단락(타입 E 한 겹 순환도로) — 하나라도 깨어 있으면 */")


# ── 대도시 테마 ──
# 15) 테마 함수 · 보도 바닥
a = "  function gridTexture() {"
rep(a, pathlib.Path('te_theme.js').read_text() + a)
rep("new THREE.MeshBasicMaterial({ map: gridTexture() }));", "new THREE.MeshBasicMaterial({ map: CH_TYPEE ? chTeGroundTex() /* c1642 */ : gridTexture() }));")
rep("    ground.position.set(Math.round(me.foot.x), 0, Math.round(me.foot.z));", "    { const gq = CH_TYPEE ? CH_TE_K.tile : 1;   /* c1642: 타입 E 보도 무늬는 4칸이 한 벌 */ ground.position.set(Math.round(me.foot.x / gq) * gq, 0, Math.round(me.foot.z / gq) * gq); }")
# 16) 길 · 공터 색 + 길가 띠 · 경계석
rep("    const roadMat = flatMat(0x858585), lotMat = flatMat(0xa7a294);", "    const roadMat = flatMat(CH_TYPEE ? CH_TE_COL.road : 0x858585), lotMat = flatMat(CH_TYPEE ? CH_TE_COL.lot : 0xa7a294);   /* c1642 */\n    if (CH_TYPEE) chTeFloor();")
# 17) 차선
a = "    for (const [x0, z0, x1, z1] of CH_MAP.roads) { const w = x1 - x0, d = z1 - z0; if (Math.min(w, d) > 7 || Math.max(w, d) < 9) continue;   /* c83: 짧아진 순환도로 토막에도 */"
rep(a, a.replace("of CH_MAP.roads) {", "of CH_TYPEE ? [] /* c1642: 타입 E 차선은 chTeMarks가 긋는다 */ : CH_MAP.roads) {"))
a = "    for (const [P, mat, o] of [[pos, lineMat, -0.89], [dp, dashMat, -0.895], [zp, zebraMat, -0.893]]) {"
rep(a, "    if (CH_TYPEE) chTeMarks(dq);   /* c1642 */\n" + a)
# 18) 공원 · 농구장
rep("      if (A.k === 'park') mk(A, (g, w, h) => {", "      if (A.k === 'park' && CH_TYPEE) mk(A, (g, w, h) => chTePark(g, w, h, K, A, rs));   /* c1642 */\n      else if (A.k === 'court' && CH_TYPEE) mk(A, (g, w, h) => chTeCourt(g, w, h, K));\n      else if (A.k === 'park') mk(A, (g, w, h) => {")
# 19) 길거리 소품
a = "  Object.assign(CH_PROP, CH_PROP_OUT);"
rep(a, pathlib.Path('te_props.js').read_text() + a)

pathlib.Path('c1642_patch.py').write_text('C1642_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
