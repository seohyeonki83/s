import pathlib
s = pathlib.Path('c1634.mjs').read_text()
L = s.split('\n')
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))

# ① 지도 — 결전의 방 = 아래 문 · 6×6칸 (갈래마다 하나, 서로 겹쳐도 된다)
old_boss = '\n'.join(L[2301:2314])
rep(old_boss, "      for(const c of cols){ if(c.cut!=null) continue; const [x,y]=c.top;   /* c1635: 결전의 방 = 아래 문 · 6×6칸 (시안) — 다른 갈래의 결전의 방과 겹쳐도 된다 (한 곳 입구가 부서지면 나머지는 사라진다) */\n        if(at(x,y+1)) return null; put(x,y+1,{t:'boss',col:c.id}); c.bossKey=x+','+(y+1); c.bossDir='S'; c.bossBox=[x-2-ri(2),y+1]; }")
rep("addTo(NO, k, sd + '!'); addTo(NO, qk, opp[sd] + '!'); } }",
    "addTo(NO, k, sd + '!'); addTo(NO, qk, opp[sd] + '!'); } }\n"
    "    const TA = []; for (const c of cols) { if (!c.bossBox) continue; const Q = RM.get('B' + c.id); if (!Q) continue; Q.ar = TA.length; Q.cells = []; for (let u = 0; u < 6; u++) for (let v = 0; v < 6; v++) Q.cells.push([c.bossBox[0] + u, c.bossBox[1] + v]);   /* c1635: 결전의 방 6×6칸 */\n"
    "      const [dx, dy] = c.bossKey.split(',').map(Number); TA.push({ id: Q.ar, x0: c.bossBox[0] * U, x1: (c.bossBox[0] + 6) * U, z0: -(c.bossBox[1] + 6) * U, z1: -c.bossBox[1] * U, lk: [(dx + 0.5) * U, -(dy - 1 + 0.5) * U] }); }\n"
    "    M.tdAr = TA;")
rep("const cells = Q.cells, set = new Set(cells.map((c) => c + '')), kind = Q.kind, DR = Q.DR;",
    "const cells = Q.cells, set = new Set(cells.map((c) => c + '')), kind = Q.kind, DR = Q.DR, QA = Q.ar ?? -1;   /* c1635: QA = 결전의 방 번호 */")
rep("b.push({ x: (x0 + x1) / 2, z: (z0 + z1) / 2, w: x1 - x0, d: z1 - z0, doors: [], open, ow, at, locks: [], brk, kinds: {}, local: b.length, block: -1, t: 'lab', zone: 0, tdK: kind });",
    "b.push({ x: (x0 + x1) / 2, z: (z0 + z1) / 2, w: x1 - x0, d: z1 - z0, doors: [], open, ow, at, locks: [], brk, kinds: {}, local: b.length, block: -1, t: 'lab', zone: 0, tdK: kind, tdAr: QA });")
rep("M.tdFloor.push([wx(c[0]), wz(c[1]), kind]);\n        const HS", "M.tdFloor.push([wx(c[0]), wz(c[1]), kind, QA]);\n        const HS")

# ② 엔진 — 결전의 방은 처음엔 꺼 둔다
rep("for (const D of B.doors) if (!(CH_TL && D.w && Math.abs(D.w - DOOR) > 1e-6)) doorGap(D).visible = true;",
    "for (const D of B.doors) if (!(CH_TL && D.w && Math.abs(D.w - DOOR) > 1e-6)) (D.gm = doorGap(D)).visible = true;")
rep("  // ── 챕터: 건물 종류 (c1)",
    "  const chTdArB = [], chTdArF = {}; let chTdArOn = -1;   /* c1635: 결전의 방 — 처음엔 전부 꺼 둔다 (서로 겹친다). 입구 문이 부서진 방 하나만 켜고 나머지는 영영 없다 */\n"
    "  if (CH_TL) for (let i = buildings.length - 1; i >= 0; i--) { const s = BUILDINGS[i]; if (!(s && s.tdAr >= 0)) continue; const B = buildings[i]; B.tdAr = s.tdAr; buildings.splice(i, 1); chTdArB.push(B);\n"
    "    for (const sg of B.walls) { const j = walls.indexOf(sg); if (j >= 0) walls.splice(j, 1); if (sg.m) sg.m.visible = false; }\n"
    "    if (B.roof) B.roof.visible = false; for (const D of B.doors) { if (D.gm) D.gm.visible = false; const j = seeDoors.indexOf(D); if (j >= 0) seeDoors.splice(j, 1); } }\n"
    "  // ── 챕터: 건물 종류 (c1)")
rep("for (const [x, z, k] of CH_MAP.tdFloor || []) { let t;", "for (const [x, z, k, ar] of CH_MAP.tdFloor || []) { let t;")
rep("m.position.set(x, 0.02, z); m.renderOrder = -0.595; scene.add(m); }\n  }\n  function chFogInit() {",
    "m.position.set(x, 0.02, z); m.renderOrder = -0.595; scene.add(m); if (ar >= 0) { m.visible = ar === chTdArOn; (chTdArF[ar] = chTdArF[ar] || []).push(m); } }   /* c1635: 결전의 방 바닥은 켜질 때 */\n  }\n" + pathlib.Path('td_arena.js').read_text() + "  function chFogInit() {")
rep("const T = buildings.filter((q) => CH_TUTT.has(q.type)), cs = 0.25,", "const T = buildings.concat(chTdArB /* c1635 */).filter((q) => CH_TUTT.has(q.type)), cs = 0.25,")
rep("    if (CHAPTER) chWallFlashTick();   // c212", "    if (CHAPTER) chWallFlashTick();   // c212\n    if (CH_TL) chTdArTick();   /* c1635 */")
rep("    if (CH_RUN && !chFirstChest) { chFirstChest = true;", "    if (b.tdLoot) { chTdArLoot(b); return; }   /* c1635: 결전의 방 철박스 */\n    if (CH_RUN && !chFirstChest) { chFirstChest = true;")
rep("m.rotation.y = Math.atan2(sg * D.nz, -sg * D.nx); m.renderOrder = -0.59; scene.add(m); } }", "m.rotation.y = Math.atan2(sg * D.nz, -sg * D.nx); m.renderOrder = -0.59; scene.add(m); (D.arw = D.arw || []).push(m); /* c1635 */ } }")
pathlib.Path('c1635_patch.py').write_text('C1635_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
