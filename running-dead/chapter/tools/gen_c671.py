import pathlib
s = pathlib.Path('c670.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))
# c671-1: 맞을 때 멈칫 — 0.05초 동안 완전히 서고, 그 뒤 0.2초에 걸쳐 속도가 돌아온다 (전: 0에서 0.15초 동안 회복). 보스(분홍 · 기지 수호 로봇)는 멈칫 없음
rep("  const CH_FLINCH_T = 0.15;", "  const CH_FLINCH_T = 0.2, CH_FLINCH_STOP = 0.05;   /* c671: 0.05초 정지 + 0.2초 회복 */")
rep("const CH_FLINCH = (b) => b.flT === undefined || b.kind !== 'citizen' || b.knockT > 0 || b.pushT > 0 ? 1 : Math.min(1, Math.max(0, (clock - b.flT) / CH_FLINCH_T));",
    "const CH_FLINCH = (b) => b.flT === undefined || b.kind !== 'citizen' || b.boss || b.bBoss || b.knockT > 0 || b.pushT > 0 ? 1 : Math.min(1, Math.max(0, (clock - b.flT - CH_FLINCH_STOP) / CH_FLINCH_T));   /* c671: 보스 제외 */")
# c671-2: 건물 안 고정 인원 — 랜덤 인원 위에 늘 더한다: 군부대 터렛 1 (정문을 마주 보는 안쪽) · 소방서 경찰 2 · 경찰서 경찰 2
rep("        for (const type of list) if (type !== null) inPut(B, type);",
    "        for (const type of list) if (type !== null) inPut(B, type);\n"
    "        if (B.type === 'fire' || B.type === 'police') { inPut(B, 'police'); inPut(B, 'police'); }   /* c671: 고정 경찰 2 */\n"
    "        if (B.type === 'army') chInTurret(B);   /* c671: 고정 터렛 1 */")
rep("  function chBarTurret(X) {",
    "  function chMakeTurret(t) {                   // c671: 군인 바탕 → 고정 터렛 (건널목 터렛과 같은 몸 · 체력 3배)\n"
    "    t.robot = t.turret = true; chRobotAny = true; t.noLure = true; t.fixed = true; t.tick = 0; t.hp = t.maxHp = t.maxHp * 3;\n"
    "    t.r = BODY * 1.35; t.halfH = RADIUS * 1.35; t.mesh.scale.setScalar(1.35); t.mesh.geometry = chSqGeo; t.mesh.material.color.setHex(0x4d5560); chAddGun(t, 0.6, 0.2, 0x1a1d21);\n"
    "  }\n"
    "  function chInTurret(B) {                     // c671: 건물 안 터렛 — 정문에서 안쪽으로 들어간 한가운데 (방 · 벽에 안 걸리는 가장 깊은 자리)\n"
    "    const L = (B.locks || []).find((q) => q.front); if (!L) return null;\n"
    "    const nx = L.side === 'e' ? 1 : L.side === 'w' ? -1 : 0, nz = L.side === 's' ? 1 : L.side === 'n' ? -1 : 0, dep = nx ? B.x1 - B.x0 : B.z1 - B.z0;\n"
    "    for (let d = dep * 0.6; d >= 1.4; d -= 0.4) { const x = L.cx - nx * d, z = L.cz - nz * d;\n"
    "      if (x < B.x0 + 0.9 || x > B.x1 - 0.9 || z < B.z0 + 0.9 || z > B.z1 - 0.9) continue;\n"
    "      if ((B.rooms || []).some((Q) => x > Q.x0 - 0.9 && x < Q.x1 + 0.9 && z > Q.z0 - 0.9 && z < Q.z1 + 0.9)) continue;\n"
    "      const nm = chNoMix, ex = chExact; chNoMix = true; chExact = true; const t = chPut(x, z, B, 'soldier', B); chNoMix = nm; chExact = ex;\n"
    "      t.post = B; chMakeTurret(t); t.inTur = true; return t; }\n"
    "    return null;\n"
    "  }\n"
    "  function chBarTurret(X) {")
# c671-3: 보물상자 — 어느 건물이든 장비 · 무기 19종이 같은 확률 (건물별 지정 아이템 · 희귀 구분 없음). 판마다 첫 상자 = 무기 규칙은 그대로
rep("  const CH_HOUSE_SAFE = 0.5;", "  for (const k of Object.keys(CH_DROP)) CH_DROP[k] = { spec: [], p: 0, rest: 100, flat: true };   /* c671: 모든 보물상자 완전 랜덤 */\n  const CH_HOUSE_SAFE = 0.5;")
pathlib.Path('c671_patch.py').write_text('C671_R = ' + repr(R) + '\n')
print(len(R))
