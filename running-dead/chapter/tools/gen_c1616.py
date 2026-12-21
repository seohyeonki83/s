import pathlib
s = pathlib.Path('c1615.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
TDG = pathlib.Path('td_gen.js').read_text()
# 타입 판정 — C (컨펌 · 집 없음, 예전 CH_TD 갈래) / F (집 있는 예전 C · 보관 — 'rd-tc:' 이름으로만 부른다) / D (연구소 · CH_TL)
rep("let CH_TB = !!window.__tb,", "let CH_TL = false /* c1616: 타입 D — 연구소 갈래 맵 (괴물 로봇은 다음 단계) */; let CH_TB = !!window.__tb,")
rep("CH_TC = col.t === 'C' /* c1515 */;", "CH_TC = col.t === 'C' /* c1515 */; CH_TD = CH_TC; if (CH_TD) CH_TC_B = 4.78 + 13.166 / 3 * 0.75 /* c1616: 본편 타입 C = 컨펌된 타입 C (집 없는 버전) */;")
rep("CH_TD = nd.dataset.tb === '2'; if (CH_TD) CH_TC_B = 4.78 + 13.166 / 3 * 0.75 /* c1571: 4분의 1 더 줄임 */;", "CH_TL = nd.dataset.tb === '2' /* c1616: D 테스트 = 연구소 */; CH_TD = !CH_TL /* c1616: C 테스트 = 컨펌된 타입 C */; if (CH_TD) CH_TC_B = 4.78 + 13.166 / 3 * 0.75 /* c1571: 4분의 1 더 줄임 */;")
rep("    if (nm.startsWith('rd-td:')) {", "    if (nm.startsWith('rd-tl:')) { CH_TL = true; nm = 'rd-tc:' + nm.slice(6); }   /* c1616: 타입 D 다시 하기 */\n    if (nm.startsWith('rd-td:')) {")
rep("(CH_TD ? 'rd-td:' : 'rd-tc:')", "(CH_TL ? 'rd-tl:' : CH_TD ? 'rd-td:' : 'rd-tc:')")
# 맵
rep("  const CH_MAP = CH_TYPEC ? chWorldGenC(", "  const CH_TD_U = 10;   /* c1616: 타입 D 칸 한 변 (방 폭 = 복도 폭 = 보스 크기) */\n" + TDG + "\n  const CH_MAP = CH_TYPEC ? (CH_TL ? chWorldGenD : chWorldGenC)(")
rep("|| (CH_TUT && (CH_TUTT.has(B.type) || B.type === 'box'", "|| (CH_TL && CH_TUTT.has(B.type)) /* c1616: 타입 D — 연구소는 지붕 없이 */ || (CH_TUT && (CH_TUTT.has(B.type) || B.type === 'box'")
# 시작
rep("  function chStart() {", "  function chStart() {\n    if (CH_TL && CH_MAP.tdStart) return CH_MAP.tdStart.slice();   /* c1616: 타입 D — 시작 방 한가운데 */")
rep(" }   /* c289: 박스 한가운데서 시작 */   /* c53: 방문 반은 열어 두고, 시작 자리는 아무 구역 바깥 라인 */ chOutPlace()", " }   /* c289: 박스 한가운데서 시작 */ if (CH_TL) { me.px = me.foot.x; me.pz = me.foot.z; me.space = buildings.find((B) => me.foot.x > B.x0 && me.foot.x < B.x1 && me.foot.z > B.z0 && me.foot.z < B.z1) || null; }   /* c1616 */   /* c53: 방문 반은 열어 두고, 시작 자리는 아무 구역 바깥 라인 */ if (!CH_TL) chOutPlace()")
rep("if (CH_TYPEC && !CH_TD) chTcPeople()", "if (CH_TYPEC && !CH_TD && !CH_TL) chTcPeople()")
rep("if (CH_TYPEC && !CH_TD) { chTcSafes()", "if (CH_TYPEC && !CH_TD && !CH_TL) { chTcSafes()")
rep("if (CH_TYPEC && !CH_TD) { chTcZonePeople()", "if (CH_TYPEC && !CH_TD && !CH_TL) { chTcZonePeople()")
rep("if (!CH_LIM) chFurnPlace()", "if (!CH_LIM && !CH_TL) chFurnPlace()")
rep("if (!CH_LIM) chDecoPlace()", "if (!CH_LIM && !CH_TL) chDecoPlace()")
rep("if (CH_TYPEC) chTcSetup()", "if (CH_TYPEC && !CH_TL) chTcSetup()")
# 매 프레임 — 십자 맵 가두기 · 공장 진행 끄기
rep("if (CH_TYPEC) { for (const b of bodies) if (!b.sleep && !b.tbFac) chTcClamp", "if (CH_TYPEC && !CH_TL) { for (const b of bodies) if (!b.sleep && !b.tbFac) chTcClamp")
rep("if (CH_TYPEC) { chTcTick(dt);", "if (CH_TYPEC && CH_TL) return;   /* c1616: 타입 D — 아직 돌아다니기만 */\n    if (CH_TYPEC) { chTcTick(dt);")
# 바닥 · 미니맵
rep("if (CH_TYPEC) { const W = CH_TC_W, Q = CH_TC_B, L = CH_TC_L; g.fillStyle", "if (CH_TYPEC && !CH_TL) { const W = CH_TC_W, Q = CH_TC_B, L = CH_TC_L; g.fillStyle")
rep("    if (CH_TYPEC) {   /* c1548: 타입 C 바닥", """    if (CH_TL) {   /* c1616: 타입 D 바닥 — 방 (푸른 잿빛) · 복도 (흙빛) · 시작 방 (초록빛) · 결전의 방 (붉은빛) + 복도에 진행 방향 화살표 (옅게) */
      const U = CH_TD_U, FM = { room: flatMat(0x3d4b63), cor: flatMat(0x6a5a45), start: flatMat(0x3f6b52), battle: flatMat(0x6b3d3d) };
      for (const [x, z, k] of CH_MAP.tdFloor) flat(U, U, x, z, FM[k] || FM.room, -0.925);
      const cv = document.createElement('canvas'); cv.width = cv.height = 64; const cx = cv.getContext('2d'); cx.strokeStyle = '#ffffff'; cx.lineWidth = 9; cx.lineCap = 'round'; cx.lineJoin = 'round';
      cx.beginPath(); cx.moveTo(18, 12); cx.lineTo(44, 32); cx.lineTo(18, 52); cx.stroke();
      const at = new THREE.CanvasTexture(cv); at.colorSpace = THREE.SRGBColorSpace; const am = new THREE.MeshBasicMaterial({ map: at, transparent: true, opacity: 0.22, depthTest: false, depthWrite: false });
      for (const [x, z, dx, dz] of CH_MAP.tdArrows) { const m = flat(U * 0.42, U * 0.42, x, z, am, -0.92); m.rotation.y = -Math.atan2(dz, dx); }
    } else if (CH_TYPEC) {   /* c1548: 타입 C 바닥""")
rep("      if (!L.ext) L.out = P;\n    }\n  }\n", "      if (!L.ext) L.out = P;\n    }\n  }\n  if (CH_TL) for (const B of buildings) if (B.type === 'labc') for (const L of B.locks) { const x = L.cx + L.nx, z = L.cz + L.nz; L.out = buildings.find((Q) => Q !== B && x > Q.x0 && x < Q.x1 && z > Q.z0 && z < Q.z1) || null; }   /* c1616: 타입 D — 복도 끝 문은 옆 방에서도 친다 */\n")
pathlib.Path('c1616_patch.py').write_text('C1616_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
