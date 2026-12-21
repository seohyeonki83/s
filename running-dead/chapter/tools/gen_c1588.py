import pathlib
s = pathlib.Path('c1587.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("for (const b of [M.body].concat(M.tur)) if (b && b.kind === 'citizen' && b.hp > 0) { b.hp0 = b.hp0 || b.maxHp; const a = b.hp0 * 0.1 * up; b.maxHp += a; b.hp += a; } }",
    "{ const b = M.body; if (b && b.kind === 'citizen' && b.hp > 0) { b.hp0 = b.hp0 || b.maxHp; const a = b.hp0 * 0.05 * up; b.maxHp += a; b.hp += a; } }   /* c1588: 몸통 변신마다 +5% */\n"
    "      for (const b of M.tur) if (b && b.kind === 'citizen' && b.hp > 0) { b.hp0 = b.hp0 || b.maxHp; const m = b.hp0 * ({ 2: 800, 3: 1000, 4: 1200 })[k] / 2240, a = m - b.maxHp; b.maxHp = m; b.hp = Math.max(1, b.hp + a); } }   /* c1588: 앞 기관포 = 1차 800 · 2차 1000 · 3차 1200 (스테이지 1 쉬움 기준 고정값) */")
rep("maxHp = CH_HP_CAP * 3 * chObjK() * CH_TB_SH_HPK * 2;", "maxHp = CH_HP_CAP * 3 * chObjK() * CH_TB_SH_HPK * 2 * 1000 / 4469 /* c1588: 기관포 장갑 1000 (스테이지 1 쉬움 기준) */;")
rep("const R = chTbSense(), L = [];", "const R = chTbSense(), L = [], TZ = CH_TB_TZ_T * (CH_TYPEC ? 0.5 : 1) /* c1588: 타입 C 보스만 감전 절반 (타입 B 핵은 그대로) */;")
rep("me.tbStun = CH_TB_TZ_T; me.tbEnd = clock + CH_TB_TZ_T;", "me.tbStun = TZ; me.tbEnd = clock + TZ;")
rep("z.tbStun = CH_TB_TZ_T; z.tbEnd = clock + CH_TB_TZ_T;", "z.tbStun = TZ; z.tbEnd = clock + TZ;")
rep("const CH_TC_FCD = 40;   /* c1585: 공장 출동 쿨타임 40초 */", "const CH_TC_FCD = 50;   /* c1588: 공장 출동 쿨타임 50초 (터울 = ÷ 4 = 12.5초) */")
rep("function chTcJackSplash(a, v, dmg) {",
    "function chTcJackSplash(a, v, dmg) {\n"
    "    if (chC) { const hx = v.foot.x, hz = v.foot.z;   /* c1588: 건잭 펀치 — 맞은 자리에서 충격파 (굵은 흰 고리 + 안쪽 노란 고리 + 번쩍) */\n"
    "      for (const [r0, col, R, o] of [[0.72, 0xffffff, 1.9, 0.95], [0.86, 0xffd27a, 1.3, 0.8]]) { const ring = chTbFlat(new THREE.RingGeometry(r0, 1, 40).rotateX(-Math.PI / 2), col, -0.17, o); ring.position.set(hx, 0.07, hz); ring.scale.setScalar(0.2); scene.add(ring); chC.fx.push({ m: ring, t: 0, r: R }); }\n"
    "      { const f = puffA(hx, 0.6, hz, 0xfff4d8, 0.7, 1.8, 0.18, 0, 0, 0, 1); f.s.material.map = flashTex; f.peak = true; } }")
rep("CH_TR_COL = 0xb88b35", "CH_TR_COL = 0x9be36a /* c1588: 훈련병 = 살짝 밝은 연두 */")
pathlib.Path('c1588_patch.py').write_text('C1588_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
