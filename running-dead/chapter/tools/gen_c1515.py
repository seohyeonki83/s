import pathlib
s = pathlib.Path('c1514.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))

# ── 플래그 · 상수
rep("let CH_TB = !!window.__tb, CH_TBG = !!window.__tbg;",
    "let CH_TB = !!window.__tb, CH_TBG = !!window.__tbg, CH_TC = !!window.__tc /* c1515: 타입 C */; const CH_TC_ALLY = { e: 20, n: 30, h: 40 } /* c1515: 타입 C 서브 미션 — 동료 모으기 */, CH_TC_A = 25.06 /* c1515: 타입 C 팔각형 맵 — 중심에서 변까지 (넓이 = 타입 A 큰 단락의 절반) */, CH_TC_R = CH_TC_A / Math.cos(Math.PI / 8) /* 중심에서 꼭짓점까지 */, CH_MAP_T = ['A', 'B', 'C'] /* c1515: 맵 타입 — 같은 타입은 연달아 안 나온다 */;")

# ── 서브 미션 (타입 C = 동료 20 · 30 · 40)
rep("const chMisK = (n, d) => CH_MIS_K[", "const chMisK = (n, d) => CH_TC ? 'ally' /* c1515 */ : CH_MIS_K[")
rep("chMisAlly = (n, d) => d === 'e' ? 30", "chMisAlly = (n, d) => CH_TC ? CH_TC_ALLY[d] /* c1515 */ : d === 'e' ? 30")

# ── 맵 타입 — A · B · C 랜덤, 연달아 같은 타입 없음
rep("for (let c = 1; c <= 8; c++) { col[c].t = Math.random() < 0.5 ? 'A' : 'B';",
    "for (let c = 1; c <= 8; c++) { const T = CH_MAP_T.filter((t) => c === 1 || t !== col[c - 1].t); col[c].t = T[Math.floor(Math.random() * T.length)]; /* c1515: A · B · C 중 랜덤 — 바로 앞 칸과 같은 타입은 안 나온다 */")
rep("    return CH_SV.br; };",
    "    if (!(CH_SV.br.tv >= 1)) { const B = CH_SV.br, fx = (c) => B.pk[c] !== undefined || B.col[c].L.some((l) => ['e', 'n', 'h'].some((q) => CH_SV.clr['b' + B.ch + '_' + c + '_' + l + q]));   /* c1515: 이미 있는 지도 — 아직 고르지도 깨지도 않은 칸만 A · B · C로 다시 (앞뒤 칸과 같은 타입 없이) */\n"
    "      for (let c = 1; c <= 8; c++) { if (fx(c)) continue; const T = CH_MAP_T.filter((t) => (c === 1 || t !== B.col[c - 1].t) && (c === 8 || !fx(c + 1) || t !== B.col[c + 1].t)); B.col[c].t = T[Math.floor(Math.random() * T.length)]; } B.tv = 1; chSave(); }\n"
    "    return CH_SV.br; };")
rep("CH_TB = col.t === 'B'; CH_TBG = false;", "CH_TB = col.t === 'B'; CH_TC = col.t === 'C' /* c1515 */; CH_TBG = false;")
rep("(col.t === 'B' ? '타입 B' : CH_STG_INFO[col.n].nm)", "(col.t === 'B' ? '타입 B' : col.t === 'C' ? '타입 C' : CH_STG_INFO[col.n].nm)")

# ── 스테이지 패널
rep("tb = col.t === 'B', n = col.n", "tb = col.t === 'B', tc = col.t === 'C' /* c1515 */, n = col.n")
rep("${tb ? '타입 B' : CH_STG_INFO[n].nm}", "${tb ? '타입 B' : tc ? '타입 C' : CH_STG_INFO[n].nm}")
rep("${tb ? CH_TB_SUBT[d] + '초 안에 클리어' : chMisTxt(d, 0, n)}", "${tb ? CH_TB_SUBT[d] + '초 안에 클리어' : tc ? '동료 ' + CH_TC_ALLY[d] + '마리 모으기' : chMisTxt(d, 0, n)}")
rep("else { const BI = chBossI(n, d); h += `<div class=\"cd cl brc\">",
    "else if (tc) h += `<div class=\"cd cl brc\"><div class=\"tx\"><div class=\"k\">클리어 조건</div><div class=\"v\">공장 파괴</div><div class=\"bn\">이동 공장 8곳 모두 파괴</div></div><img src=\"${CH_TC_IMG}\" alt=\"\"></div>`;   /* c1515 */\n      else { const BI = chBossI(n, d); h += `<div class=\"cd cl brc\">")

# 패널 그림 (이동 공장 — 위에서 본 모습 · 바퀴 4)
IMG = ("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 200 116'><rect width='200' height='116' fill='#2b2f2a'/><rect width='200' height='116' fill='#3c4136' opacity='.5'/>"
       "<g transform='translate(100 58) rotate(-18)'>"
       "<rect x='-50' y='-46' width='30' height='16' rx='3' fill='#0d0f12'/><rect x='20' y='-46' width='30' height='16' rx='3' fill='#0d0f12'/><rect x='-50' y='30' width='30' height='16' rx='3' fill='#0d0f12'/><rect x='20' y='30' width='30' height='16' rx='3' fill='#0d0f12'/>"
       "<rect x='-56' y='-36' width='112' height='72' rx='4' fill='#12161a'/><rect x='-53' y='-33' width='106' height='66' fill='#5f6974'/><rect x='-49' y='-29' width='98' height='58' fill='#77818c'/>"
       "<rect x='44' y='-20' width='9' height='40' fill='#f2c230'/><rect x='46' y='-16' width='6' height='32' fill='#ff8a1e'/>"
       "<circle cx='-22' cy='-8' r='15' fill='#23292e'/><circle cx='-22' cy='-8' r='12.5' fill='#9aa4ae'/><rect x='-35' y='-11' width='26' height='6' fill='#4a535c'/><rect x='-25' y='-21' width='6' height='26' fill='#4a535c'/>"
       "<circle cx='-38' cy='18' r='6' fill='#15181b'/><circle cx='-24' cy='18' r='6' fill='#15181b'/><circle cx='14' cy='16' r='4' fill='#ff3030'/></g></svg>")
rep("  const chBrK = (k) => 'b' + chBrM().ch", "  const CH_TC_IMG = 'data:image/svg+xml,' + encodeURIComponent(\"" + IMG + "\");   /* c1515: 타입 C 패널 그림 */\n  const chBrK = (k) => 'b' + chBrM().ch")

# ── B 테스트 → C 테스트 (미리 보기)
rep("B 테스트</div>${['e', 'n', 'h', 'g'].map((q) => `<i class=\"tbd\" data-tbd=\"${q}\" style=\"width:24px;height:24px;border-radius:50%;box-sizing:border-box;border:2px solid ${(CH_SV.tbc || {})[q]",
    "C 테스트</div>${['e', 'n', 'h', 'g'].map((q) => `<i class=\"tbd\" data-tbd=\"${q}\" style=\"width:24px;height:24px;border-radius:50%;box-sizing:border-box;border:2px solid ${(CH_SV.tcc || {})[q]")
rep("CH_TB = true; CH_TBG = cb.dataset.tbd === 'g';", "CH_TC = true /* c1515: 타입 C 미리 보기 (전: 타입 B 테스트) */; CH_TBG = cb.dataset.tbd === 'g';")
rep("if (nm === 'rd-tb:g') {", "if (nm === 'rd-tc:g') { CH_TC = true; CH_TBG = true; CH_STG = 1; CH_DIF = 'e'; res('m'); return; }   /* c1515: 타입 C 미리 보기 '다시 하기' */\n    if (nm.startsWith('rd-tc:') && CH_DIF_NM[nm.slice(6)]) { CH_TC = true; CH_STG = 1; CH_DIF = nm.slice(6); res('m'); return; }\n    if (nm === 'rd-tb:g') {")

# ── 로딩 화면 · 목표 창
rep("(CH_TB ? '거점 파괴' /* c1404 */ :", "(CH_TB ? '거점 파괴' /* c1404 */ : CH_TC ? '공장 파괴' /* c1515 */ :")
rep("(CH_TB ? '<div class=\"m\">제한 시간 '", "(CH_TC ? '<div class=\"m\">이동 공장 8곳 모두 파괴</div>' : CH_TB ? '<div class=\"m\">제한 시간 '")
rep("(CH_TB ? '<div class=\"st\">", "(CH_TC ? '<div class=\"st\">사방의 이동 공장이 병력을 쏟아내며 조여 온다. 다 다가오기 전에 무리를 모아 공장을 하나씩 부숴라.</div>' : CH_TB ? '<div class=\"st\">")
rep("CH_TYPEB ? '거점 파괴' /* c1404 */ : CH_RUN ?", "CH_TYPEB ? '거점 파괴' /* c1404 */ : CH_TYPEC ? '공장 파괴' /* c1515 */ : CH_RUN ?")

rep("const CH_TYPEB = CH_RUN && CH_TB && !CH_LIM;", "const CH_TYPEB = CH_RUN && CH_TB && !CH_LIM; const CH_TYPEC = CH_RUN && CH_TC && !CH_TB && !CH_LIM;   /* c1515 */")

# ── 맵 — 빈 팔각형 (한계 도전 빈 맵 바탕 · 지도 창 = 팔각형을 감싸는 정사각형)
i0 = s.index("const CH_MAP = CH_LIM ? {") + len("const CH_MAP = CH_LIM ? ")
i1 = s.index(" : CH_BASE", i0)
lim = s[i0:i1]
mmo = '"mm":{"x0":-60,"z0":-60,"x1":60,"z1":60}'
assert lim.count(mmo) == 1
r = 27.12
tcm = lim.replace(mmo, '"mm":{"x0":-%.2f,"z0":-%.2f,"x1":%.2f,"z1":%.2f}' % (r, r, r, r))
rep("const CH_MAP = CH_LIM ? {", "const CH_MAP = CH_TYPEC ? " + tcm + " /* c1515: 타입 C — 팔각형 (빈 맵) */ : CH_LIM ? {")

# 팔각형 경계 — 바깥 네 귀퉁이 어둡게 + 여덟 변에 띠
rep("  const MM_S = Math.min(",
    "  if (CH_TYPEC) {   /* c1515: 타입 C 팔각형 경계 */\n"
    "    const mat = new THREE.MeshBasicMaterial({ color: 0x050507, transparent: true, opacity: 0.65, depthWrite: false }), band = new THREE.MeshBasicMaterial({ color: 0xff6a6a, transparent: true, opacity: 0.55, depthWrite: false }), Q = CH_TC_R + 0.2, sh = new THREE.Shape([new THREE.Vector2(-Q, -Q), new THREE.Vector2(Q, -Q), new THREE.Vector2(Q, Q), new THREE.Vector2(-Q, Q)]);\n"
    "    sh.holes.push(new THREE.Path(Array.from({ length: 8 }, (_, k) => new THREE.Vector2(Math.cos(k * Math.PI / 4) * CH_TC_R, Math.sin(k * Math.PI / 4) * CH_TC_R))));\n"
    "    { const q = new THREE.Mesh(new THREE.ShapeGeometry(sh).rotateX(-Math.PI / 2), mat); q.position.y = 0.03; q.renderOrder = -0.6; q.frustumCulled = false; scene.add(q); }\n"
    "    const L = 2 * CH_TC_R * Math.sin(Math.PI / 8); for (let k = 0; k < 8; k++) { const a = Math.PI / 8 + k * Math.PI / 4, q = new THREE.Mesh(new THREE.PlaneGeometry(0.18, L + 0.18).rotateX(-Math.PI / 2), band); q.position.set(Math.cos(a) * CH_TC_A, 0.031, Math.sin(a) * CH_TC_A); q.rotation.y = -a; q.renderOrder = -0.6; q.frustumCulled = false; scene.add(q); }\n"
    "  }\n"
    "  const MM_S = Math.min(")
rep("    for (const car of cars) {                 // 경찰차도 (v174)",
    "    if (CH_TYPEC) { for (const b of bodies) if (!b.sleep && !b.tbFac) chTcClamp(b.foot, b.vel, b.r || BODY, false); for (const car of cars) chTcClamp(car, car, CAR_L * ckl(car) / 2, true); }   /* c1515: 팔각형 밖으로 못 나간다 */\n"
    "    for (const car of cars) {                 // 경찰차도 (v174)")

# ── 시작 · 틱 (경찰 · 시민 · 차 · 출동 · 드론 없음)
rep("if (CHAPTER && !CH_LIM) chTrafficTick(dt);", "if (CHAPTER && !CH_LIM && !CH_TYPEC /* c1515 */) chTrafficTick(dt);")
rep("if (CHAPTER && !CH_LIM) chDispatchTick(dt);", "if (CHAPTER && !CH_LIM && !CH_TYPEC /* c1515: 경찰 · 난이도 출동 없음 */) chDispatchTick(dt);")
rep("if (CHAPTER && !CH_LIM) { chRespawnTick(dt);", "if (CHAPTER && !CH_LIM && !CH_TYPEC) { chRespawnTick(dt);")
rep("if (CH_NOHUM || CH_LIM /* c1320 */) chPopReset();", "if (CH_NOHUM || CH_LIM /* c1320 */ || CH_TYPEC /* c1515: 시민 없음 */) chPopReset();")
rep("if (!CH_LIM) chSafes();", "if (!CH_LIM && !CH_TYPEC) chSafes();")
rep("if (!CH_LIM) chFurnPlace();", "if (!CH_LIM && !CH_TYPEC) chFurnPlace();")
rep("if (!CH_LIM) chDecoPlace();", "if (!CH_LIM && !CH_TYPEC) chDecoPlace();")
rep("if (!CH_TUT && !CH_LIM /* c1320 */) { chCull15();", "if (!CH_TUT && !CH_LIM /* c1320 */ && !CH_TYPEC) { chCull15();")
rep("if (CH_TYPEB) chTbSetup();", "if (CH_TYPEB) chTbSetup(); if (CH_TYPEC) chTcSetup();")
rep("if (CH_RUN && !CH_LIM) { chStartAllies();", "if (CH_TYPEC) chStartW = null;   /* c1515: 시작 하양 없음 */ if (CH_RUN && !CH_LIM) { chStartAllies();")
rep("if (!CH_LIM) chTrReset();", "if (!CH_LIM && !CH_TYPEC) chTrReset();")
rep("if (!chDroneOn && !CH_LIM &&", "if (!chDroneOn && !CH_LIM && !CH_TYPEC &&")
rep("chDiscTick(dt);   /* c869", "if (!CH_TYPEC) chDiscTick(dt);   /* c1515: 타입 C — 처음 발견 보정 없음 */   /* c869")
rep("if (CH_RUN) chRunTick(dt);", "if (CH_RUN) chRunTick(dt);\n    if (CH_TYPEC) { chTcTick(dt); chSfHud(); return; }   /* c1515: 타입 C — 특공대 · 보스 없음 · 공장 8곳을 다 부수면 클리어 */")
rep("c.timer = CH_LIM ? 0 /* c1507", "c.timer = CH_LIM || CH_TYPEC /* c1515 */ ? 0 /* c1507")

# ── 목표 표시
rep("if (CH_TYPEB) return '거점 파괴';", "if (CH_TYPEC) return '공장 파괴 · 남은 공장 ' + (chC ? chC.fac.filter((M) => !M.dead).length : 8);   /* c1515 */\n    if (CH_TYPEB) return '거점 파괴';")
rep("if (CH_TYPEB) { if (chB) { if (mmBig", "if (CH_TYPEC) { if (chC) for (const M of chC.fac) if (!M.dead) P.push([M.x, M.z]); return P; }   /* c1515: 공장마다 해골 */\n    if (CH_TYPEB) { if (chB) { if (mmBig")
rep("const on = CH_TYPEB ? !!chB", "const on = CH_TYPEC ? !!chC && !chSf.won && !chRunOver /* c1515 */ : CH_TYPEB ? !!chB")

# ── 결과 (미리 보기는 보상 없음)
rep("    else if (CH_RUN && win) {",
    "    else if (CH_TYPEC && !CH_BR && win) { R.push(['★', (CH_TBG ? '무적 테스트 ' : '') + '타입 C · ' + CH_DIF_NM[CH_DIF] + ' 클리어 (미리 보기 · 클리어 보상 없음)', 0, false]); R.push([`<span style=\"display:inline-flex\">${CH_DIA(chMis[0].done, 18)}</span>`, '서브 미션 ' + (chMis[0].done ? '달성' : '실패'), 0, false]); if (!CH_TBG) (CH_SV.tcc = CH_SV.tcc || {})[CH_DIF] = 1; }   /* c1515: 타입 C 미리 보기 */\n"
    "    else if (CH_RUN && win) {")
rep("CH_TYPEB ? 'rd-tb:' + (CH_TBG ? 'g' : CH_DIF)", "CH_TYPEC ? 'rd-tc:' + (CH_TBG ? 'g' : CH_DIF) /* c1515 */ : CH_TYPEB ? 'rd-tb:' + (CH_TBG ? 'g' : CH_DIF)")
rep("if (!CH_RUN || CH_TYPEB /* c1385: 테스트 맵 — 에너지 안 씀 */", "if (!CH_RUN || CH_TYPEB /* c1385: 테스트 맵 — 에너지 안 씀 */ || (CH_TYPEC && !CH_BR) /* c1515: 타입 C 미리 보기 */")

# ── 방패 군인 — 들고 있을 때 앞쪽(±90도)에서 받는 피해 1/3
rep("if (CH_TBG && v === me) return;   /* c1402",
    "if (CHAPTER && v && v.tcSh && v.tcUp && a && a.foot && v.hp > 0 && (a.foot.x - v.foot.x) * Math.cos(v.shA) + (a.foot.z - v.foot.z) * Math.sin(v.shA) > 0) dmg /= 3;   /* c1515: 방패 군인 — 방패를 든 동안 앞에서 오는 피해 1/3 */\n"
    "    if (CH_TBG && v === me) return;   /* c1402")
rep("if (c.state === 'fight') {               // 수비형",
    "if (CHAPTER && c.tcSh && chTcShMove(c, dt)) return;   /* c1515: 방패 군인 — 방패를 들고 천천히 다가온다 (붙으면 방패를 내리고 때린다) */\n"
    "    if (c.state === 'fight') {               // 수비형")

rep("        if (b.kind !== 'citizen' || b.bBoss || b.dead) continue;", "        if (b.kind !== 'citizen' || b.bBoss || b.dead || b.tcFac || b.tcU === 'cs' || b.tcU === 'shs' /* c1515: 이동 공장 · 전투군인 · 방패 군인은 다른 적 소개로 안 뜬다 */) continue;")

rep("CH_BR ? chBrTitle() : CH_TYPEB ? '타입 B (테스트) · ' + CH_DIF_NM[CH_DIF] :", "CH_BR ? chBrTitle() : CH_TYPEC ? '타입 C (미리 보기) · ' + CH_DIF_NM[CH_DIF] : CH_TYPEB ? '타입 B (테스트) · ' + CH_DIF_NM[CH_DIF] :")

# ── 타입 C 본체
TC = r'''  /* ── c1515: 타입 C — 팔각형 맵 · 꼭짓점마다 이동 공장 (2분 동안 가운데로 다가와 처음 거리의 1/3에서 선다) · 공장 8곳을 다 부수면 클리어
     출동 = 20초 쿨타임을 살아 있는 공장이 나눠 갖는다 (한 바퀴마다 순서 랜덤) · 공장이 하나 부서질 때마다 쿨타임 2초 ↓
     출동 종류 = 시간 따라 (분대 0분 · 소대 1분 · 전투군인 2분 · 방패대 3분이 꼭짓점인 삼각형 가중치 · 3분 뒤엔 방패대만) */
  const CH_TC_FAC_S = 3.4, CH_TC_MOVE = 120, CH_TC_STOP = 1 / 3, CH_TC_CD = 20, CH_TC_CD_DN = 2;
  let chC = null;
  function chTcClamp(p, v, r, car) {           // 팔각형 안으로 — 여덟 변마다 밖으로 나간 만큼 되돌리고 밖으로 가는 속도는 버린다
    for (let k = 0; k < 8; k++) { const a = Math.PI / 8 + k * Math.PI / 4, nx = Math.cos(a), nz = Math.sin(a), d = p.x * nx + p.z * nz - (CH_TC_A - r); if (d <= 0) continue;
      p.x -= nx * d; p.z -= nz * d; if (car) { const vn = v.vx * nx + v.vz * nz; if (vn > 0) { v.vx -= nx * vn; v.vz -= nz * vn; } } else if (v) { const vn = v.x * nx + v.y * nz; if (vn > 0) { v.x -= nx * vn; v.y -= nz * vn; } } }
  }
  function chTcMachine(i) {                     // 이동 공장 — 바퀴 4 · 앞(가운데 쪽)에 출고 문 · 환풍기 · 굴뚝 · 경고등 (체력 = 타입 B 공장)
    const a = i * Math.PI / 4, D0 = CH_TC_R - 2.75, ux = -Math.cos(a), uz = -Math.sin(a), S = CH_TC_FAC_S, H = S / 2, DW = 1.35, x = -ux * D0, z = -uz * D0;
    const g = new THREE.Group(), P = (w, h) => new THREE.PlaneGeometry(w, h).rotateX(-Math.PI / 2), C = (r0, r1, n) => (r0 ? new THREE.RingGeometry(r0, r1, n) : new THREE.CircleGeometry(r1, n)).rotateX(-Math.PI / 2);
    const add = (m, px, pz, par = g) => { m.position.set(px, 0, pz); par.add(m); return m; }, F = (w, h, col, ro, op) => chTbFlat(P(w, h), col, ro, op), D = (r0, r1, n, col, ro) => chTbFlat(C(r0, r1, n), col, ro);
    const wh = []; for (const sx of [-1, 1]) for (const sz of [-1, 1]) { const w = new THREE.Group(); add(w, sx * (H - 0.62), sz * (H + 0.1)); add(F(1.04, 0.5, 0x0d0f12, -0.452), 0, 0, w); const tr = []; for (let j = 0; j < 4; j++) tr.push(add(F(0.07, 0.44, 0x41474e, -0.451), 0, 0, w)); add(F(0.3, 0.2, 0x9aa3ad, -0.45), 0, 0, w); wh.push(tr); }   // 바퀴 넷 — 양옆으로 삐져나온 큰 타이어 (굴러가면 홈이 흐른다)
    add(F(S + 0.22, S + 0.22, 0x12161a, -0.448), 0, 0); add(F(S, S, 0x5f6974, -0.446), 0, 0); add(F(S - 0.3, S - 0.3, 0x77818c, -0.444), 0, 0);   // 차대 · 지붕
    for (const sx of [-1, 1]) for (const sz of [-1, 1]) add(D(0, 0.06, 8, 0xc9d1d9, -0.44), sx * (H - 0.22), sz * (H - 0.22));   // 리벳
    add(F(0.5, DW + 0.26, 0xf2c230, -0.438), H - 0.25, 0); for (let j = 0; j < 7; j++) add(F(0.09, 0.12, 0x15171a, -0.437), H - 0.045, -(DW + 0.26) / 2 + 0.07 + j * ((DW + 0.12) / 6));   // 앞 출고 문 — 노랑 · 검정 경고 문틀
    add(F(0.4, DW, 0x07090b, -0.436), H - 0.22, 0); const glow = add(F(0.3, DW - 0.14, 0xff8a1e, -0.435, 0), H - 0.2, 0);
    add(F(1.1, 0.9, 0x2a3036, -0.442), 0.15, 0.85); add(F(1.0, 0.8, 0x58626c, -0.44), 0.15, 0.85); add(F(0.08, 0.8, 0xf2c230, -0.439), 0.62, 0.85);   // 오른쪽 기계실
    const light = add(D(0, 0.11, 14, 0xff3030, -0.438), 0.25, 0.85);
    const fan = (px, pz, R) => { add(D(0, R, 28, 0x23292e, -0.442), px, pz); add(D(R * 0.84, R, 28, 0x9aa4ae, -0.44), px, pz); const f = new THREE.Group(); add(f, px, pz); add(F(R * 1.6, R * 0.3, 0x4a535c, -0.439), 0, 0, f); add(F(R * 0.3, R * 1.6, 0x4a535c, -0.439), 0, 0, f); add(D(0, 0.08, 10, 0xc9d1d9, -0.438), 0, 0, f); return f; };
    const g1 = fan(-0.45, -0.55, 0.62), g2 = fan(0.75, -0.95, 0.2);
    const stk = [[-1.15, 0.55], [-1.15, 1.0]]; for (const [px, pz] of stk) { add(D(0, 0.23, 16, 0x15181b, -0.441), px, pz); add(D(0.16, 0.23, 16, 0x8a939c, -0.44), px, pz); }   // 뒤쪽 굴뚝 둘
    g.rotation.y = -Math.atan2(uz, ux); g.position.set(x, 0.05, z); scene.add(g);
    const nm = chNoMix; chNoMix = true; const b = addCitizen(x, z, square(x, z), 'robot'); chNoMix = nm;
    b.tbFac = true; b.tcFac = true; b.robot = true; chRobotAny = true; b.fixed = true; b.noLure = true; b.met = true; b.sleep = false; b.noMaster = true; b.master = null; b.evadeR = 0;
    if (b.aimGun) { b.mesh.remove(b.aimGun); b.aimGun = null; } b.mesh.geometry = chREmpty; b.r = H * 1.05; b.halfH = 0.7;
    b.hp = b.maxHp = MY_DAMAGE * 9.5 * chObjK() * 3 * 2 * 0.95; chTbBossBar(b); if (b.hpBar) { b.hpDisp = b.hp; b.hpBar.scale.x = barW(b, false); }   // 타입 B 공장과 같은 체력
    const M = { i, x, z, ux, uz, D0, g, g1, g2, glow, light, stk, wh, roll: 0, body: b, dead: false, sm: Math.random() * 0.3, pop: 0, gone: false }; b.tbM = M; return M;
  }
  const chTcW = (M, lx, lz) => { const c = Math.cos(M.g.rotation.y), s = Math.sin(M.g.rotation.y); return [M.x + lx * c + lz * s, M.z - lx * s + lz * c]; };   // 공장 안 자리 → 맵 자리
  function chTcSetup() {
    me.foot.set(0, 0, 0); me.px = 0; me.pz = 0; me.space = null; explored.fill(1); mmDirty = true;   // 가운데에서 시작 · 작은 맵이라 지도는 처음부터 다 보인다
    chC = { T: 0, fac: [], q: [], sp: 0, dn: 0, last: null, sh: [] };
    for (let i = 0; i < 8; i++) chC.fac.push(chTcMachine(i));
  }
  function chTcSet(c, t) { c.met = true; c.sleep = false; c.noMaster = true; c.master = null; c.tcU = t; return c; }
  function chTcMelee(x, z, sh) {                // 전투군인 (군인 체력 · 빨강과 같은 공격 · 공속 · 이동 · 군인 색 · 몽둥이) · 방패 군인 (체력 2배)
    const nm = chNoMix; chNoMix = true; const c = addCitizen(x, z, square(x, z), 'soldier'); chNoMix = nm;
    const hp = c.maxHp * (sh ? 2 : 1);
    if (c.aimGun) { c.mesh.remove(c.aimGun); c.aimGun = null; } if (c.tracer) c.tracer.visible = false;
    c.police = false; c.soldier = false; c.military = false; c.attacker = true; c.sense = SENSE * rand(0.9, 1.1); c.sight = SIGHT * rand(0.9, 1.1);
    chVig(c); c.hp = c.maxHp = hp; c.mesh.material.color.setHex(COLOR.soldier); c.baseCol = COLOR.soldier;
    return chTcSet(c, sh ? 'shs' : 'cs');
  }
  function chTcShield(x, z) {                   // 방패 군인 — 방패대 대장 (피봇 · 밧줄은 방패 로봇과 같다)
    const c = chTcMelee(x, z, true); c.tcSh = true; c.tcUp = true; c.shA = Math.atan2(me.foot.z - z, me.foot.x - x); c.tbF = []; c.tbPv = { x, z };
    const A = 0.95, sm = new THREE.Group(); sm.add(chTbFlat(new THREE.RingGeometry(0.5, 0.76, 18, 1, -A, 2 * A).rotateX(-Math.PI / 2), 0x0e151c, 0.97)); sm.add(chTbFlat(new THREE.RingGeometry(0.55, 0.71, 18, 1, -A + 0.04, 2 * A - 0.08).rotateX(-Math.PI / 2), 0x86a9c6, 0.971));
    sm.position.set(x, 0.06, z); scene.add(sm); c.tcShM = sm; chC.sh.push(c); return c;
  }
  function chTcShMove(c, dt) {                  // true = 방패를 들고 움직였다 · false = 방패를 내리고 싸운다 (빨강처럼 때리기)
    const ok = (z) => z && isZombie(z) && (z === me || z.hp > 0), near = (z) => Math.hypot(z.foot.x - c.foot.x, z.foot.z - c.foot.z) <= MELEE + 0.35;
    if (c.state === 'fight') { if (ok(c.foe) && near(c.foe)) { c.tcUp = false; return false; } enterNormal(c); }
    let fz = null, fd = MELEE + 0.1; for (const z of zombies) { if (!ok(z)) continue; const d = Math.hypot(z.foot.x - c.foot.x, z.foot.z - c.foot.z); if (d < fd) { fd = d; fz = z; } }
    if (fz) { c.tcUp = false; enterFight(c, fz); c.foe = fz; return false; }
    c.tcUp = true; const T = chTbLdTgt(c, dt), dx = T.foot.x - c.foot.x, dz = T.foot.z - c.foot.z;
    { let da = Math.atan2(dz, dx) - c.shA; da = Math.atan2(Math.sin(da), Math.cos(da)); c.shA += Math.max(-3.5 * dt, Math.min(3.5 * dt, da)); }
    if (!isZombie(me)) steer(c.vel, wantV.set(0, 0), ACCEL * dt); else { chTbVia(c, T.foot.x, T.foot.z, CH_TB_LD_SPD * 0.5 /* 방패를 들면 군인 속도의 절반 */); steer(c.vel, wantV, ACCEL * dt); }
    const P = c.tbPv, L = chReach(me) * CH_TB_LD_ROPE, px = P.x - c.foot.x, pz = P.z - c.foot.z, pl = Math.hypot(px, pz);   // 밧줄 — 늘어나면 곧장 당겨 온다 (뒤따르는 병력은 이 피봇 둘레)
    if (pl > L) { P.x = c.foot.x + px / pl * L; P.z = c.foot.z + pz / pl * L; }
    return true;
  }
  function chTcPut(M, k, n) { const [x0, z0] = chTcW(M, CH_TC_FAC_S / 2 + 0.7, 0), px = -M.uz, pz = M.ux, o = (k - (n - 1) / 2) * 0.85; let x = x0 + px * o, z = z0 + pz * o; if (!freeSpot(x, z, null)) { x = x0; z = z0; } return [x, z]; }   // 출고 문 앞 — 옆으로 나란히
  function chTcGun(x, z, t) { const nm = chNoMix; chNoMix = true; const c = addCitizen(x, z, square(x, z), t); chNoMix = nm; return chTcSet(c, t); }
  const chTcKind = () => { const t = Math.min(3, chC.T / 60), w = [(3 - t) / 3, t < 1 ? t : (3 - t) / 2, t < 2 ? t / 2 : 3 - t, t / 3]; let r = Math.random() * w.reduce((a, b) => a + b, 0); for (let i = 0; i < 4; i++) if ((r -= w[i]) < 0) return i; return 3; };   // 0 분대 · 1 소대 · 2 전투군인 · 3 방패대
  function chTcDispatch(M) {
    const k = chTcKind(), hunt = (c) => { c.mopHunt = true; return c; };
    if (k === 0) { const [x, z] = chTcPut(M, 0, 1); hunt(Math.random() < 0.5 ? chTcMelee(x, z, false) : chTcGun(x, z, 'soldier')); }   // 분대 — 전투군인 1 또는 군인 1
    else if (k === 1) { const n = 3 + (Math.random() < 0.5 ? 1 : 0); for (let i = 0; i < n; i++) { const [x, z] = chTcPut(M, i, n); hunt(chTcGun(x, z, 'soldier')); } }   // 소대 — 군인 3~4
    else if (k === 2) { const n = 2 + (Math.random() < 0.5 ? 1 : 0); for (let i = 0; i < n; i++) { const [x, z] = chTcPut(M, i, n); hunt(chTcMelee(x, z, false)); } }   // 전투군인 2~3
    else {   // 방패대 — 방패 군인 1 + (군인 2 · 저격수 1 · 군사 로봇 1 중 하나)
      const [x, z] = chTcPut(M, 0, 1), Ld = chTcShield(x, z), r = Math.random(), F = r < 1 / 3 ? ['soldier', 'soldier'] : r < 2 / 3 ? ['sniper'] : ['robot'];
      Ld.tbPv.x = x - M.ux * 1.2; Ld.tbPv.z = z - M.uz * 1.2;
      F.forEach((t, i) => { const [bx, bz] = chTcW(M, CH_TC_FAC_S / 2 + 0.2, (i - (F.length - 1) / 2) * 0.9), c = chTcGun(bx, bz, t); c.slotA = Math.random() * Math.PI * 2; c.slotK = rand(0.2, 0.75); c.tbLd = Ld; Ld.tbF.push(c); });
    }
    M.pop = 0.35; const [px, pz] = chTcW(M, CH_TC_FAC_S / 2 + 0.5, 0);
    for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; puff(px, 0.5, pz, 0xf2ead8, 0.5, 1.6, 0.6, Math.cos(a) * 2.2, 0.8, Math.sin(a) * 2.2, 0.7); }
    chSparks(px, pz, 6, 0.6, 0.6);
  }
  function chTcFacGone(M) { }   // c1515: 공장 파괴 보너스 출동 자리 (다음 단계)
  function chTcTick(dt) {
    if (!chC) return; const C = chC;
    if (CH_TBG && me) { me.hp = me.maxHp; me.knockT = 0; me.stunT = 0; }   // 무적 테스트
    const live = !chSf.won && !chRunOver;
    if (live) C.T += dt;
    const D = 1 - Math.min(1, C.T / CH_TC_MOVE) * (1 - CH_TC_STOP), mv = live && C.T < CH_TC_MOVE;
    for (const M of C.fac) {
      if (M.dead) { if (!M.gone) { M.gone = true; C.dn++; C.q = C.q.filter((q) => q !== M); chTcFacGone(M); } continue; }
      const b = M.body; M.x = -M.ux * M.D0 * D; M.z = -M.uz * M.D0 * D; b.foot.x = M.x; b.foot.z = M.z; b.vel.set(0, 0);
      M.g.position.x = M.x + (mv ? rand(-0.03, 0.03) : 0); M.g.position.z = M.z + (mv ? rand(-0.03, 0.03) : 0);   // 덜컹덜컹
      if (mv) M.roll = (M.roll + dt * M.D0 * (1 - CH_TC_STOP) / CH_TC_MOVE * 2.5) % 0.24; for (const tr of M.wh) tr.forEach((m, j) => { m.position.x = -0.36 + j * 0.24 + M.roll; });
      const sp = chSf.won ? 0 : M.pop > 0 ? 7 : 2.5; M.light.material.opacity = Math.sin(clock * (M.pop > 0 ? 14 : 4)) > 0 ? 1 : 0.15; M.g1.rotation.y += sp * dt; M.g2.rotation.y -= sp * 1.5 * dt;
      M.glow.material.opacity = M.pop > 0 ? 1 : 0; if (M.pop > 0) M.pop -= dt;
      if (live && (M.sm -= dt) <= 0) { M.sm = mv ? 0.15 : 0.35; for (const [px, pz] of M.stk) { const [wx, wz] = chTcW(M, px, pz); puff(wx + rand(-0.06, 0.06), 0.9, wz, mv ? 0x9a9a9a : 0xbdbdbd, 0.4, 1.3, 1.0, rand(-0.3, 0.3), rand(1.4, 2.2), rand(-0.3, 0.3), 0.5); } }
    }
    if (C.dn >= 8 && !chSf.won && !chRunOver) chSf.won = true;   // 공장 8곳을 다 부쉈다 — 클리어
    if (live) { const L = C.fac.filter((M) => !M.dead);
      if (L.length && (C.sp -= dt) <= 0) {   // 쿨타임 (20초 − 부서진 공장 × 2초)을 살아 있는 공장이 나눠 갖는다 · 한 바퀴마다 순서 랜덤 (바퀴가 넘어갈 때 같은 공장이 연달아 안 나오게)
        if (!C.q.length) { C.q = L.slice(); for (let i = C.q.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [C.q[i], C.q[j]] = [C.q[j], C.q[i]]; } if (C.q.length > 1 && C.q[0] === C.last) { const j = 1 + Math.floor(Math.random() * (C.q.length - 1)); [C.q[0], C.q[j]] = [C.q[j], C.q[0]]; } }
        const M = C.q.shift(); C.last = M; chTcDispatch(M); C.sp += (CH_TC_CD - CH_TC_CD_DN * C.dn) / L.length; } }
    for (let i = C.sh.length - 1; i >= 0; i--) { const c = C.sh[i], m = c.tcShM;   // 방패 그림 — 든 동안 앞쪽 · 내리면 안 보인다 · 죽거나 좀비가 되면 치운다
      if (c.kind !== 'citizen' || !(c.hp > 0) || isZombie(c) || !bodies.includes(c)) { scene.remove(m); c.tcSh = false; c.tcUp = false; C.sh.splice(i, 1); continue; }
      m.position.set(c.foot.x, 0.06, c.foot.z); m.rotation.y = -c.shA; m.visible = !!c.tcUp; }
  }
'''
rep("  function chTbGuardN(k) {", TC + "  function chTbGuardN(k) {")

pathlib.Path('c1515_patch.py').write_text('C1515_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
