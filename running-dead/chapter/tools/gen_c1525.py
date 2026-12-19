import pathlib
s = pathlib.Path('c1524.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))

# ── 타입 C 비율은 30초 뒤부터 (4분짜리 비율을 그대로 30초 뒤로)
rep("const chTcKind = () => { const t = Math.min(3, chC.T / 80 /* c1524: 4분 기준 */),",
    "const chTcKind = () => { const t = Math.min(3, Math.max(0, chC.T - CH_TC_EARLY) / 80 /* c1524: 4분 기준 · c1525: 30초 뒤부터 */),")
# ── 처음 30초 — 훈련병 (경찰과 같은 체력 · 행동 · 권총 · 군인 색) 또는 전투군인 반반
rep("  function chTcDispatch(M) {\n    const k = chTcKind(), hunt = (c) => { c.mopHunt = true; return c; };\n",
    "  const CH_TR_COL = 0xb88b35;   /* c1525: 훈련병 색 — 군인 색에 노랑 25% */\n"
    "  const CH_TC_EARLY = 30;   /* c1525: 처음 30초는 비율 없이 훈련병 · 전투군인 반반 */\n"
    "  function chTcTrainee(x, z) { const c = chTcGun(x, z, 'police'); c.tcU = 'tr'; c.mesh.material.color.setHex(CH_TR_COL); c.baseCol = CH_TR_COL; return c; }   /* c1525: 훈련병 — 경찰 그대로 · 색만 군인 (노랑 살짝) */\n"
    "  function chTcDispatch(M) {\n    const hunt = (c) => { c.mopHunt = true; return c; };\n"
    "    if (chC.T < CH_TC_EARLY) { const [x, z] = chTcPut(M, 0, 1); hunt(Math.random() < 0.5 ? chTcTrainee(x, z) : chTcMelee(x, z, false)); }   /* c1525: 처음 30초 */\n"
    "    else { const k = chTcKind();\n")
rep("      F.forEach((t, i) => { const [bx, bz] = chTcW(M, CH_TC_FAC_S / 2 + 0.2, (i - (F.length - 1) / 2) * 0.9), c = chTcGun(bx, bz, t); c.slotA = Math.random() * Math.PI * 2; c.slotK = rand(0.2, 0.75); c.tbLd = Ld; Ld.tbF.push(c); });\n    }\n",
    "      F.forEach((t, i) => { const [bx, bz] = chTcW(M, CH_TC_FAC_S / 2 + 0.2, (i - (F.length - 1) / 2) * 0.9), c = chTcGun(bx, bz, t); c.slotA = Math.random() * Math.PI * 2; c.slotK = rand(0.2, 0.75); c.tbLd = Ld; Ld.tbF.push(c); });\n    } }\n")

# ── 훈련병 첫 만남 소개 — 이름 · 군인 색 · 설명
rep("    soldier: { col: '#' + COLOR.soldier.toString(16).padStart(6, '0'), name: '군인',",
    "    trainee: { col: '#b88b35', name: '훈련병', say: '훈련 중인 군인' },   /* c1525 */\n"
    "    soldier: { col: '#' + COLOR.soldier.toString(16).padStart(6, '0'), name: '군인',")
rep("const k = b.turret ? 'turret' : b.sg ? 'sg' : b.robot ? 'robot' : b.sniper ? 'sniper' : b.soldier ? 'soldier' : b.police ? 'police' :",
    "const k = b.turret ? 'turret' : b.sg ? 'sg' : b.robot ? 'robot' : b.sniper ? 'sniper' : b.soldier ? 'soldier' : b.tcU === 'tr' ? 'trainee' /* c1525 */ : b.police ? 'police' :")

# ── 공장 출동 쿨타임 — 처음 30초 20% 빠르게 (× 0.8) · 30초 뒤 원래보다 10% 느리게 (× 1.1)
rep("C.sp += (CH_TC_CD - CH_TC_CD_DN * C.dn) / L.length; } }",
    "C.sp += (CH_TC_CD - CH_TC_CD_DN * C.dn) / L.length * (C.T < CH_TC_EARLY ? 0.8 : 1.1) /* c1525: 처음 30초 20% 빠르게 · 뒤 10% 느리게 */; } }")

pathlib.Path('c1525_patch.py').write_text('C1525_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
