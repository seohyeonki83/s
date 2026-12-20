import pathlib
s = pathlib.Path('c1546.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
def seg(a, b):
    i = s.index(a); j = s.index(b, i); assert s.count(a) == 1; return s[i:j]

# ── 1. 건잭 뒷모습 — 머리가 등 뒤로 깔린다 (깊이) ─────────────
a = "    P(B, chTcPoly([[-0.125, 0.355], [0.125, 0.355], [0.135, 0.415], [0.095, 0.46], [-0.095, 0.46], [-0.135, 0.415]]), 0x14181c, 0, 0);   // 머리 — 낮고 넓게 (어깨 사이에 파묻힌다)\n    P(B, chTcPoly([[-0.105, 0.37], [0.105, 0.37], [0.115, 0.412], [0.082, 0.443], [-0.082, 0.443], [-0.115, 0.412]]), 0x2c343c, 0, 0);\n    Pf(B, R(0.18, 0.032), 0xffb020, 0, 0.408); Pf(B, R(0.055, 0.011), 0xfff0c0, -0.04, 0.414);   // 눈 띠\n"
rep(a, "    const Hd = new THREE.Group(); B.add(Hd);   /* c1547: 머리 묶음 — 뒷모습일 때는 깊이를 뒤로 물린다 (등 뒤에 깔린다) */\n" + a.replace("    P(B, chTcPoly([[-0.125,", "    P(Hd, chTcPoly([[-0.125,").replace("    P(B, chTcPoly([[-0.105,", "    P(Hd, chTcPoly([[-0.105,").replace("    Pf(B, R(0.18, 0.032)", "    Pk(Hd, chTcPoly([[-0.082, 0.386], [0.082, 0.386], [0.09, 0.412], [0.066, 0.434], [-0.066, 0.434], [-0.09, 0.412]]), 0x3d4752, 0, 0); Pk(Hd, R(0.012, 0.046), 0x14181c, 0, 0.41);   // 뒤통수 판 · 이음매 (뒷모습에만)\n    Pf(Hd, R(0.18, 0.032)").replace("Pf(B, R(0.055, 0.011)", "Pf(Hd, R(0.055, 0.011)"))
a = "    Pk(B, chTcPoly([[-0.082, 0.386], [0.082, 0.386], [0.09, 0.412], [0.066, 0.434], [-0.066, 0.434], [-0.09, 0.412]]), 0x3d4752, 0, 0); Pk(B, R(0.012, 0.046), 0x14181c, 0, 0.41);   // 뒤통수 판 · 이음매\n"
rep(a, "")
a = "    // c1546: 뒷모습 조각 — 등짝에 붙은 동력 배낭 (위 모서리에 배기관 둘) · 뒤통수. 어깨 · 팔 위에 그린다 (등이 가장 앞이다)\n"
rep(a, "    // c1546: 뒷모습 조각 — 등짝에 붙은 동력 배낭 (위 모서리에 배기관 둘). 어깨 · 팔 위에 그린다 (등이 가장 앞이다 · 머리는 그 뒤)\n")
a = "c.jk = { G, B, T, F, Kb, bk: 0, tv: 0,"
rep(a, "c.jk = { G, B, T, F, Kb, Hd, bk: 0, tv: 0,")
a = "for (const m of J.Kb) m.visible = !!bk; }"
rep(a, "for (const m of J.Kb) m.visible = !!bk; J.Hd.position.z = bk ? -0.012 : 0 /* c1547: 머리가 등 뒤로 */; }")

# ── 2. 보스급 체력바 = 빨강 한 줄 (건잭 · 박격포 로봇 · 공장 앞 기관포) ─────────────
BAR = lambda v: " chTbBossBar(%s); if (%s.hpBar) { %s.hpDisp = %s.hp; %s.hpBar.scale.x = barW(%s, false); }   /* c1547: 보스급 체력바 = 다른 보스처럼 빨강 한 줄 */" % ((v,) * 6)
a = "c.hp = c.maxHp = chTcBigHp(); c.tcSpd = CH_TB_LD_SPD; c.dmgK"
rep(a, "c.hp = c.maxHp = chTcBigHp();" + BAR('c') + " c.tcSpd = CH_TB_LD_SPD; c.dmgK")
a = "c.tcHow = true; c.hp = c.maxHp = chTcBigHp(); c.tcSpd"
rep(a, "c.tcHow = true; c.hp = c.maxHp = chTcBigHp();" + BAR('c') + " c.tcSpd")
a = "/* c1534: 공장 기관포 — 터렛과 따로 · 체력 = 터렛의 3배 */"
rep(a, a + BAR('t'))

# ── 3. 수감자 — 한 판에 1마리 (네 구역 중 한 곳) ─────────────
a = "n = Math.max(1, Math.round(HA.length / 4));   /* c1542: 집 4채 중 1채 (반올림 · 적어도 1채) — 뒤쪽 벽 귀퉁이에 철창 방 */"
rep(a, "n = 1;   /* c1547: 한 판에 철창 하나 (네 구역 중 한 곳 · 덩치 / 히드라는 랜덤) — 뒤쪽 벽 귀퉁이에 철창 방 */")

# ── 4. 방패 군인 20% 작게 · 집 밖 인원 절반 · 집마다 군인 1~2명 ─────────────
a = "c.mesh.scale.setScalar(1.6); c.r *= 1.6; c.halfH = RADIUS * 1.6;"
rep(a, "c.mesh.scale.setScalar(1.28); c.r *= 1.28; c.halfH = RADIUS * 1.28; /* c1547: 20% 줄임 (1.6 → 1.28) */")
a = "sm.scale.setScalar(1.6) /* c1540: 몸과 같이 1.6배 */;"
rep(a, "sm.scale.setScalar(1.28) /* c1547: 몸과 같이 1.28배 */;")
a = "n0 = 3 + (Math.random() < 2 / 3 ? 1 : 0) /* c1535: 구역 길거리 사람 3~4명 (전 4~7) */, n = n0 + 3 /* c1537: + 하양 3명 고정 */;"
rep(a, "n0 = 2 /* c1547: 집 밖 인원 절반 — 구역마다 3~4명 (전 6~7) */, n = n0 + 1 + (Math.random() < 1 / 3 ? 1 : 0) /* 뒤쪽은 하양 */;")
a = "if (!got) inPut(B, 'attacker');   /* c1545: 빈 건물은 없다 */ continue; }"
rep(a, "if (!got) inPut(B, 'attacker');   /* c1545: 빈 건물은 없다 */ if (B.type === 'house') for (let i = 0, n = 1 + (Math.random() < 0.5 ? 1 : 0); i < n; i++) inPut(B, 'soldier');   /* c1547: 집마다 군인 1~2명 반드시 */ continue; }")

# ── 5. 소품 수 3분의 1 줄임 ─────────────
a = "      for (let i = 0; i < 2; i++) for (let k = 0; k < 300; k++) {   // 적치장 2칸"
rep(a, "      for (let i = 0, nP = R() < 1 / 3 ? 2 : 1 /* c1547: 적치장 1칸 (셋에 한 번 2칸) */; i < nP; i++) for (let k = 0; k < 300; k++) {   // 적치장")
a = "Array.from({ length: 2 + Math.floor(R() * 2) }, () => LOOSE"
rep(a, "Array.from({ length: 1 + Math.floor(R() * 2) /* c1547 */ }, () => LOOSE")
for old, new in [
 ("fill(['ammo', 'shells', 'jerry'], 3); }", "fill(['ammo', 'shells', 'jerry'], 2); }"),
 ("fill(['toolc', 'weld', 'fdrum', 'jerry'], 3); }", "fill(['toolc', 'weld', 'fdrum', 'jerry'], 2); }"),
 ("fill(['fdrum', 'reel', 'jerry'], 3); }", "fill(['fdrum', 'reel', 'jerry'], 2); }"),
 ("wall('slab', 'wbench', N(1, 2), 0.6); wall('prop', 'toolc', 1, 0.1); if (P(0.6)) wall('prop', 'ctrl', 1, 0.15); fill(['gearp', 'fdrum', 'weld', 'jerry'], 7); }", "wall('slab', 'wbench', 1, 0.6); wall('prop', 'toolc', 1, 0.1); fill(['gearp', 'fdrum', 'weld', 'jerry'], 5); }"),
 ("wall('prop', 'wrack', 2, 0.1); drop('spal', 1, 0.5); wall('slab', 'prack', 1, 0.6); fill(['ammo', 'shells', 'ammo', 'jerry'], 8); }", "wall('prop', 'wrack', 1, 0.1); drop('spal', 1, 0.5); wall('slab', 'prack', 1, 0.6); fill(['ammo', 'shells', 'ammo', 'jerry'], 5); }"),
 ("wall('slab', 'prack', N(1, 2), 0.6); drop('pstack', 1, 0.5); fill(['gearp', 'reel', 'crate', 'ammo'], 8); }", "wall('slab', 'prack', 1, 0.6); drop('pstack', 1, 0.5); fill(['gearp', 'reel', 'crate', 'ammo'], 5); }"),
 ("for (let i = 0; i < ln.n; i++) { const a = ln.a0 + (i + 0.5) * ln.L; for (const s2 of [ln.sg, -ln.sg])", "for (let i = 0; i < ln.n; i += 2 /* c1547: 로봇 팔은 한 칸 걸러 */) { const a = ln.a0 + (i + 0.5) * ln.L; for (const s2 of [ln.sg, -ln.sg])"),
 ("hn = P(0.5) ? 2 : 1, c0 = ln.a0", "hn = 1 /* c1547 */, c0 = ln.a0"),
 ("          scatter('mech', 1, 0.3); scatter('turretp', 1, 0.3); scatter('engine', 1, 0.3);", "          { const T3 = chTcShuf(['mech', 'turretp', 'engine']); scatter(T3[0], 1, 0.3); scatter(T3[1], 1, 0.3); }   /* c1547: 셋 중 둘 */"),
 ("          wall('slab', 'wbench', 2, 0.6); wall('slab', 'prack', 2, 0.6); wall('prop', 'lathe', 1, 0.15); wall('prop', 'ctrl', 1, 0.15); if (P(0.7)) wall('prop', 'gen', 1, 0.15); wall('prop', 'toolc', N(1, 2), 0.1); wall('prop', 'wrack', 1, 0.1);", "          wall('slab', 'wbench', 1, 0.6); wall('slab', 'prack', 1, 0.6); wall('prop', 'lathe', 1, 0.15); wall('prop', 'ctrl', 1, 0.15); wall('prop', 'toolc', 1, 0.1);   /* c1547: 소품 3분의 1 줄임 */"),
 ("fill(['weld', 'gearp', 'ammo', 'crate', 'shells', 'fdrum'], 20);", "fill(['weld', 'gearp', 'ammo', 'crate', 'shells', 'fdrum'], 14);"),
]: rep(old, new)

# ── 6. 군수공장 업그레이드 연출 — 카메라 흔들림 없음 · 이펙트는 바뀌는 부분에만 · 무기 장착 강조 ─────────────
for old, new in [
 ("pops.push({ u0: 0.66 + j * 0.04, g: e.q,", "pops.push({ u0: 0.52 + j * 0.04, g: e.q,"),
 ("pops.push({ u0: 0.74, g: q, s: 1,", "pops.push({ u0: 0.6, g: q, s: 1,"),
 ("inn.forEach((q, j) => pops.push(Object.assign(q, { u0: 0.8 + j * 0.07 })));", "inn.forEach((q, j) => pops.push(Object.assign(q, { u0: 0.72 + j * 0.09, arm: true, hr: [0, 0.6, 0.85, 1.3, 0.65][k] })));   /* c1547: 무기는 맨 나중에 하나씩 — 노란 고리 두 번으로 짚어 준다 */"),
 ("0xfff1c9, -0.43, 0); ring.visible = false; scene.add(ring);", "0xfff1c9, -0.43, 0); ring.visible = false; scene.add(ring); const hl = [];"),
 ("puff(wx + rand(-0.08, 0.08), 0.9, wz, 0xf4f4f4, 0.45, rand(1.6, 2.4), rand(0.5, 0.9), rand(-0.5, 0.5), rand(2.4, 3.6) * v, rand(-0.5, 0.5), 0.75)", "puff(wx + rand(-0.08, 0.08), 0.9, wz, 0xf4f4f4, 0.3, rand(0.9, 1.4), rand(0.5, 0.8), rand(-0.4, 0.4), rand(2.4, 3.6) * v, rand(-0.4, 0.4), 0.5)"),
 ("amp = u < 0.44 ? Math.min(1, u / 0.16) : Math.max(0, 1 - (u - 0.44) / 0.08);", "amp = u < 0.3 ? Math.min(1, u / 0.12) : Math.max(0, 1 - (u - 0.3) / 0.08);\n        for (const h of hl) { const q = (tt - h.t0) / 0.42; if (q < 0) continue; if (!h.m) { h.m = chTbFlat(new THREE.RingGeometry(0.8, 1, 40).rotateX(-Math.PI / 2), 0xffd24a, -0.4, 0.95); h.m.position.set(h.x, 0.09, h.z); scene.add(h.m); } h.m.visible = q < 1; h.m.scale.setScalar(h.r * (0.35 + 1.1 * q)); h.m.material.opacity = 0.95 * Math.max(0, 1 - q); }   /* c1547: 새 무기 자리 고리 */"),
 ("once('go', () => { chShake(0.3); steam(3, 1.2); });", "once('go', () => { steam(1, 1); });   /* c1547: 카메라 흔들림 없음 */"),
 ("let sc = s0; if (u >= 0.44) sc = s0 * 0.84 + (s1 - s0 * 0.84) * back((u - 0.44) / 0.2); else if (u > 0.2) { const t = (u - 0.2) / 0.24; sc = s0 * (1 - 0.16 * t * t); }", "let sc = s0; if (u >= 0.3) sc = s0 * 0.9 + (s1 - s0 * 0.9) * back((u - 0.3) / 0.2); else if (u > 0.1) { const t = (u - 0.1) / 0.2; sc = s0 * (1 - 0.1 * t * t); }"),
 ("chTcLen(M, u < 0.5 ? h0 : h0 + (h1 - h0) * back((u - 0.5) / 0.14));", "chTcLen(M, u < 0.36 ? h0 : h0 + (h1 - h0) * back((u - 0.36) / 0.14));"),
 ("        if (u < 0.44) {   // 끓어오른다", "        if (u < 0.3) {   // 끓어오른다"),
 ("if ((smT -= dt) <= 0) { smT = 0.07; steam(1, 1 + u * 2); }", "if ((smT -= dt) <= 0) { smT = 0.2; steam(1, 1 + u * 2); }"),
 ("if ((spT -= dt) <= 0) { spT = 0.14 - 0.2 * u; const a = Math.random() * Math.PI * 2, [wx, wz] = chTcW(M, Math.cos(a) * h0 * 1.2, Math.sin(a) * H * 1.2); chSparks(wx, wz, 4, 0.5, 0.7); }", "if ((spT -= dt) <= 0) { spT = 0.3; const a = Math.random() * Math.PI * 2, [wx, wz] = chTcW(M, Math.cos(a) * h0 * 1.2, Math.sin(a) * H * 1.2); chSparks(wx, wz, 3, 0.4, 0.3); }"),
 ("const t = Math.max(0, Math.min(1, (u - 0.2) / 0.2)); for (const w of W0.ws)", "const t = Math.max(0, Math.min(1, (u - 0.1) / 0.18)); for (const w of W0.ws)"),
 ("const q = Math.max(0, Math.min(1, (u - 0.22) / 0.2)); o.g.scale.setScalar(", "const q = Math.max(0, Math.min(1, (u - 0.1) / 0.18)); o.g.scale.setScalar("),
 ("          once('boom', () => {   // 쾅 — 섬광 · 충격파 · 볼트 조각 · 먼지 · 김", "          once('boom', () => {   // 철컥 — 몸이 커진다 (c1547: 몸 전체를 덮는 섬광 · 연기 · 조각 없이 바닥 고리만)"),
 ("            puffA(M.x, 0.7, M.z, 0xfff3b0, 2.2, 14 * s1, 0.4, 0, 0, 0, 1); puffA(M.x, 0.7, M.z, 0xffffff, 1.2, 8 * s1, 0.22, 0, 0, 0, 1);\n", ""),
 ("            for (let i = 0; i < 22; i++) { const a = i / 22 * Math.PI * 2, r = H * 1.25 * s1; puff(M.x + Math.cos(a) * r, 0.5, M.z + Math.sin(a) * r, 0xf2ead8, 0.7, rand(2.2, 3.4), rand(0.6, 1), Math.cos(a) * 5.5, 0.9, Math.sin(a) * 5.5, 0.8); }\n", ""),
 ("            debris(M.x, M.z, 26, [0xb8893a, 0x5d4a36, 0x2a2f35, 0xd9b46a], 0.36, 9); dust(M.x, M.z, 18, 2.6); chSparks(M.x, M.z, 24, 0.7, 1.9); steam(5, 1.8); chShake(0.8);\n", ""),
 ("{ const t = (u - 0.44) / 0.17; ring.visible = t < 1; ring.position.set(M.x, 0.07, M.z); ring.scale.setScalar(H * s1 * (1.2 + 6 * t)); ring.material.opacity = 0.9 * Math.max(0, 1 - t); }", "{ const t = (u - 0.3) / 0.17; ring.visible = t < 1; ring.position.set(M.x, 0.07, M.z); ring.scale.setScalar(Math.hypot(h1, H) * s1 * (1.08 + 2.2 * t)); ring.material.opacity = 0.55 * Math.max(0, 1 - t); }"),
 ("if (u >= 0.5) once('len', () => {", "if (u >= 0.36) once('len', () => {"),
 ("if (h1 > h0) { chShake(0.5); for (const sx of [-1, 1]) for (const sz of [-1, 0, 1]) { const [wx, wz] = chTcW(M, sx * h1, sz * H * 0.8); chSparks(wx, wz, 7, 0.6, 1.2); puff(wx, 0.4, wz, 0xd8cfbd, 0.5, rand(1.4, 2), 0.6, M.ux * sx * 2.4 + rand(-0.6, 0.6), 0.6, M.uz * sx * 2.4 + rand(-0.6, 0.6), 0.7); } } });", "if (h1 > h0) for (const sx of [-1, 1]) { const [wx, wz] = chTcW(M, sx * h1, 0); chSparks(wx, wz, 5, 0.5, 0.4); for (let i = 0; i < 2; i++) puff(wx, 0.4, wz, 0xd8cfbd, 0.3, rand(0.8, 1.2), 0.5, M.ux * sx * 2 + rand(-0.5, 0.5), 0.5, M.uz * sx * 2 + rand(-0.5, 0.5), 0.55); } });"),
 ("const t = (u - 0.58 - (np - 1 - (j >> 1)) * 0.035) / 0.1;", "const t = (u - 0.44 - (np - 1 - (j >> 1)) * 0.035) / 0.1;"),
 ("for (let i = 0; i < 4; i++) puff(wx + rand(-0.3, 0.3), 0.2, wz + rand(-0.3, 0.3), 0xb9ad96, 0.4, 1.3, 0.6, rand(-1, 1), 0.5, rand(-1, 1), 0.6); if (!(j & 1)) chShake(0.24); }); });", "for (let i = 0; i < 2; i++) puff(wx + rand(-0.2, 0.2), 0.2, wz + rand(-0.2, 0.2), 0xb9ad96, 0.3, 0.9, 0.5, rand(-0.8, 0.8), 0.4, rand(-0.8, 0.8), 0.5); }); });"),
 ("back((u - 0.46) / 0.1)", "back((u - 0.32) / 0.1)"),
 ("for (const p of pops) { const t = (u - p.u0) / 0.11; if (t <= 0) continue;", "for (const p of pops) { const t = (u - p.u0) / (p.arm ? 0.14 : 0.11); if (t <= 0) continue;"),
 ("chSparks(wx, wz, p.dk ? 12 : 8, 0.6, p.dk ? 1.3 : 0.9); chShake(p.ex ? 0.2 : 0.32);", "chSparks(wx, wz, p.arm ? 10 : p.dk ? 6 : 5, 0.6, 0.4); if (p.arm) for (const dl of [0, 0.16]) hl.push({ x: wx, z: wz, t0: tt + dl, r: p.hr || 1 });"),
 ("if (p.pipe) { for (let i = 0; i < 4; i++) puff(wx, 0.5, wz, i < 2 ? 0xffa21e : 0x2e2e2e,", "if (p.pipe) { for (let i = 0; i < 3; i++) puff(wx, 0.5, wz, i < 1 ? 0xffa21e : 0x2e2e2e,"),
 ("else for (let i = 0; i < (p.ex ? 5 : 3); i++) puff(wx + rand(-0.15, 0.15), 0.7, wz + rand(-0.15, 0.15), p.ex ? 0x2e2e2e : 0xf2ead8, 0.4, rand(1.2, 1.9), rand(0.4, 0.7), rand(-1.2, 1.2), rand(1, 2.4), rand(-1.2, 1.2), 0.7); }); }", "else if (p.ex) for (let i = 0; i < 2; i++) puff(wx + rand(-0.15, 0.15), 0.7, wz + rand(-0.15, 0.15), 0x2e2e2e, 0.3, rand(0.9, 1.3), rand(0.4, 0.7), rand(-0.6, 0.6), rand(1, 2.4), rand(-0.6, 0.6), 0.6); }); }   /* c1547: 무기 · 덧댄 장갑은 연기로 안 가린다 */"),
 ("if (u > 0.95) once('fin', () => { steam(4, 1.5); chShake(0.25); for (const e of M.ex) if (!e.stk && e.lv <= k) { const [wx, wz] = chTcW(M, e.q.sp[0] - d1, e.q.sp[1]); for (let i = 0; i < 2; i++) puff(", "if (u > 0.95) once('fin', () => { for (const e of M.ex) if (!e.stk && e.lv <= k) { const [wx, wz] = chTcW(M, e.q.sp[0] - d1, e.q.sp[1]); for (let i = 0; i < 1; i++) puff("),
 ("scene.remove(ring); chTcLvLook(M, k);", "scene.remove(ring); for (const h of hl) if (h.m) scene.remove(h.m); chTcLvLook(M, k);"),
 ("camDist = U.dz * (u < 0.44 ? 1 - 0.14 * ez(u / 0.44) : 0.86 + 0.14 * U.tr.back((u - 0.44) / 0.2));", "camDist = U.dz * (u < 0.3 ? 1 - 0.08 * ez(u / 0.3) : 0.92 + 0.08 * ez(Math.min(1, (u - 0.3) / 0.3)));   /* c1547: 튕김 없이 부드럽게 */"),
]: rep(old, new)

# ── 7. 상단 UI ─────────────
a = "if (CH_TYPEC) return '군수공장 파괴 · 남은 군수공장 ' + (chC ? chC.fac.filter((M) => !M.dead).length : 4);"
rep(a, "if (CH_TYPEC) return '군수공장 전부 파괴';   /* c1547: 남은 수는 안 알린다 */")
a = "(chSf.cdS ? '<div class=\"cd\">' + chSf.cdS + '</div>' : '')"
rep(a, "(chSf.cdS ? '<div class=\"cd' + (CH_TYPEC ? ' big' : '') + '\">' + chSf.cdS + '</div>' : '')")
a = "#stars .obj .cd{font-size:11px;color:#ffd34d}"
rep(a, a + "#stars .obj .cd.big{font-size:22px;line-height:1.25}")

a = "s = (chC.stg === 0 ? '군수공장 증원까지 ' : '다음 군수공장 증원까지 ') +"
rep(a, "s = (chC.stg === 0 ? '군수공장<br>증원까지 ' : '다음 군수공장<br>증원까지 ') /* c1547: 글자가 2배라 두 줄 (미니맵에 안 닿게) */ +")

# ── 8. 박격포 — 1.5초 · 낮은 포물선 · 포탄 3배 · 자동차 폭발 같은 착탄 ─────────────
a = "CH_TC_HW_H = 14 /* c1531: 포탄이 똑바로 솟는 높이 (전: 포물선 높이 5) */;"
rep(a, "CH_TC_HW_H = 3.2 /* c1547: 낮은 포물선 — 올라갔다 내려오는 것이 화면에 다 보인다 (전: 똑바로 14) */, CH_TC_HW_SK = 3 /* c1547: 포탄 크기 3배 */, chTcV1 = new THREE.Vector3(), chTcV2 = new THREE.Vector3();")
a = "CH_TC_HW_AIM = 3, CH_TC_HW_FLY = 1;"
rep(a, "CH_TC_HW_AIM = 3, CH_TC_HW_FLY = 1.5 /* c1547 */;")
a = seg("    if (S.shell) { const u = Math.min(1, (S.t - CH_TC_HW_AIM) / CH_TC_HW_FLY), g = S.shell, H = CH_TC_HW_H;", "    if (S.t >= CH_TC_HW_AIM + CH_TC_HW_FLY) { chTcHwHit(S); return true; }")
rep(a, """    if (S.shell) { const u = Math.min(1, (S.t - CH_TC_HW_AIM) / CH_TC_HW_FLY), g = S.shell, H = CH_TC_HW_H, P = (w, o) => o.set(S.sx + (S.x - S.sx) * w, S.my + (0.4 - S.my) * w + H * 4 * w * (1 - w), S.sz + (S.z - S.sz) * w);   // c1547: 포물선 — 발사관에서 조준점까지 (화면 안에서 올라갔다 내려온다)
      P(u, g.position); const A = P(Math.max(0, u - 0.03), chTcV1).project(camera), B = P(Math.min(1, u + 0.03), chTcV2).project(camera);
      g.quaternion.copy(camera.quaternion); g.rotateZ(Math.atan2(B.y - A.y, (B.x - A.x) * (camera.aspect || 1)) - Math.PI / 2); g.scale.setScalar(CH_TC_HW_SK * (1 + 0.3 * Math.sin(Math.PI * u))); S.fl.visible = u < 0.45;   // 날아가는 쪽으로 머리를 돌린다 · 꼭대기에서 가장 크다
      if (u < 1 && Math.random() < 0.8) puff(g.position.x, g.position.y, g.position.z, 0xbdb6a6, 0.5, 1.3, 0.4, 0, 0, 0, 0.5); }
""")
a = "    boom(x, z); debris(x, z, 10, [0x3a3a32, 0x6d6450, 0x1a1a16], 0.3, 6); chShake('n', x, z);\n"
rep(a, """    boom(x, z); { const f = puffA(x, 0.7, z, 0xffffff, 2.6, 17, 0.2, 0, 0, 0, 1); f.s.material.map = flashTex; f.peak = true; }   /* c1547: 착탄 — 자동차가 터질 때처럼 (섬광 · 불길 · 검은 연기 · 조각 · 흔들림) */
    for (let i = 0; i < 16; i++) { const a = i / 16 * Math.PI * 2 + rand(-0.2, 0.2), sp = rand(3, 6.5); puff(x, 0.5, z, i % 2 ? 0xff5a10 : 0xffb020, 1.4, rand(3.5, 5.5), rand(0.45, 0.7), Math.cos(a) * sp, rand(1.5, 3), Math.sin(a) * sp, 0.95, rand(0, 0.08)); }
    puff(x, 0.8, z, 0xfff0b0, 1.5, 6.5, 0.3, 0, 1.5, 0, 1); for (let i = 0; i < 7; i++) puff(x + rand(-0.8, 0.8), 1, z + rand(-0.8, 0.8), 0x2a2a2a, 1.2, rand(3, 4.5), rand(0.9, 1.4), rand(-0.6, 0.6), rand(2.5, 4.5), rand(-0.6, 0.6), 0.8, 0.12 + i * 0.03);
    chFire(x, z, 2.5, 1.2); dust(x, z, 16, 2.4); debris(x, z, 18, [0x3a3a32, 0x6d6450, 0x1a1a16, 0xff8a20], 0.4, 8); chSparks(x, z, 16, 0.7, 1.6);
    { const d = me ? Math.hypot(x - me.foot.x, z - me.foot.z) : 99; if (d <= 14) chShake('n', x, z); else if (d <= 26) chShake(0.3); }
""")

pathlib.Path('c1547_patch.py').write_text('C1547_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
