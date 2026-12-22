import pathlib
s = pathlib.Path('c1640.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))

# ── c1641: 타입 D 완성 — 방 · 복도 내용물, 수조 · 보물상자 · 강화제 · 회복 화학통, 결전의 방, 추격 보스, 가로 문 한 방향 ──

# 1) 생성기 — 격리 칸 (시작 방 바로 아래 · 사방이 막힌 칸) + 칸 지도를 넘긴다
a = "    const xs = b.map((q) => q.x), zs = b.map((q) => q.z);\n    M.mm = { x0: Math.min(...xs) - U,"
rep(a, "    { const S = M.tdStart; b.push({ x: S[0], z: S[1] + U, w: U, d: U, doors: [], open: [], ow: {}, at: {}, locks: [], brk: [], kinds: {}, local: b.length, block: -1, t: 'lab', zone: 0, tdK: 'cage' }); M.tdCage = [S[0], S[1] + U]; }   /* c1641: 괴물 로봇 격리 칸 */\n"
       "    M.tdG = { U, bands: BANDS, cells: [...occ].map(([k, o]) => ({ k, c: cellOf(k), t: o.t, g: grp(k, o), col: o.col, q: o.q })), adj: [...adj].map(([k, s]) => [k, [...s]]), rooms: [...RM].map(([g, Q]) => ({ g, kind: Q.kind, cells: Q.cells, DR: Q.DR, ar: Q.ar ?? -1 })), rq: rooms.map((Q) => ({ id: Q.id, en: Q.en, ex: Q.ex, col: Q.col, sideIn: Q.sideIn, sideOut: Q.sideOut })), boss: cols.filter((c) => c.bossBox).map((c) => ({ col: c.id, key: c.bossKey, box: c.bossBox })) };   /* c1641: 칸 지도 */\n" + a)

# 2) 판 시작 — 내용물 · 보스
a = "if (CH_TYPEC && !CH_TL) chTcSetup();"
rep(a, a + " if (CH_TL) chTdSetup();   /* c1641 */")

# 3) 판 시계 — 보스 걸음
rep("    if (CH_TYPEC && CH_TL) return;   /* c1616: 타입 D — 아직 돌아다니기만 */\n",
    "    if (CH_TYPEC && CH_TL) { chTdTick(dt); chSfHud(); return; }   /* c1641: 타입 D — 괴물 로봇 */\n")

# 4) 새 사물 — 회복 화학통 · 철창 · 가스통
a = "  for (const P of Object.values(CH_PROP)) { P.geo = new THREE.PlaneGeometry(P.w, P.h); P.tex = chTexOf(P.px[0], P.px[1], P.draw); }\n"
rep(a, "  Object.assign(CH_PROP, {   /* c1641: 타입 D */\n"
       "    hdrum: { r: 0.75, w: 1.5, h: 1.9, hits: 2, f: 3, bits: 'heal', px: [192, 244], draw: (g, w, h) => { chBx(g, 10, h - 36, w - 20, 28, '#3a4250'); chBx(g, 10, 8, w - 20, 24, '#3a4250'); chBx(g, 18, 32, w - 36, h - 68, '#27d98a'); chFl(g, 22, 38, w - 44, 40, '#7dffc4'); chFl(g, 18, 92, w - 36, 9, '#159a5e'); chFl(g, 18, h - 84, w - 36, 9, '#159a5e'); chFl(g, 30, 42, 14, h - 96, 'rgba(255,255,255,0.4)'); chFl(g, w / 2 - 11, h / 2 - 32, 22, 64, '#ffffff'); chFl(g, w / 2 - 32, h / 2 - 11, 64, 22, '#ffffff'); g.fillStyle = 'rgba(255,255,255,0.7)'; for (const [bx, by, br] of [[w - 50, 60, 6], [w - 38, 84, 4], [58, h - 62, 5], [w - 56, h - 54, 4]]) { g.beginPath(); g.arc(bx, by, br, 0, 7); g.fill(); } } },   // 회복 화학통 — 크고 반짝인다\n"
       "    cage: { r: 0.5, w: 1.1, h: 1.1, hits: 3, f: 1, bits: 'steel', px: [141, 141], draw: (g, w, h) => { chBx(g, 10, 14, w - 20, h - 24, '#23272e'); chFl(g, 10, 14, w - 20, 12, '#6c7386'); chFl(g, 10, h - 22, w - 20, 12, '#6c7386'); g.fillStyle = '#9aa3ad'; for (let x = 22; x < w - 18; x += 16) g.fillRect(x, 26, 6, h - 48); } },   // 철창\n"
       "    gcyl: { r: 0.36, w: 0.85, h: 1.3, hits: 2, f: 1 / 2, bits: 'steel', px: [109, 166], draw: (g, w, h) => { chFl(g, 24, 10, 12, 18, '#8f96a0'); chFl(g, 72, 10, 12, 18, '#8f96a0'); chBx(g, 12, 26, 36, h - 36, '#c9483a'); chBx(g, 60, 26, 36, h - 36, '#3a78c9'); chFl(g, 12, 52, 36, 7, '#8f2c22'); chFl(g, 60, 52, 36, 7, '#22508f'); chFl(g, 18, 32, 8, h - 50, 'rgba(255,255,255,0.22)'); chFl(g, 66, 32, 8, h - 50, 'rgba(255,255,255,0.22)'); } },   // 가스통 둘\n"
       "  }); CH_BITS.heal = [0x27d98a, 0x7dffc4, 0x159a5e, 0x3a4250];\n" + a)

# 5) 내용물 · 보스 코드
a = "  let chFog = null;                           // c290: 탐험 안개"
rep(a, pathlib.Path('td_world.js').read_text() + pathlib.Path('td_boss.js').read_text() + a)

# 6) 그림 — 수조 · 화학통 반짝이 · 보스가 보이나
a = "    if (CH_TL) chFogTick(eyes);   /* c1618: 타입 D — 튜토리얼처럼 안 본 곳은 검정 */\n"
rep(a, a + "    if (CH_TL) { chTdFx(); chTdSee(eyes); }   /* c1641 */\n")
a = "    if (CHAPTER) { chCpDraw(); chDizzySweep(); }   // c1088"
rep(a, a + "\n    if (CH_TL) chTdDraw();   /* c1641: 괴물 로봇 그림 */")

# 7) 수조 · 화학통이 부서질 때
rep("if (b.prop === 'zvat' || b.prop === 'hvat' || b.prop === 'avat') chTutFree(b);",
    "if ((b.prop === 'zvat' || b.prop === 'hvat' || b.prop === 'avat') && !chTdBy /* c1641: 보스가 부순 수조는 그냥 사라진다 */) chTutFree(b); if (b.prop === 'hdrum') chTdHealBurst(b);   /* c1641: 회복 화학통 */")

# 8) 결전의 방 — 열릴 때 내용물
rep("    chTdArFurn(A); }\n", "    chTdArFurn(A); chTdArFill(A); }   /* c1641 */\n")

# 9) 결전의 방 기물 — 보스가 부술 수 있다 (바닥 그림을 다시 그린다)
rep("    const tex = chTexOf(PX, PX, (g) => {   // 바닥 위 그림 한 장 — 경고선 · 기물\n      const p = (f) => f * PX;\n",
    "    const ovDraw = (g) => {   // 바닥 위 그림 한 장 — 경고선 · 기물 (c1641: 부서진 기물은 잔해로 다시 그린다)\n      const p = (f) => f * PX; g.clearRect(0, 0, PX, PX);\n")
rep("      for (const [t, a, b, c, d] of CH_TDAR_PROP) { const x = p(a), y = p(b), w = p(c - a), h = p(d - b);\n",
    "      for (let fi = 0; fi < CH_TDAR_PROP.length; fi++) { const [t, a, b, c, d] = CH_TDAR_PROP[fi], x = p(a), y = p(b), w = p(c - a), h = p(d - b);\n"
    "        if (A.fx && A.fx[fi] && A.fx[fi].dead) { for (let i = 0; i < 10; i++) { const rx = x + w * ((i * 37 % 100) / 100), ry = y + h * ((i * 61 % 100) / 100), rr = Math.max(5, Math.min(w, h) * (0.14 + (i * 13 % 10) / 50)); g.fillStyle = ['rgba(40,44,50,0.7)', 'rgba(90,96,104,0.7)', 'rgba(25,27,31,0.7)'][i % 3]; g.beginPath(); g.moveTo(rx - rr, ry + rr * 0.5); g.lineTo(rx - rr * 0.3, ry - rr * 0.7); g.lineTo(rx + rr * 0.8, ry - rr * 0.4); g.lineTo(rx + rr, ry + rr * 0.6); g.closePath(); g.fill(); } continue; }\n")
rep("g.fill(); g.stroke(); }   // 밸브\n    });\n",
    "g.fill(); g.stroke(); }   // 밸브\n    }, tex = chTexOf(PX, PX, ovDraw);\n    A.ovRe = () => { const g = tex.image.getContext('2d'); g.setTransform(1, 0, 0, 1, 0, 0); g.lineJoin = 'round'; ovDraw(g); tex.needsUpdate = true; };\n")
rep("    for (const [, a, b, c, d] of CH_TDAR_PROP) chTdArRect(A, X(a), Z(b), X(c), Z(d));\n",
    "    A.fx = CH_TDAR_PROP.map(([t, a, b, c, d]) => { const q = { t, x0: X(a), z0: Z(b), x1: X(c), z1: Z(d), dead: false }; q.R = chTdArRect(A, q.x0, q.z0, q.x1, q.z1); for (const sg of q.R.segs) sg.tdFx = q; return q; });   /* c1641: 보스가 부술 수 있게 적어 둔다 */\n")
rep("      b.tdR = chTdArRect(A, x - w / 2, z - d / 2, x + w / 2, z + d / 2); }\n    A.boxes = out.length; }",
    "      b.tdR = chTdArRect(A, x - w / 2, z - d / 2, x + w / 2, z + d / 2); for (const sg of b.tdR.segs) sg.tdBox = b; }\n    A.boxes = out.length; A.bxL = out.map((o) => o.B.safe); }")

# 10) 목표 글
rep("    if (CH_TYPEC) return '보스 전부 파괴';", "    if (CH_TL) return '괴물 로봇 파괴';   /* c1641 */\n    if (CH_TYPEC) return '보스 전부 파괴';")
rep("CH_TYPEC ? '보스 전부 파괴' /* c1548 */", "CH_TL ? '괴물 로봇 파괴' /* c1641 */ : CH_TYPEC ? '보스 전부 파괴' /* c1548 */")
rep("CH_TC ? '공장 파괴' /* c1515 */", "CH_TC && CH_TL ? '괴물 로봇 파괴' /* c1641 */ : CH_TC ? '공장 파괴' /* c1515 */")
rep("CH_TC ? '<div class=\"m\">이동 공장 8곳 모두 파괴</div>'", "CH_TC && CH_TL ? '<div class=\"m\">쫓아오는 괴물 로봇 파괴</div>' /* c1641 */ : CH_TC ? '<div class=\"m\">이동 공장 8곳 모두 파괴</div>'")
rep("CH_TC ? '<div class=\"st\">사방의 이동 공장이", "CH_TC && CH_TL ? '<div class=\"st\">연구소 지하에서 괴물 로봇이 깨어났다. 벽을 부수며 쫓아온다. 달아나며 무리를 모으고, 결전의 방에서 끝장내라.</div>' /* c1641 */ : CH_TC ? '<div class=\"st\">사방의 이동 공장이")

# 11) 보스 몸 · 부품이 터질 때
a = "  function chRobotDie(c) {                     // c436: 로봇 — 차처럼 터지고 사라진다 (경험치 1)\n"
rep(a, a + "    if (CH_TL && (c.tdB || c.tdP)) chTdDie(c);   /* c1641 */\n")

# 12) 몸 밀어내기 (몸끼리 부딪힌 뒤 · 벽 부딪힘 앞)
a = "    if (CHAPTER) { chSlabCollide(); chOutCars(); }   // c70: 건물 안 네모 사물 · c85: 밀린 길거리 사물은 차 밖으로\n"
rep(a, a + "    if (CH_TL) chTdBossCol();   /* c1641 */\n")

# 13) 가로 문은 한 방향 — 위쪽(북쪽)에서는 못 친다 · 벽으로 보인다
a = "      if (o.dead || o.off || o.type === 'table' || (chNoWall && o.type === 'wall')) continue;   /* c811 */"
rep(a, a + "\n      if (CH_TL && o.tdUp && o.type === 'door' && z.foot.z < o.L.cz) continue;   /* c1641: 가로 문 — 아래에서만 부순다 */")
rep("drawObjBars(dt); if (CHAPTER) chFanTick(dt);", "drawObjBars(dt); if (CH_TL) chTdDoors();   /* c1641 */ if (CHAPTER) chFanTick(dt);")

# 14) 보스가 걸친 조각들은 한 공간
a = "  function chSameSp(a, b) { if (a === b) return true; if (!CHAPTER || !a || !b || a.parent || b.parent) return false;"
rep(a, a + " if (CH_TL && chTdB && !chTdB.dead && a.tdSp === chTdB.spN && b.tdSp === chTdB.spN) return true;   /* c1641 */")

# 15) 시작 연출 — 목표 창이 닫히면 카메라가 괴물에게 갔다 온다
rep("stage.classList.remove('misHide'); tutOpen = false; paused = false; last = 0; }, stations.length ? POP + FLY + stations.length * GAP + 120 : misFly + 320);",
    "stage.classList.remove('misHide'); if (CH_TL && chTdIntro()) return;   /* c1641 */ tutOpen = false; paused = false; last = 0; }, stations.length ? POP + FLY + stations.length * GAP + 120 : misFly + 320);")

# 18) 쫓기는 동안 — 손 닿는 문 · 칸막이가 보스 부품보다 먼저 (문 앞에서 보스만 치고 서 있지 않게)
a = "      if (c.kind !== 'citizen' || c.dead || (c.marked && !(c.hp > 0)) /* c1059: 찜당했어도 체력이 남아 나를 때리는 적은 친다 */ || !chSameSp(c.space, z.space) || (!(c.hp > 0) && !chDown(c))) continue;\n      const d = CHAPTER && c.shR ? chTbShD(c, z.foot.x, z.foot.z)"
rep(a, "      if (CH_TL && (c.tdP || c.tdB) && chTdFlee()) continue;   /* c1641 */\n" + a)
a = "        const meLk = CHAPTER && z === me && !(go && go.sniper) ? z.meLock : null;"
rep(a, "        if (CH_TL && z === me && ob && go && (go.tdP || go.tdB) && (ob.type === 'door' || ob.type === 'wall') && !ob.dead && chTdFlee() && objGap(ob, z) <= chReach(z) + 0.05) go = null;   /* c1641: 쫓기는 동안 — 손 닿는 문 · 칸막이가 보스 부품보다 먼저 */\n" + a)

# 17) 결과 창 작은 제목 — 타입 D 미리 보기는 '타입 D'
rep("CH_TYPEC ? '타입 C (미리 보기) · ' + CH_DIF_NM[CH_DIF]", "CH_TYPEC ? (CH_TL ? '타입 D' : '타입 C') + ' (미리 보기) · ' + CH_DIF_NM[CH_DIF]")
# 16) 클리어 창 문구 — 타입 D 미리 보기는 '타입 D'
rep("'타입 C · ' + CH_DIF_NM[CH_DIF] + ' 클리어 (미리 보기 · 클리어 보상 없음)'", "(CH_TL ? '타입 D' : '타입 C') + ' · ' + CH_DIF_NM[CH_DIF] + ' 클리어 (미리 보기 · 클리어 보상 없음)'")

pathlib.Path('c1641_patch.py').write_text('C1641_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
