# c1689: 타입 E(대도시)를 본 지도에 — A · B · C · E 네 타입이 네 칸마다 한 번씩 (괴물 로봇 타입 D는 뺀다)
s = open('c1688.mjs').read(); R = []
def rep(o, n):
    global s
    assert s.count(o) == 1, (s.count(o), o[:110]); s = s.replace(o, n); R.append((o, n))
# 맵 타입 목록
rep("CH_MAP_T = ['A', 'B', 'C'] /* c1515: 맵 타입 — 같은 타입은 연달아 안 나온다 */", "CH_MAP_T = ['A', 'B', 'C', 'E' /* c1689: 대도시 */] /* c1515: 맵 타입 — 같은 타입은 연달아 안 나온다 */")
# 기록 · 화면의 난이도는 고른 난이도 (타입 E는 판 안에서 다른 규칙 표를 쓴다)
rep("CH_TE_DIF[q] === CH_DIF)];\n", "CH_TE_DIF[q] === CH_DIF)];\n  const chDf = () => CH_BR ? CH_BR.d : CH_DIF, chDfNm = () => CH_TE && !CH_BR ? chTeDifNm() : CH_DIF_NM[chDf()];   /* c1689: 기록 · 화면에 쓰는 난이도 = 지도에서 고른 것 (타입 E는 판 안에서 CH_TE_DIF의 규칙 표를 쓴다) */\n")
rep("const chTeBossI = () => [CH_TEC.bossNm, chTeTxt(CH_TEC.boss[CH_DIF]), 'btank'];", "const chTeBossI = (d = CH_DIF) => [CH_TEC.bossNm, chTeTxt(CH_TEC.boss[d]), 'btank'];")
# 서브 미션 — 판에 들어가기 전(지도 패널)에도 타입 E를 안다
rep("const chMisK = (n, d) => CH_TE ? 'ally' /* c1685 */", "const chMisK = (n, d, te = CH_TE) => te ? 'ally' /* c1685 */")
rep("chMisAlly = (n, d) => CH_TE ? CH_TEC.ally :", "chMisAlly = (n, d, te = CH_TE) => te ? CH_TEC.ally :")
rep("const chMisTxt = (d, i, n = CH_STG) => {", "const chMisTxt = (d, i, n = CH_STG, te = CH_TE) => {")
rep("const k = chMisK(n, d); return k === 'ally' ? `동료 ${chMisAlly(n, d)}마리 모으기`", "const k = chMisK(n, d, te); return k === 'ally' ? `동료 ${chMisAlly(n, d, te)}마리 모으기`")
# 기록 열쇠
rep("CH_BR ? chBrK(CH_BR.k) + CH_DIF : (CH_TB ? 'tb' : CH_STG) + CH_DIF;", "CH_BR ? chBrK(CH_BR.k) + CH_BR.d : (CH_TB ? 'tb' : CH_STG) + CH_DIF;")
rep("const key = CH_BR ? chBrK(CH_BR.k) + CH_DIF : 'tb' + CH_DIF;", "const key = CH_BR ? chBrK(CH_BR.k) + CH_BR.d : 'tb' + CH_DIF;")
rep("const key = CH_BR ? chBrK(CH_BR.k) + CH_DIF : CH_STG + CH_DIF;", "const key = CH_BR ? chBrK(CH_BR.k) + CH_BR.d : CH_STG + CH_DIF;")
rep("R.push(['★', CH_DIF_NM[CH_DIF] + ' 첫 클리어", "R.push(['★', chDfNm() + ' 첫 클리어")
rep("R.push(['★', CH_DIF_NM[CH_DIF] + ' 클리어 (이미 받음)'", "R.push(['★', chDfNm() + ' 클리어 (이미 받음)'")
rep("'rd-anim:b:' + CH_BR.k + ':' + CH_DIF +", "'rd-anim:b:' + CH_BR.k + ':' + CH_BR.d +")
rep("'rd-br:' + CH_BR.k + ':' + CH_DIF :", "'rd-br:' + CH_BR.k + ':' + CH_BR.d :")
# 이미 받은 서브 미션 — 옛 스테이지 번호가 아니라 이 칸의 기록으로 (옛 기록이 있으면 새 칸이 시작부터 달성으로 되던 것)
rep("p = CH_RUN && !CH_TB && !CH_TE /* c1685: 스테이지 1 기록과 안 섞이게 */ && !!S[CH_STG + CH_DIF + '0'] && !!S[CH_STG + CH_DIF + '1'], m = chMis[0];", "k = chRunKey(), p = CH_RUN && !CH_TB && (!!CH_BR || !CH_TC && !CH_TE /* c1685: 미리 보기는 스테이지 1 기록과 안 섞이게 */) && !!S[k + '0'] && !!S[k + '1'] /* c1689: 갈래 칸은 그 칸의 기록 (전: 맵 번호로 옛 스테이지 기록을 봤다) */, m = chMis[0];")
# 지도 만들기 · 이미 있는 지도 (고르지도 깨지도 않은 칸만)
rep("spv: 6, tv: 3 /* c1622 */ /* c1619 */", "spv: 6, tv: 4 /* c1689 */ /* c1622 */ /* c1619 */")
rep("    if (!(CH_SV.br.gv >= 1)) {", """    if (!(CH_SV.br.tv >= 4)) { const B = CH_SV.br, fx = (c) => B.pk[c] !== undefined || B.col[c].L.some((l) => CH_DIFS.some((q) => CH_SV.clr['b' + B.ch + '_' + c + '_' + l + q])); chMtFill(B.col, B.ch, fx); B.tv = 4; chSave(); }   /* c1689: 이미 있는 지도 — 고르지도 깨지도 않은 칸만 타입 E까지 넣어 다시 */
    if (!(CH_SV.br.gv >= 1)) {""")
