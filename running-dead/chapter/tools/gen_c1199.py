import pathlib
s = pathlib.Path('c1198.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
def cut(a, b, start=0):
    i = s.index(a, start); j = s.index(b, i + len(a)); return s[i:j]

# ── 1. 에너지: 12분 → 24분에 1 (하루 120 → 60)
rep("CH_EN_T = 12 * 60000 /* c1073: 12분마다 1 (c1049: 24분) */", "CH_EN_T = 24 * 60000 /* c1199: 24분마다 1 (하루 60) · c1073: 12분 · c1049: 24분 */")

# ── 2. 소탕 보상 전체 20% 줄임 (유전자 · 강화제)
rep("  const chSwRw = (d, p) => ({ g: Math.round(CH_CLR_G[d] * p / 100), e: Math.round(CH_SW_ENH * p / 100) });",
    "  const CH_SW_K = 0.8;   /* c1199: 소탕 보상 전체 20% 줄임 — 첫 클리어 유전자의 64% (서브 미션 전) · 80% (완료) · 강화제 12 · 15 */\n"
    "  const chSwRw = (d, p) => ({ g: Math.round(CH_CLR_G[d] * p * CH_SW_K / 100), e: Math.round(CH_SW_ENH * p * CH_SW_K / 100) });")

# ── 3. 서브 미션은 하나 — 종류가 돌아간다 · 저장은 옛 열쇠 둘을 그대로
a = cut("  const chMisTxt = (d, i, n = CH_STG) => {", "\n")
rep(a, "  const CH_MIS_K = ['ally', 'chest', 'nodie'];   /* c1199: 서브 미션은 스테이지 · 난이도마다 하나 — 동료 모으기 → 보물상자 → 한 번도 안 죽기 순서로 돌아간다 (1-쉬움부터 차례로) */\n"
       "  const chMisK = (n, d) => CH_MIS_K[(((n - 1) * 3 + 'enh'.indexOf(d)) % 3 + 3) % 3];\n"
       "  const chMisNeed = (key) => (CH_SV.sub[key + '0'] ? 0 : 1) + (CH_SV.sub[key + '1'] ? 0 : 1);   /* c1199: 아직 못 받은 몫 — 저장은 옛 열쇠 둘 (0 · 1)을 그대로 쓴다: 2 = 처음 · 1 = 옛 저장에서 하나만 깬 곳 (남은 절반) · 0 = 다 받음 */\n"
       "  const chMisTxt = (d, i, n = CH_STG) => { const k = chMisK(n, d); return k === 'ally' ? `동료 ${chMisAlly(n, d)}마리 모으기` : k === 'chest' ? `보물상자 ${chMisChest(n, d)}개 부수기` : '한 번도 안 죽기'; };   /* c1199 */")

# ── 4. 지도: 난이도 동그라미 아래 마름모 하나
rep("<span class=\"dd\">${CH_DIA(!!CH_SV.sub[n + q + '0'], 12)}${CH_DIA(!!CH_SV.sub[n + q + '1'], 12)}</span>", "<span class=\"dd\">${CH_DIA(!chMisNeed(n + q), 12)}</span>")

# ── 5. 스테이지 설명: 서브 미션 한 줄 · 보상은 옛 둘을 합친 것
a = cut("      h += `<div class=\"cd\"><div class=\"k\">서브 미션</div>${[0, 1].map((i) => {", "\n")
assert a.endswith(".join('')}</div>`;"), a[-60:]
rep(a, "      { const nd = chMisNeed(key), dn = !nd, m = nd || 2;   /* c1199: 서브 미션 하나 — 보상은 옛 둘을 합친 것 (옛 저장에서 하나만 깬 곳은 남은 절반) */\n"
       "        h += `<div class=\"cd\"><div class=\"k\">서브 미션</div><div class=\"rw ${dn ? 'got' : ''}\"><div class=\"ck\" style=\"border:0;background:none;display:flex;align-items:center;justify-content:center\">${CH_DIA(dn, 20)}</div><div class=\"lb\">${chMisTxt(d, 0, n)}</div><div class=\"gi\">${CH_GENE_I()}${CH_SUB_G * m} · ${CH_TP_I(14)}${chTpSub(n, d) * m} · ${CH_GEM_I(14)}${CH_GEM_SUB * m}</div></div></div>`; }")

# ── 6. 소탕 보상 돋보기: 서브 미션 전 · 완료 (옛 저장에서 하나만 깬 곳이면 가운데 칸 하나 더)
a = cut("    const swInfo = () => {", "    const chSweep = () => {")
rep(a, "    const swInfo = () => {   /* c1199: 소탕 보상 — 서브 미션 전 · 완료 (첫 클리어 유전자의 64 · 80%) · c1041 */\n"
       "      const key = selN + selD, p = chSwPct(key), C = p === 90 ? [80, 90, 100] : [80, 100], on = (q) => (q === p ? ' class=\"on\"' : '');\n"
       "      swPop(`<div class=\"t\">소탕 보상</div>` +\n"
       "        `<table><tr><th></th>${C.map((q) => `<th${on(q)}>${q === 100 ? '서브 미션 완료' : q === 90 ? '절반 완료' : '서브 미션 전'}<small class=\"dm\">${CH_DIA(q === 100, 18)}</small></th>`).join('')}</tr>` +\n"
       "        `<tr><td class=\"k\">${CH_GENE_I(16)}유전자</td>${C.map((q) => `<td${on(q)}>${chSwRw(selD, q).g}</td>`).join('')}</tr>` +\n"
       "        `<tr><td class=\"k\"><span class=\"ei\">${chEnhImg('taser', 16)}</span>강화제</td>${C.map((q) => `<td${on(q)}>${chSwRw(selD, q).e}</td>`).join('')}</tr></table>` +\n"
       "        `<ul><li>서브 미션을 깨면 보상 +25%</li><li>강화제 ${CH_EU_TABS.length}종을 골고루 나눠줍니다<span class=\"ei6\">${CH_EU_TABS.map((k) => chEnhImg(k, 22)).join('')}</span></li></ul>`); };\n")

# ── 7. 로딩 화면 · 목표 창: 서브 미션 한 줄
rep("[0, 1].map((i) => '<div class=\"m\">· ' + chMisTxt(CH_DIF, i) + '</div>').join('')", "'<div class=\"m\">· ' + chMisTxt(CH_DIF, 0) + '</div>'")
rep("[0, 1].map((i) => '<div>· ' + chMisTxt(CH_DIF, i) + '</div>').join('')", "'<div>· ' + chMisTxt(CH_DIF, 0) + '</div>'")

# ── 8. 판 안의 서브 미션 상태: 하나 (옛 열쇠 둘 다 있으면 이미 받은 것) · 판마다 처음부터
a = cut("  const chMis = [0, 1].map((i) => {", "\n")
rep(a, "  const chMis = [{}], chMisInit = () => { const S = CH_SV.sub || {}, p = CH_RUN && !!S[CH_STG + CH_DIF + '0'] && !!S[CH_STG + CH_DIF + '1'], m = chMis[0]; m.done = p; m.shown = p; m.prev = p; delete m.fz; }; chMisInit();   /* c1199: 서브 미션 하나 (옛 열쇠 둘 다 있으면 이미 받은 것) */   /* c648: 이미 받은 미션은 처음부터 달성 */")

# ── 9. 경보 창의 서브 미션 글
rep("서브 미션<br>${chMisText(0)}<br>${chMisText(1)}</div>", "서브 미션<br>${chMisText(0)}</div>")
a = cut("  function chMisText(i) {", "\n")
rep(a, "  function chMisText(i) { const k = chMisKind(i), ch = chMisChest(CH_STG, CH_DIF), al = chMisAlly(CH_STG, CH_DIF), m = k === 'ally' ? `동료 ${al}마리 모으기 (${chMisAllyN()}/${al})` : k === 'chest' ? `보물상자 ${ch}개 부수기 (${Math.min(ch, chChestN)}/${ch})` : chMisTxt(CH_DIF, i) + (chMisBad(i) ? ' (실패)' : ''); return (chMis[i].done ? '✓ ' : '· ') + m; }   /* c1199: 서브 미션 하나 */   /* c635 */")

# ── 10. 부활 = 한 번 죽은 것 (서브 미션 '안 죽기')
rep("if (CHAPTER) { chRevN = chReviveN(); chInvT = chReviveInv(); }", "if (CHAPTER) { chRevN = chReviveN(); chInvT = chReviveInv(); chDieN++;   /* c1199: 이번 판에 죽은 횟수 (서브 미션 '안 죽기') */ }")
rep("  let chRbT = 0, chRbOn = false, chRb10 = false, chRb20 = false;   /* c1169 */", "  let chRbT = 0, chRbOn = false, chRb10 = false, chRb20 = false, chDieN = 0 /* c1199: 이번 판에 죽은 (부활한) 횟수 */;   /* c1169 */")
rep("  function chDispReset() { chDispT = -1; chDispStage = 0; chRbT = 0; chRbOn = false; chRb10 = false; chRb20 = false;",
    "  function chDispReset() { chDispT = -1; chDispStage = 0; chRbT = 0; chRbOn = false; chRb10 = false; chRb20 = false; chDieN = 0; chChestN = 0; chMisInit(); chMisQ.length = 0;   /* c1199: 서브 미션에 쓰는 기록 (죽은 횟수 · 부순 상자 · 달성 표시)도 판마다 처음부터 */")

# ── 11. 결과 정산: 서브 미션 하나 = 옛 둘을 합친 보상 (열쇠 둘을 한꺼번에) · '안 죽기'는 클리어하는 순간에 판정
a = cut("      chMis.forEach((m, i) => { const k = key + i; if (m.done && !CH_SV.sub[k]) {", "\n")
assert a.endswith("CH_SV.sub[k] = 1; } });"), a[-60:]
rep(a, "      if (chMisKind(0) === 'nodie' && !chDieN && !me.dead) chMis[0].done = true;   /* c1199: '안 죽기'는 결과 창이 뜨는 순간에 판정 (클리어가 정해진 뒤 4초 사이에 죽거나 부활해도 안 됨) */\n"
       "      { const nd = chMisNeed(key); if (chMis[0].done && nd) { add += CH_SUB_G * nd; R.push([`<span style=\"display:inline-flex\">${CH_DIA(true, 18)}</span>`, '서브 미션 · ✦+' + chTpSub(CH_STG) * nd + ' · 💎+' + CH_GEM_SUB * nd, CH_SUB_G * nd, true]); CH_SV.gem = (CH_SV.gem || 0) + CH_GEM_SUB * nd; CH_SV.sub[key + '0'] = 1; CH_SV.sub[key + '1'] = 1; } }   /* c1199: 서브 미션 하나 = 옛 둘을 합친 보상 (옛 저장에서 하나만 받았던 곳은 남은 절반) */   /* c875: 서브 미션 보석 5 · c843: 3 */")
rep("+ [0, 1].map((i) => { const dn = chMis[i].done, cx = lost && dn && !chMis[i].prev;", "+ [0].map((i) => { const dn = chMis[i].done, cx = lost && dn && !chMis[i].prev;")

# ── 12. 달성 연출: '서브 미션' · 보상은 남은 몫
rep("const key = CH_STG + CH_DIF + i, got = !!CH_SV.sub[key], el = document.createElement('div'); el.id = 'misx';", "const nd = chMisNeed(CH_STG + CH_DIF), got = !nd, el = document.createElement('div'); el.id = 'misx';   /* c1199 */")
rep("<div class=\"t1\">서브 미션 ${i + 1}</div>", "<div class=\"t1\">서브 미션</div>")
rep("${CH_GENE_I(24)}${got ? '' : '+'}${CH_SUB_G}</div>", "${CH_GENE_I(24)}${got ? '' : '+'}${CH_SUB_G * (nd || 2)}</div>")

# ── 13. 종류 · 아이콘 · 왼쪽 위 글
rep("  const CH_MIS_ZOMB = '<span class=\"mi me\">🧟</span>', CH_MIS_CLK = '<span class=\"mi me\">⏱️</span>';", "  const CH_MIS_ZOMB = '<span class=\"mi me\">🧟</span>', CH_MIS_CLK = '<span class=\"mi me\">⏱️</span>', CH_MIS_SKULL = '<span class=\"mi me\">💀</span>' /* c1199: 안 죽기 */;")
a = cut("  function chMisKind(i) {", "  function chMisLeft(i) {")
rep(a, "  function chMisKind(i) { return chMisK(CH_STG, CH_DIF); }   // c1199: 서브 미션 하나 — 'ally' · 'chest' · 'nodie'   // c662\n"
       "  const chMisBad = (i) => { const k = chMisKind(i); return !chMis[i].done && (k === 'time' ? chMisLeft(i) <= 0 : k === 'nodie' && chDieN > 0); };   // c1199: 이번 판엔 못 깬다 (한 번 죽었다 · 시간이 지났다)\n")
a = "    if (k === 'chest') { const ch = chMisChest(CH_STG, CH_DIF); return `${m.done ? ch : Math.min(ch, chChestN)}/${ch}`; }\n"
rep(a, a + "    if (k === 'nodie') return chMisBad(i) ? '실패' : '안 죽기';   // c1199\n")
rep("return k === 'chest' ? CH_MIS_CHEST : k === 'ally' ? CH_MIS_ZOMB : CH_MIS_CLK; };", "return k === 'chest' ? CH_MIS_CHEST : k === 'ally' ? CH_MIS_ZOMB : k === 'nodie' ? CH_MIS_SKULL : CH_MIS_CLK; };")

# ── 14. 돋보기 (서브 미션 자세히): 한 줄 · 보상은 남은 몫
rep("    const rows = [0, 1].map((i) => { const m = chMis[i], k = chMisKind(i), fail = !m.done && k === 'time' && chMisLeft(i) <= 0;",
    "    const rows = [0].map((i) => { const m = chMis[i], k = chMisKind(i), fail = chMisBad(i), nd = chMisNeed(CH_STG + CH_DIF) || 2;   /* c1199 */")
rep(": fail ? '실패' : k === 'time' ? `남은 시간 ${Math.floor(chMisLeft(i) / 60)}:${String(Math.floor(chMisLeft(i) % 60)).padStart(2, '0')}` : '진행 중 ' + chMisShort(i);",
    ": fail ? (k === 'nodie' ? '실패 · 이번 판에 한 번 죽었습니다' : '실패') : k === 'time' ? `남은 시간 ${Math.floor(chMisLeft(i) / 60)}:${String(Math.floor(chMisLeft(i) % 60)).padStart(2, '0')}` : k === 'nodie' ? '진행 중 · 부활하면 실패' : '진행 중 ' + chMisShort(i);")
rep("${CH_GENE_I(15)}${CH_SUB_G}</span><span style=\"display:inline-flex;align-items:center;gap:2px\">${CH_TP_I(14)}${chTpSub(CH_STG, CH_DIF)}</span><span style=\"display:inline-flex;align-items:center;gap:2px\">${CH_GEM_I(14)}${CH_GEM_SUB}</span>",
    "${CH_GENE_I(15)}${CH_SUB_G * nd}</span><span style=\"display:inline-flex;align-items:center;gap:2px\">${CH_TP_I(14)}${chTpSub(CH_STG, CH_DIF) * nd}</span><span style=\"display:inline-flex;align-items:center;gap:2px\">${CH_GEM_I(14)}${CH_GEM_SUB * nd}</span>")

# ── 15. 왼쪽 위 표시: 한 줄 · 실패하면 빨갛게 톡
rep("chMisEl.innerHTML = '<div class=\"rs\"><div class=\"r\"></div><div class=\"r\"></div></div>';", "chMisEl.innerHTML = '<div class=\"rs\"><div class=\"r\"></div></div>';   /* c1199: 한 줄 */")
rep("    for (let i = 0; i < 2; i++) { const r = chMisEl.lastChild.children[i], on = !!chMis[i].done, t = chMisShort(i), bad = !on && chMisKind(i) === 'time' && chMisLeft(i) <= 0, key = (on ? 1 : 0) + (bad ? 'x' : '') + t;",
    "    for (let i = 0; i < 1; i++) { const r = chMisEl.lastChild.children[i], on = !!chMis[i].done, t = chMisShort(i), bad = chMisBad(i), key = (on ? 1 : 0) + (bad ? 'x' : '') + t;   /* c1199 */")
rep("      const was = r.dataset.on === '1'; r.dataset.k = key; r.dataset.on = on ? '1' : '0';", "      const was = r.dataset.on === '1', wasB = r.classList.contains('bad'); r.dataset.k = key; r.dataset.on = on ? '1' : '0';")
rep("      if (on && !was) { r.classList.remove('pop'); void r.offsetWidth; r.classList.add('pop'); } }", "      if ((on && !was) || (bad && !wasB)) { r.classList.remove('pop'); void r.offsetWidth; r.classList.add('pop'); } }")

# ── 16. 판정: 종류대로 하나
a = cut("    if (CH_TYPEB) { const B = CH_MIS_B[CH_DIF]; if (!chMis[0].done && chB && chB.chkCap", "    if (chMisQ.length && !paused && !chRunOver && !document.getElementById('misx')) chMisPop(chMisQ.shift());")
assert a.count('\n') == 4, a.count('\n')
rep(a, "    { const m = chMis[0], k = chMisKind(0);   /* c1199: 서브 미션 하나 — 종류대로 판정 ('안 죽기'는 여기서 안 본다 — 결과 창이 뜨는 순간에 판정) */\n"
       "      if (!m.done && (k === 'ally' ? chMisAllyN() >= chMisAlly(CH_STG, CH_DIF) : k === 'chest' && chChestN >= chMisChest(CH_STG, CH_DIF))) m.done = true;\n"
       "      if (m.done && !m.shown) { m.shown = true; if (!chSf.won) chMisQ.push(0); } }   // c545: 서브 미션 달성 연출\n")

# ── 17. 왼쪽 위 서브 미션이 한 줄이 됐으니 그 아래 유전자 칸을 올린다
rep("#gene{top:calc(70px + env(safe-area-inset-top, 0px))!important}", "#gene{top:calc(54px + env(safe-area-inset-top, 0px))!important}")   # c1199: 70 → 54 (한 줄 16px 만큼)

pathlib.Path('c1199_patch.py').write_text('C1199_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
