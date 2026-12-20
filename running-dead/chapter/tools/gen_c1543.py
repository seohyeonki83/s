import pathlib
s = pathlib.Path('c1542.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))

# 이동 1.5배 빠르게 · 멈추는 자리를 가운데 쪽으로 (옆 갈래 공장과 귀퉁이가 거의 맞닿는다)
rep("CH_TC_MOVE = 360 /* c1529: 이동 속도 절반 (전 180) */, CH_TC_D0 = CH_TC_L - 1.9, CH_TC_D1 = CH_TC_B - CH_TC_FAC_S / 2,",
    "CH_TC_D0 = CH_TC_L - 1.9, CH_TC_D1 = 7.5 /* c1543: 가운데에서 7.5칸까지 들어온다 — 네 공장이 사거리 한가운데서 만난다 (옆 갈래 공장과 귀퉁이 사이 4.4칸) (병력이 빠져나갈 틈) (전: 큰 사각형 바깥선 16.3) */, CH_TC_MOVE = (CH_TC_D0 - CH_TC_D1) / ((CH_TC_D0 - (CH_TC_B - CH_TC_FAC_S / 2)) / 360 * 1.5) /* c1543: 이동 속도 1.5배 (c1529: 절반) */,")
# 체력 3분의 1 줄임
rep("* 7000 / 10065.288258667504", "* 7000 / 10065.288258667504 * 2 / 3 /* c1543: 3분의 1 줄임 */")
rep("t.maxHp * 3 * 5000 / 2571.6689857686706", "t.maxHp * 3 * 5000 / 2571.6689857686706 * 2 / 3 /* c1543: 3분의 1 줄임 */")
# 증원 40초마다
rep("const CH_TC_ST0 = 15, CH_TC_STP = 60;", "const CH_TC_ST0 = 15, CH_TC_STP = 40 /* c1543: 40초마다 (0:55 · 1:35 · 2:15 · 2:55) */;")

# 방패 군인 (뒤따르는 병력의 우두머리) — 군수공장이 길을 막으면 공장 옆으로 돌아간다 (공장이 가운데로 들어오면서 생긴 일)
rep("    toward(c, tx, tz, sp); if (c.space) return wantV;",
    "    if (CHAPTER && CH_TYPEC && chC) { const W = chTcDetour(c, tx, tz); if (W) { tx = W[0]; tz = W[1]; } }   /* c1543 */\n"
    "    toward(c, tx, tz, sp); if (c.space) return wantV;")
rep("  function chTbVia(c, tx, tz, sp) {",
    "  function chTcDetour(c, tx, tz) {               // c1543: c에서 (tx, tz)로 가는 줄이 군수공장 (앞 기관포 포함 · 몸 크기만큼 넓힌 상자)을 지나면 공장 옆 돌아갈 자리를 준다\n"
    "    const r = (c.r || BODY) + 0.3, HB = CH_TC_FAC_S / 2 + 0.1, HF = CH_TC_FAC_S / 2 + 0.9, HZ = CH_TC_FAC_S / 2 + 0.9;   /* 줄이 공장 몸 (넓히지 않은 상자)을 지날 때만 — 귀퉁이 스치는 건 둥근 콜라이더가 미끄러뜨린다 */\n"
    "    for (const M of chC.fac) { if (M.dead) continue; const co = Math.cos(M.g.rotation.y), si = Math.sin(M.g.rotation.y), L = (x, z) => [(x - M.x) * co - (z - M.z) * si, (x - M.x) * si + (z - M.z) * co];\n"
    "      const [ax, az] = L(c.foot.x, c.foot.z), [bx, bz] = L(tx, tz); let t0 = 0, t1 = 1, ok = true;\n"
    "      for (const [p, d, lo, hi] of [[ax, bx - ax, -HB, HF], [az, bz - az, -HZ, HZ]]) { if (Math.abs(d) < 1e-9) { if (p < lo || p > hi) ok = false; continue; } let u = (lo - p) / d, v = (hi - p) / d; if (u > v) [u, v] = [v, u]; t0 = Math.max(t0, u); t1 = Math.min(t1, v); }\n"
    "      if (!ok || t0 > t1) continue;\n"
    "      if (Math.abs(az) < HZ) { const s = Math.abs(bz) > 0.3 ? Math.sign(bz) : Math.sign(az) || 1; return chTcW(M, ax, s * (HZ + r)); }   // 앞 · 뒤 · 안 — 옆으로 비켜선다\n"
    "      return chTcW(M, bx > ax ? HF + r : -HB - r, Math.sign(az) * (HZ + r));   // 옆 — 목표 쪽 귀퉁이로\n"
    "    }\n"
    "    return null;\n"
    "  }\n"
    "  function chTbVia(c, tx, tz, sp) {")

# 군수공장 콜라이더 — 모서리는 둥글게 민다 (공장 사이 틈으로 빠져나갈 수 있게)
rep("const lx = dx * c - dz * s, lz = dx * s + dz * c, ex = HX + r - Math.abs(lx), ez = HZ + r - Math.abs(lz); if (ex <= 0 || ez <= 0) return;",
    "const lx = dx * c - dz * s, lz = dx * s + dz * c, ex = HX + r - Math.abs(lx), ez = HZ + r - Math.abs(lz); if (ex <= 0 || ez <= 0) return;\n"
    "        { const qx = Math.abs(lx) - HX, qz = Math.abs(lz) - HZ; if (qx > 0 && qz > 0) { const q = Math.hypot(qx, qz); if (q >= r) return; const k = (r - q) / q, mx = Math.sign(lx) * qx * k, mz = Math.sign(lz) * qz * k; u.foot.x += mx * c + mz * s; u.foot.z += -mx * s + mz * c; return; } }   /* c1543: 귀퉁이 바깥은 둥글게 */")

pathlib.Path('c1543_patch.py').write_text('C1543_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