# 칸 시작
rep("CH_TBG = false; CH_STG = CH_TB ? 1 : col.n; CH_DIF = d; };", "CH_TBG = false; CH_TE = col.t === 'E' /* c1689 */; CH_STG = CH_TB || CH_TE ? 1 : col.n; CH_DIF = CH_TE ? CH_TE_DIF[d] : d; };")
rep("chBrGo(brS, selD); ov.remove(); go(CH_STG, selD); return; }", "chBrGo(brS, selD); ov.remove(); go(CH_STG, CH_DIF /* c1689: 타입 E는 규칙 표가 따로 */); return; }")
# 이름
rep("(col.t === 'B' ? '타입 B' : col.t === 'C' ? '타입 C' : CH_STG_INFO[col.n].nm) + (c === 9 ? '' : ' · ' + CH_DIF_NM[CH_DIF]); };", "(col.t === 'B' ? '타입 B' : col.t === 'C' ? '타입 C' : col.t === 'E' ? '타입 E' : CH_STG_INFO[col.n].nm) + (c === 9 ? '' : ' · ' + chDfNm()); };")
rep("tc = col.t === 'C' /* c1515 */, n = col.n, key = chBrK(k) + d,", "tc = col.t === 'C' /* c1515 */, te = col.t === 'E' /* c1689 */, n = col.n, key = chBrK(k) + d,")
rep("<div class=\"r\">${tb ? '타입 B' : tc ? '타입 C' : CH_STG_INFO[n].nm}</div></div>`;", "<div class=\"r\">${tb ? '타입 B' : tc ? '타입 C' : te ? '타입 E' : CH_STG_INFO[n].nm}</div></div>`;")
rep("else { const BI = chBossI(n, d); h += `<div class=\"cd cl brc\">", "else { const BI = te ? chTeBossI(CH_TE_DIF[d]) : chBossI(n, d); h += `<div class=\"cd cl brc\">")
rep("'초 안에 클리어' /* c1617 */ : chMisTxt(d, 0, n)}</div><div class=\"gi\">", "'초 안에 클리어' /* c1617 */ : chMisTxt(d, 0, n, te)}</div><div class=\"gi\">")
# 로딩 화면 — 타입 C 공장은 4곳 (전: 8곳이라고 나왔다)
rep("'<div class=\"m\">이동 공장 8곳 모두 파괴</div>'", "'<div class=\"m\">군수공장 4곳 모두 파괴</div>'")
# 화면에 나오는 스테이지 번호 — 맵 번호(1~4)가 아니라 갈래 지도의 스테이지
rep("const chRunKey = () => CH_BR ?", "const chStgNm = () => { const c = CH_BR ? +CH_BR.k.split('_')[0] : CH_STG; return c > 8 ? '대보스' : '스테이지 ' + c; };   /* c1689 */\n  const chRunKey = () => CH_BR ?")
rep("if (v && CH_RUN) v.textContent = '스테이지 ' + CH_STG + ' · ' + (CH_TYPEE ? chTeDifNm() : CH_DIF_NM[CH_DIF]);", "if (v && CH_RUN) v.textContent = chStgNm() + ' · ' + chDfNm();")
rep("S.lto = { st: CH_STG, until:", "S.lto = { st: CH_STG, nm: chStgNm() /* c1689 */, until:")
rep("<div class=\"pn2\">스테이지 ${lt.st} 클리어 기념<small>", "<div class=\"pn2\">${lt.nm || '스테이지 ' + lt.st} 클리어 기념<small>")
rep("shPay(`스테이지 ${lt.st} 클리어 기념`, SH_LTO.won,", "shPay(`${lt.nm || '스테이지 ' + lt.st} 클리어 기념`, SH_LTO.won,")
open('c1689_patch.py', 'w').write('C1689_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
