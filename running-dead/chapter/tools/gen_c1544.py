import pathlib
s = pathlib.Path('c1543.mjs').read_text()
LN = s.split('\n')
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
def line(prefix):                     # 그 글로 시작하는 줄 (하나뿐)
    m = [l for l in LN if l.startswith(prefix)]
    assert len(m) == 1, (len(m), prefix)
    return m[0]
def between(a, b):                    # a로 시작해 b로 끝나는 덩어리 (a는 하나뿐)
    assert s.count(a) == 1, (s.count(a), a[:90])
    i = s.index(a); j = s.index(b, i) + len(b)
    return s[i:j]

# ── 1. 공장 이동 — 시작 = 몸 두 칸 앞 · 끝 = 처음 끝에서 몸 한 칸 더 · 속도 = 처음의 1.2배 ──────────────────
rep(between("CH_TC_D0 = CH_TC_L - 1.9, CH_TC_D1 = 7.5", "/* c1543: 이동 속도 1.5배 (c1529: 절반) */,"),
    "CH_TC_D0 = CH_TC_L - 1.9 - 2 * CH_TC_FAC_S /* c1544: 시작 = 몸 두 칸 앞 (36.3) */, CH_TC_D1 = CH_TC_B - CH_TC_FAC_S / 2 - CH_TC_FAC_S /* c1544: 처음 끝 (큰 사각형 바깥선 16.2) 에서 몸 한 칸 더 (12.8) — 공장끼리 만나지 않는다 */, CH_TC_MOVE = (CH_TC_D0 - CH_TC_D1) / ((CH_TC_L - 1.9 - (CH_TC_B - CH_TC_FAC_S / 2)) / 360 * 1.2) /* c1544: 처음 속도의 1.2배 */,")

# ── 2. 지붕 터렛 — 자리 (몸통 뒤 끝 기준) · 크기를 받아 여러 개 (0단계 가운데 1 · 1~3단계 뒤 양옆 2) ─────────────────────────
rep("  function chTcRoofTur(M) {  ", "  function chTcRoofTur(M, lx, lz, sk) {  ")
rep("    const [x, z] = chTcW(M, CH_TC_RT_X, 0), nm = chNoMix, sv = chSfTag; chNoMix = true; chSfTag = 0;",
    "    const [x, z] = chTcW(M, lx - (M.hx - CH_TC_FAC_S / 2), lz), nm = chNoMix, sv = chSfTag; chNoMix = true; chSfTag = 0;")
rep("add(G2, CH_TC_RT_X, 0, M.g);", "add(G2, lx, lz, M.gR); G2.scale.setScalar(sk);")
rep("t.tcG = { gun }; }", "t.tcG = { gun, G2 }; }")
rep("t.shotT = -1; t.recoilT = -1; M.rt = t;", "t.shotT = -1; t.recoilT = -1; t.tcRx = lx /* 몸통 뒤 끝에 붙은 자리 (전 길이 기준) */; t.tcLx = lx - (M.hx - CH_TC_FAC_S / 2); t.tcLz = lz; M.rts.push(t); return t;")
rep(line("  function chTcRoofTick(M, dt, live) {") + "\n    const t = M.rt; if (!t) return; const [x, z] = chTcW(M, CH_TC_RT_X, 0);",
    "  function chTcRoofDel(M, t) { const i = M.rts.indexOf(t); if (i >= 0) M.rts.splice(i, 1); if (t.tcG.G2.parent) t.tcG.G2.parent.remove(t.tcG.G2); t.burstN = 0; scene.remove(t.mesh); if (t.tracer) { t.tracer.visible = false; scene.remove(t.tracer); } }   // c1544: 지붕 터렛 하나를 치운다\n"
    "  function chTcRoofTick(M, dt, live) { for (const t of M.rts.slice()) chTcRoofTick1(M, t, dt, live); }\n"
    + line("  function chTcRoofTick(M, dt, live) {").replace("chTcRoofTick(M, dt, live) {  ", "chTcRoofTick1(M, t, dt, live) {") + "\n    const [x, z] = chTcW(M, t.tcLx, t.tcLz);")

# ── 3. 저격 터렛 틀 — 4단계 뒤쪽 둘도 같이 쓴다 (나만 노린다 · 공격력 절반) ──────────────────────────────
rep("  function chTcPtTick(M, dt, live) {            // 지붕 보호 터렛\n    const P = M.pt, A = P.A, [ax, az] = chTcW(M, CH_TC_PT_X, 0); A.foot.set(ax, 0, az);",
    "  const chTcSnMe = (P) => { const A = P.A.foot; return me && isZombie(me) && me.hp > 0 && Math.hypot(me.foot.x - A.x, me.foot.z - A.z) <= CH_TC_SN_R && !fireBlocked(A.x, A.z, me.foot.x, me.foot.z) ? me : null; };   // c1544: 4단계 저격 터렛 — 나만\n"
    "  function chTcPtTick(M, dt, live, P = M.pt) {  // 지붕 보호 터렛 · c1544: 4단계 뒤쪽 저격 터렛 둘도 같은 틀 (P.me1 = 나만 노린다 · 공격력 절반 — 넉백 · 간격 · 레이저는 그대로)\n"
    "    const A = P.A, [ax, az] = chTcW(M, P.lx === undefined ? CH_TC_PT_X : P.lx, P.lz || 0), MZ = CH_TC_SN_MZ * M.sc * (P.ts || 1); A.foot.set(ax, 0, az);")
rep("    const z = live ? chTcSnPick(M) : null; P.lzZ = z;", "    const z = live ? (P.me1 ? chTcSnMe(P) : chTcSnPick(M)) : null; P.lzZ = z;")
rep("b.foot.x = ax + P.ux * (CH_TC_SN_MZ - RADIUS); b.foot.z = az + P.uz * (CH_TC_SN_MZ - RADIUS);",
    "b.foot.x = ax + P.ux * (MZ - RADIUS); b.foot.z = az + P.uz * (MZ - RADIUS); b.tcHalf = !!P.me1;")
rep("b.foot.x = fx; b.foot.z = fz; b.recoilT = -1; b.shotT = -1; b.shotAt = null; }", "b.foot.x = fx; b.foot.z = fz; b.recoilT = -1; b.shotT = -1; b.shotAt = null; b.tcHalf = false; }")
rep("    P.mz.set(ax + P.ux * CH_TC_SN_MZ, 0.1, az + P.uz * CH_TC_SN_MZ);", "    P.mz.set(ax + P.ux * MZ, 0.1, az + P.uz * MZ);")
rep("    const trK = c.tcU === 'tr' ? 0.7 : 1;", "    const trK = c.tcU === 'tr' ? 0.7 : c.tcHalf ? 0.5 /* c1544: 4단계 저격 터렛 = 저격 보호 터렛의 절반 */ : 1;")
rep("for (const M of chC.fac) { const P = M.pt, z = P && !M.dead && P.k === 'snipe' ? P.lzZ : null;",
    "for (const M of chC.fac) for (const P of [M.pt].concat(M.sn) /* c1544: 4단계 저격 터렛도 */) { const z = P && !M.dead && P.k === 'snipe' ? P.lzZ : null;")

# ── 4. 공장 본체 — 증원 단계마다 커지고 (0.7 → 1.2배) 바퀴 (2 → 4 → 6 → 8) 가 붙을 때마다 몸통이 길어진다 · 뒤쪽 배기관 · 터렛 · 장갑 ──────
mc = between("  function chTcMachine(i, pk) {", "    chTcRoofTur(M);   /* c1531: 지붕 뒤쪽 터렛 */\n    return M;\n  }\n")
ml = mc.split('\n')
assert len(ml) == 31 and ml[4].startswith("    const wh = [], WL = 1.45") and ml[24].startswith("    for (const sd of [-1, 1]) { const lx = H + 0.3,") and ml[26] == "    chNoMix = nm;", len(ml)
def sub(t, a, b):
    assert t.count(a) == 1, (t.count(a), a); return t.replace(a, b)
gun1 = sub(sub(ml[24], "    for (const sd of [-1, 1]) { const lx = H + 0.3,", "    M.mkGun = (sd) => { const lx = H + 0.3,"), "[tx, tz] = chTcW(M, lx, lz)", "[tx, tz] = chTcW(M, lx + (M.hx - H), lz)")   # c1544: 앞 기관포는 2단계에 붙는다 (몸통 앞 끝에)
gun2 = sub(sub(sub(ml[25], "M.tur.push(t); }", "M.tur.push(t); return t; };"), "add(G2, lx - 0.1, lz);", "add(G2, lx - 0.1, lz, gF);"), "t.tcLx = lx; t.tcLz = lz;", "t.tcFx = lx; t.tcLx = lx + (M.hx - H); t.tcLz = lz;")
NEW_M = r'''  const CH_TC_SC = [0.7, 0.825, 0.95, 1.075, 1.2] /* c1544: 증원 단계별 공장 크기 (전 크기 = 1) */, CH_TC_HX = [1.5, 1.7, 1.9, 2.1, 2.3] /* 단계별 몸통 길이의 절반 (공장 안 길이 · 전 1.7) — 바퀴가 한 쌍 붙을 때마다 길어진다 */, CH_TC_WX = [[], [0], [-1.25, 1.25], [-1.45, 0, 1.45], [-1.68, -0.56, 0.56, 1.68]] /* 단계별 바퀴 축 자리 — 처음엔 바퀴가 없다 · 한쪽 1 · 2 · 3 · 4개 (모두 0 → 2 → 4 → 6 → 8개) */, CH_TC_ROOF = [[0x5d4a36, 0x7a6247], [0x5a4c3c, 0x76644e], [0x545049, 0x6f6a5e], [0x4b4f52, 0x656b70], [0x3a3d42, 0x53585f]] /* 지붕 — 녹슨 철판에서 검은 강철로 */, CH_TC_GD_R = 1.05 /* 3단계 기관포 장갑 — 기관포를 감싼 둥근 판의 바깥 반지름 (공장 안 길이 · 맞는 크기도 이만큼) */, CH_TC_GD_A = 1.75 /* 감싸는 반각 (앞쪽 200도) */, CH_TC_UP_T = 3 /* 변신 연출 3초 */;
%%ML0%%
%%ML1%%
%%ML2%%
    let cur = g;   // c1544: 지금 그림을 붙이는 곳
%%ML3%%
    const gF = new THREE.Group(), gR = new THREE.Group(); g.add(gF); g.add(gR);   // c1544: 몸통 앞 끝 · 뒤 끝에 붙은 것 — 몸통이 길어지면 같이 밀려난다 (자리는 전 길이 1.7 기준으로 적는다)
    const st = [], X = (m, d) => { m.sxd = d; st.push(m); return m; };   // 몸통 길이만큼 늘어나는 판 (d = 판 길이 - 몸통 길이)
    const WT = 0.8, WL = 0.9 /* c1544: 바퀴 길이 1.45 → 0.9 (폭은 그대로) — 한쪽에 넷까지 들어간다 */, mkW = (par, px, sz) => { const w = new THREE.Group(); add(w, px, sz * (H + 0.44), par); add(F(WL + 0.1, WT + 0.1, 0x000000, -0.4522), 0, 0, w); add(F(WL, WT, 0x0d0f12, -0.452), 0, 0, w);
      const tr = [], n = Math.round(WL / 0.18); for (let j = 0; j < n; j++) tr.push(add(F(0.08, WT - 0.12, 0x41474e, -0.4518), 0, 0, w)); tr.h = WL / 2 - 0.095; tr.forEach((m, j) => { m.position.x = -tr.h + j * 0.18; m.visible = m.position.x < tr.h + 0.03; }); add(F(0.38, 0.28, 0xb8893a, -0.4516), 0, 0, w); add(D(0, 0.08, 10, 0x2a1d0a, -0.4514), 0, 0, w); w.tr = tr; w.sz = sz; return w; };   // 바퀴 — 두껍게 양옆으로 (굴러가면 홈이 흐른다)
    const wset = CH_TC_WX.map((Lx) => { const Gw = new THREE.Group(), sm = new THREE.Group(); g.add(Gw); g.add(sm); Gw.sm = sm; Gw.ws = [];
      for (const px of Lx) { add(F(0.42, S + 1.3, 0x2a2420, -0.4525), px, 0, Gw); for (const sz of [-1, 1]) Gw.ws.push(mkW(Gw, px, sz)); }
      for (let j = 1; j < Lx.length; j++) { const px = (Lx[j - 1] + Lx[j]) / 2; add(F(0.09, S - 0.04, 0x17130f, -0.4437), px, 0, sm); for (const sz of [-1, 1]) { add(F(0.3, 0.22, 0x17130f, -0.44365), px, sz * (H - 0.13), sm); add(F(0.24, 0.16, 0xb8893a, -0.4436), px, sz * (H - 0.13), sm); } }   // 몸통 마디 이음매 — 바퀴 한 쌍에 한 마디
      Gw.visible = sm.visible = false; return Gw; });   // c1544: 단계별 바퀴 벌 (0 · 2 · 4 · 6 · 8개) — 단계에 맞는 한 벌만 보인다
    X(add(F(S + 0.16, S + 0.16, 0x1a1d21, -0.448), 0, 0), 0.16); const roofA = X(add(F(S, S, 0x5d4a36, -0.446), 0, 0), 0), roofB = X(add(F(S - 0.44, S - 0.44, 0x7a6247, -0.444), 0, 0), -0.44); X(add(F(S - 0.44, 0.24, 0xb8893a, -0.442, 0.85), 0, 0), -0.44);   // 차대 · 녹슨 철판 지붕 · 가운데 황동 띠
    for (const sx of [-1, 1]) for (const sz of [-1, 1]) for (const t of [0.35, 0.75]) add(D(0, 0.06, 8, 0xd9b46a, -0.44), sx * H * 0.88, sz * H * t, sx > 0 ? gF : gR);   // 리벳
    cur = gF;
    const vent = []; for (const sz of [-1, 1]) for (let j = 0; j < 3; j++) { const px = 0.2 + j * 0.4 /* c1544: 뒤쪽 터렛 자리를 비운다 */, pz = sz * H * 0.62; add(F(0.4, 0.24, 0xff9a2a, -0.441, 0.25), px, pz); vent.push(add(F(0.28, 0.14, 0xff9a2a, -0.44, 1), px, pz)); }   // 양옆 주황 환기구 3칸씩
%%ML13%%
%%ML14%%
%%ML15%%
    cur = gR;
    const ex = [];   // c1544: 배기관 — 지붕 굴뚝 · 뒤로 튀어나온 큰 배기관 (lv = 이 단계부터 보인다)
    const mkStk = (px, pz, lv, r) => { const q = new THREE.Group(); add(q, px, pz); add(D(0, r, 18, 0x2a2420, -0.441), 0, 0, q); add(D(r * 0.78, r, 18, 0xb8893a, -0.44), 0, 0, q); add(D(0, r * 0.58, 14, 0x0d0b0a, -0.439), 0, 0, q); q.sp = [px, pz]; ex.push({ q, lv, stk: true }); };
    const mkPipe = (pz, lv, len) => { const q = new THREE.Group(), w = 0.44, L = len + 0.06; add(q, -H + 0.06, pz);   // 뒤로 길게 뻗은 배기관 — 굵은 강철관 · 황동 테 · 벌어진 끝 (끝은 달아올라 있다)
      add(F(L + 0.1, w + 0.1, 0x0b0c0e, -0.4496), -L / 2, 0, q); add(F(L, w, 0x59616b, -0.4495), -L / 2, 0, q); add(F(L, w * 0.3, 0x9ea9b5, -0.4494), -L / 2, 0, q);
      for (const px of [-0.24, -L * 0.62]) add(F(0.11, w + 0.1, 0xb8893a, -0.4493), px, 0, q);
      add(F(0.26, w + 0.24, 0x0b0c0e, -0.4492), -L + 0.06, 0, q); add(F(0.18, w + 0.16, 0x2e3238, -0.4491), -L + 0.06, 0, q); add(F(0.07, w + 0.16, 0xff8a1e, -0.449, 0.9), -L - 0.015, 0, q);
      q.sp = [-H - L - 0.05, pz]; ex.push({ q, lv, len }); };
    for (const sz of [-1, 1]) { mkStk(-1.3, sz * 1.12, 0, 0.3); mkStk(-1.3, sz * 0.52, 3, 0.25); mkPipe(sz * 0.24, 1, 0.75); mkPipe(sz * 0.72, 2, 0.9); mkPipe(sz * 1.2, 3, 1.05); mkPipe(sz * 1.68, 4, 1.2); }   // 굴뚝 2 (+2) · 배기관은 단계마다 한 쌍씩 바깥으로 · 갈수록 길게 (2 → 4 → 6 → 8개)
    add(D(0, 0.17, 16, 0x3a2f22, -0.441), -1.52, 0); add(D(0, 0.135, 16, 0xe9e1cf, -0.44), -1.52, 0); const ndl = new THREE.Group(); add(ndl, -1.52, 0); add(F(0.12, 0.035, 0xc62828, -0.439), 0.05, 0, ndl);   // 압력계 — 맨 뒤 가운데
    const hatch = new THREE.Group(); add(hatch, -0.88, 0); add(F(0.74, 0.94, 0x1a1d21, -0.4415), 0, 0, hatch); add(F(0.64, 0.84, 0x4a4036, -0.441), 0, 0, hatch); for (const q of [-0.36, 0.36]) { add(F(0.64, 0.1, 0xf2c230, -0.4405), 0, q, hatch); for (let j = 0; j < 3; j++) add(F(0.07, 0.1, 0x15171a, -0.44), -0.2 + j * 0.2, q, hatch); } add(F(0.64, 0.035, 0x15171a, -0.44), 0, 0, hatch); hatch.visible = false;   // c1544: 가운데 터렛이 들어간 자리의 덮개 (1단계부터)
    cur = g;
    const dk = [[], [], [], []], dkG = (j, par) => { const q = new THREE.Group(); par.add(q); q.visible = false; dk[j].push(q); return q; };   // c1544: 단계마다 덧붙는 장갑 (앞 · 뒤 · 가운데 조각)
    for (const sx of [-1, 1]) { const q = dkG(0, sx > 0 ? gF : gR); for (const sz of [-1, 1]) { add(F(0.52, 0.13, 0xb8893a, -0.4436), sx * (H - 0.36), sz * (H - 0.165), q); add(F(0.13, 0.52, 0xb8893a, -0.4436), sx * (H - 0.165), sz * (H - 0.36), q); add(D(0, 0.045, 8, 0x2a1d0a, -0.4434), sx * (H - 0.165), sz * (H - 0.165), q); } }   // 1단계 — 지붕 네 귀퉁이 황동 보강쇠
    { const q = dkG(1, gF); add(F(0.34, S + 0.56, 0x15171a, -0.4392), H + 0.12, 0, q); add(F(0.26, S + 0.48, 0x3b4148, -0.439), H + 0.12, 0, q); for (let j = 0; j < 9; j++) add(F(0.26, 0.2, j % 2 ? 0x15171a : 0xf2c230, -0.4388), H + 0.12, (j - 4) * 0.43, q); }   // 2단계 — 앞 범퍼 (기관포 받침 · 노랑 검정 경고 띠)
    { const q = dkG(2, g); for (const sz of [-1, 1]) { X(add(F(S - 0.7, 0.36, 0x15171a, -0.4433), 0, sz * (H - 0.26), q), -0.7); X(add(F(S - 0.78, 0.28, 0x59626c, -0.4432), 0, sz * (H - 0.26), q), -0.78); for (let j = 0; j < 7; j++) add(D(0, 0.04, 8, 0xcfd6dd, -0.4431), -1.5 + j * 0.5, sz * (H - 0.26), q); } }   // 3단계 — 지붕 양옆 강철 장갑판
    let red; { const q = dkG(3, g); for (const sz of [-1, 1]) X(add(F(S - 0.06, 0.1, 0xc62828, -0.4437), 0, sz * (H - 0.05), q), -0.06); red = X(add(F(S - 0.5, 0.13, 0xff3030, -0.4418, 0.9), 0, 0, q), -0.5);
      for (const sx of [-1, 1]) { const q2 = dkG(3, sx > 0 ? gF : gR); add(F(0.1, S - 0.06, 0xc62828, -0.4437), sx * (H - 0.05), 0, q2); for (const sz of [-1, 1]) add(D(0, 0.1, 12, 0xff3030, -0.4433), sx * (H - 0.165), sz * (H - 0.165), q2); } }   // 4단계 — 빨간 테두리 · 귀퉁이 경광등 · 가운데 띠가 붉게 달아오른다
%%ML16%%
%%ML17%%
%%ML18%%
%%ML19%%
%%ML20%%
%%ML21%%
%%ML22%%
%%ML23%%
%%GUN1%%
%%GUN2%%
    chNoMix = nm;
    chTcLvLook(M, 0);
    chTcRoofTur(M, -0.88, 0, 0.85);   /* c1544: 0단계 — 지붕 가운데 터렛 하나 (앞 기관포 없음) */
    return M;
  }
  function chTcLen(M, hx) {                     // c1544: 몸통 길이 (절반)를 hx로 — 판은 늘어나고, 앞 끝 · 뒤 끝에 붙은 것은 밀려난다
    const S = CH_TC_FAC_S, d = hx - S / 2; M.hx = hx;
    for (const m of M.st) m.scale.x = (2 * hx + m.sxd) / (S + m.sxd);
    M.gF.position.x = d; M.gR.position.x = -d; M.pt.lx = CH_TC_PT_X + d;
    for (const t of M.tur) t.tcLx = t.tcFx + d; for (const t of M.rts) t.tcLx = t.tcRx - d; for (const P of M.sn) P.lx = P.rx - d;
  }
  function chTcLvLook(M, k) {                   // c1544: 단계 k의 겉모습으로 굳힌다 — 크기 · 몸통 길이 · 바퀴 · 배기관 · 덧댄 장갑 · 지붕 색
    const H = CH_TC_FAC_S / 2, n = k, d = CH_TC_HX[k] - H;
    M.lv = k; M.sc = CH_TC_SC[k]; M.g.scale.setScalar(M.sc); M.g.position.set(M.x, 0.05, M.z); chTcLen(M, CH_TC_HX[k]); M.body.r = Math.min(H * 1.05, M.hx + 0.1) * M.sc;
    M.wset.forEach((Gw, j) => { Gw.visible = Gw.sm.visible = j === n; for (const w of Gw.ws) w.position.z = w.sz * (H + 0.44); });
    M.wh = M.wset[n].ws.map((w) => w.tr); M.wr = n ? CH_TC_WX[n][0] : 0.7 - CH_TC_HX[k] /* 바퀴가 없으면 몸통 뒤 끝이 끌린다 */; M.wz = n ? H + 0.44 : H * 0.85; M.hz = H + (n ? 0.9 : 0.1) /* 옆 폭의 절반 — 바퀴까지 (바퀴가 없으면 몸통만) */;
    for (const e of M.ex) { e.q.visible = k >= e.lv; e.q.scale.setScalar(1); }
    M.stk = M.ex.filter((e) => e.stk && k >= e.lv).map((e) => [e.q.sp[0] - d, e.q.sp[1]]); M.pp = M.ex.filter((e) => !e.stk && k >= e.lv).map((e) => [e.q.sp[0] - d, e.q.sp[1]]);
    M.dk.forEach((L, j) => { for (const q of L) { q.visible = k >= j + 1; q.scale.setScalar(1); } });
    M.hatch.visible = k >= 1; M.hatch.scale.setScalar(1);
    M.roof[0].material.color.setHex(CH_TC_ROOF[k][0]); M.roof[1].material.color.setHex(CH_TC_ROOF[k][1]);
  }
  function chTcGdPin(M) {                       // c1544: 기관포 장갑 — 기관포 자리에 붙박이 (안 밀린다 · 넉백 없음)
    for (const c of M.shr) { if (c.kind !== 'citizen' || !(c.hp > 0)) continue; const t = c.tcGd, [x, z] = chTcW(M, t.tcLx, t.tcLz); c.foot.x = c.px = x; c.foot.z = c.pz = z; c.pin = [x, z]; c.vel.set(0, 0); c.knockT = 0; c.r = CH_TC_GD_R * M.sc; }
  }
  function chTcGdOff(t) {                       // 장갑이 사라졌다 — 기관포가 다시 맞는 몸이 된다
    if (!t.tcOut) return; t.tcOut = false; t.tcGdBy = null;
    if (t.kind === 'citizen' && t.hp > 0 && !bodies.includes(t)) { bodies.push(t); t.space = null; t.pin = [t.foot.x, t.foot.z]; }
  }
  function chTcGdDie(c) {                       // 장갑이 터졌다 — 그림을 걷고 (조각이 튄다) 기관포를 내놓는다
    const G = c.tcGdG; c.tcGdG = null;
    if (G) { if (G.parent) G.parent.remove(G); G.traverse((m) => { if (m.isMesh) { m.geometry.dispose(); m.material.dispose(); } }); debris(c.foot.x, c.foot.z, 14, [0x86a9c6, 0xd8ecfb, 0x24323f, 0x0e151c], 0.4, 7); }
    if (c.tcGd) chTcGdOff(c.tcGd);
  }
  function chTcGdMk(M, t) {                     // c1544: 3단계 — 앞 기관포를 감싸는 납작한 장갑 (공장 지붕 그림과 같은 면에 누워 있다). 하는 일은 하나 — 이게 터져야 기관포가 맞는다 · 체력 = 방패 로봇의 2배 · 공격 없음
    const [x, z] = chTcW(M, t.tcLx, t.tcLz), c = addCitizen(x, z, square(x, z), 'robot');
    c.robot = true; chRobotAny = true; c.fixed = true; c.noLure = true; c.met = true; c.sleep = false; c.noMaster = true; c.master = null; c.evadeR = 0; c.tcGd = t; c.tcAn = M; c.pin = [x, z];
    if (c.aimGun) { c.mesh.remove(c.aimGun); c.aimGun = null; } if (c.tracer) c.tracer.visible = false; c.mesh.geometry = chREmpty; c.mesh.traverse((m) => { if (m !== c.mesh && m.isMesh) m.visible = false; }); c.r = CH_TC_GD_R * M.sc; c.halfH = 0.5;
    c.hp = c.maxHp = CH_HP_CAP * 3 * chObjK() * CH_TB_SH_HPK * 2; chTbBossBar(c); if (c.hpBar) { c.hpDisp = c.hp; c.hpBar.scale.x = barW(c, false); }
    const G = new THREE.Group(), R = CH_TC_GD_R - 0.19, A = CH_TC_GD_A, arc = (r0, r1, a, col, ro) => G.add(chTbFlat(new THREE.RingGeometry(r0, r1, 30, 1, -a, a * 2).rotateX(-Math.PI / 2), col, ro)), dot = (r, a, col, ro) => { const m = chTbFlat(new THREE.CircleGeometry(r, 10).rotateX(-Math.PI / 2), col, ro); m.position.set(Math.cos(a) * R, 0, Math.sin(a) * R); G.add(m); };
    arc(R - 0.19, R + 0.19, A + 0.03, 0x0e151c, -0.43595); arc(R - 0.13, R + 0.13, A, 0x86a9c6, -0.4359); arc(R + 0.06, R + 0.13, A, 0x5f7f9c, -0.43585); arc(R - 0.035, R + 0.035, A - 0.03, 0xd8ecfb, -0.4358);   // 방패 로봇 방패와 같은 생김새 (검은 테 · 강철빛 판 · 가운데 밝은 줄) — 눕혀서 기관포 앞 · 양옆을 두른다
    for (const a of [-1.05, -0.35, 0.35, 1.05]) { const m = chTbFlat(new THREE.PlaneGeometry(0.26, 0.035).rotateX(-Math.PI / 2), 0x0e151c, -0.43575); m.position.set(Math.cos(a) * R, 0, Math.sin(a) * R); m.rotation.y = -a; G.add(m); }   // 판 이음매
    for (const a of [-1.4, -0.7, 0, 0.7, 1.4]) dot(0.055, a, 0x24323f, -0.4357);   // 리벳
    for (const a of [-A, A]) { dot(0.13, a, 0x0e151c, -0.43565); dot(0.085, a, 0xb8893a, -0.4356); }   // 양 끝 — 공장에 물린 황동 고정쇠
    G.position.set(t.tcFx, 0, t.tcLz); M.gF.add(G); c.tcGdG = G;
    { const i = bodies.indexOf(t); if (i >= 0) bodies.splice(i, 1); for (const o of [t.hpBar, t.icon, t.gauge, t.mark]) if (o) o.visible = false; t.tcOut = true; t.tcGdBy = c; t.space = null; if (!(t.burstN > 0)) t.burstN = 0; if (!(t.atkT > 0)) t.atkT = rand(0.3, 1); if (t.shotT === undefined) t.shotT = -1; if (t.recoilT === undefined) t.recoilT = -1; }   // 싸인 기관포는 몸 목록 밖 — 맞지도 밀리지도 않는다 (사격은 그대로 · chTcTick)
    M.shr.push(c); return c;
  }
  function chTcSnMk(M, sd) {                    // c1544: 4단계 — 뒤쪽 지붕 터렛 자리에 저격 터렛 (공장 저격 보호 터렛과 같은 총 · 나만 노린다 · 공격력 절반)
    const P = chTcPtMake(M.gR, 'snipe', M.g.rotation.y); P.rx = -0.55; P.lz = sd * 0.98; P.lx = P.rx - (M.hx - CH_TC_FAC_S / 2); P.ts = 0.8; P.me1 = true; P.T.position.set(P.rx, 0, P.lz); P.T.scale.setScalar(P.ts);
    P.A = { foot: new THREE.Vector3() }; P.atk = sd > 0 ? HIT_EVERY * 2 : 0.5 /* 둘이 번갈아 쏜다 */; M.sn.push(P); return P;
  }
  function chTcLvGo(M, k) {                     // c1544: 단계 k로 — 새 부품을 미리 만들어 두고, step(u 0→1)이 변신을 그리고, end()가 굳힌다 (연출 없이 바꿀 땐 바로 end)
    const H = CH_TC_FAC_S / 2, s0 = CH_TC_SC[M.lv], s1 = CH_TC_SC[k], h0 = CH_TC_HX[M.lv], h1 = CH_TC_HX[k], W0 = M.wset[M.lv], W1 = M.wset[k], out = [], inn = [], nm = chNoMix;
    const sv = chSfTag; chNoMix = true; chSfTag = 0; M.sc = s1; chTcLen(M, h1);   // 새 부품은 다 커진 자리에 만든다
    try {
      if (k === 1 || k === 4) for (const t of M.rts) out.push({ g: t.tcG.G2, s: t.tcG.G2.scale.x, t });   // 들어갈 것 — 1단계: 가운데 터렛 · 4단계: 뒤 양옆 터렛
      if (k === 1) for (const sd of [-1, 1]) { const t = chTcRoofTur(M, -0.55, sd * 0.98, 0.85); inn.push({ g: t.tcG.G2, s: 0.85, at: [t.tcLx, t.tcLz] }); }
      if (k === 2) for (const sd of [-1, 1]) { const t = M.mkGun(sd); inn.push({ g: t.tcG.G2, s: 1, at: [t.tcLx, t.tcLz], slide: 1.1, px: t.tcG.G2.position.x }); }
      if (k === 3) for (const t of M.tur) { if (t.kind !== 'citizen' || !(t.hp > 0) || !bodies.includes(t)) continue; const c = chTcGdMk(M, t); inn.push({ g: c.tcGdG, s: 1, at: [t.tcLx, t.tcLz], spin: t.tcLz > 0 ? 2.4 : -2.4 }); }   // 살아 있는 기관포마다 장갑 하나
      if (k === 4) for (const sd of [-1, 1]) { const P = chTcSnMk(M, sd); inn.push({ g: P.T, s: P.ts, at: [P.lx, P.lz] }); }
    } finally { chNoMix = nm; chSfTag = sv; M.sc = s0; chTcLen(M, h0); }
    const d1 = h1 - H, pops = [];   // 튀어나올 것 — 배기관 → 덧댄 장갑 → 터렛 · 기관포 · 방패
    M.ex.filter((e) => e.lv === k).forEach((e, j) => pops.push({ u0: 0.66 + j * 0.04, g: e.q, s: 1, at: [e.q.sp[0] - d1, e.q.sp[1]], ex: true, pipe: !e.stk }));
    M.dk[k - 1].forEach((q) => pops.push({ u0: 0.74, g: q, s: 1, at: q.parent === M.gF ? [h1 - 0.3, 0] : q.parent === M.gR ? [0.3 - h1, 0] : [0, 0], dk: true }));
    inn.forEach((q, j) => pops.push(Object.assign(q, { u0: 0.8 + j * 0.07 })));
    for (const p of pops) { p.g.visible = true; p.g.scale.setScalar(0.001); }
    const fired = new Set(), once = (key, fn) => { if (!fired.has(key)) { fired.add(key); fn(); } };
    const back = (t) => { t = Math.max(0, Math.min(1, t)); const c = 2.6; return 1 + (c + 1) * Math.pow(t - 1, 3) + c * Math.pow(t - 1, 2); };   // 넘치게 튀어나왔다가 자리 잡는다
    const ring = chTbFlat(new THREE.RingGeometry(0.84, 1, 44).rotateX(-Math.PI / 2), 0xfff1c9, -0.43, 0); ring.visible = false; scene.add(ring);
    const steam = (n, v) => { for (const [px, pz] of M.stk) { const [wx, wz] = chTcW(M, px, pz); for (let i = 0; i < n; i++) puff(wx + rand(-0.08, 0.08), 0.9, wz, 0xf4f4f4, 0.45, rand(1.6, 2.4), rand(0.5, 0.9), rand(-0.5, 0.5), rand(2.4, 3.6) * v, rand(-0.5, 0.5), 0.75); } };
    const np = W1.ws.length >> 1; let smT = 0, spT = 0;
    return {
      back,
      step(u, dt) {
        const tt = performance.now() / 1000, amp = u < 0.44 ? Math.min(1, u / 0.16) : Math.max(0, 1 - (u - 0.44) / 0.08);   // 떨림 — 점점 세지다가 터지는 순간 뚝
        once('go', () => { chShake(0.3); steam(3, 1.2); });
        let sc = s0; if (u >= 0.44) sc = s0 * 0.84 + (s1 - s0 * 0.84) * back((u - 0.44) / 0.2); else if (u > 0.2) { const t = (u - 0.2) / 0.24; sc = s0 * (1 - 0.16 * t * t); }   // 움츠렸다가 쾅 하고 커진다
        M.sc = sc; M.g.scale.setScalar(sc); M.g.position.set(M.x + rand(-1, 1) * 0.08 * amp, 0.05, M.z + rand(-1, 1) * 0.08 * amp);
        chTcLen(M, u < 0.5 ? h0 : h0 + (h1 - h0) * back((u - 0.5) / 0.14));   // 몸통이 철컥 늘어난다
        { const bl = Math.sin(tt * 30) > 0; M.light[0].material.opacity = bl ? 1 : 0.15; M.light[1].material.opacity = bl ? 0.15 : 1; M.glow.material.opacity = 0.6 + 0.4 * Math.sin(tt * 40); M.ndl.rotation.y = 0.9 + 1.3 * Math.abs(Math.sin(tt * 23)); M.vent.forEach((m, j) => { m.material.opacity = 0.5 + 0.5 * Math.sin(tt * 35 + j); }); }
        if (u < 0.44) {   // 끓어오른다 — 김 · 불티 · 바퀴와 옛 터렛이 쏙 들어간다
          if ((smT -= dt) <= 0) { smT = 0.07; steam(1, 1 + u * 2); }
          if ((spT -= dt) <= 0) { spT = 0.14 - 0.2 * u; const a = Math.random() * Math.PI * 2, [wx, wz] = chTcW(M, Math.cos(a) * h0 * 1.2, Math.sin(a) * H * 1.2); chSparks(wx, wz, 4, 0.5, 0.7); }
          const t = Math.max(0, Math.min(1, (u - 0.2) / 0.2)); for (const w of W0.ws) w.position.z = w.sz * (H + 0.44 - 0.86 * t * t);
          for (const o of out) { const q = Math.max(0, Math.min(1, (u - 0.22) / 0.2)); o.g.scale.setScalar(Math.max(0.001, o.s * (1 - q * q))); o.g.rotation.y = q * q * 6; }
        } else {
          once('boom', () => {   // 쾅 — 섬광 · 충격파 · 볼트 조각 · 먼지 · 김
            for (const o of out) o.g.visible = false; W0.visible = false; W1.visible = true; for (const w of W1.ws) w.position.z = w.sz * (H - 0.42); if (k === 1) M.hatch.visible = true;
            M.roof[0].material.color.setHex(CH_TC_ROOF[k][0]); M.roof[1].material.color.setHex(CH_TC_ROOF[k][1]);
            puffA(M.x, 0.7, M.z, 0xfff3b0, 2.2, 14 * s1, 0.4, 0, 0, 0, 1); puffA(M.x, 0.7, M.z, 0xffffff, 1.2, 8 * s1, 0.22, 0, 0, 0, 1);
            for (let i = 0; i < 22; i++) { const a = i / 22 * Math.PI * 2, r = H * 1.25 * s1; puff(M.x + Math.cos(a) * r, 0.5, M.z + Math.sin(a) * r, 0xf2ead8, 0.7, rand(2.2, 3.4), rand(0.6, 1), Math.cos(a) * 5.5, 0.9, Math.sin(a) * 5.5, 0.8); }
            debris(M.x, M.z, 26, [0xb8893a, 0x5d4a36, 0x2a2f35, 0xd9b46a], 0.36, 9); dust(M.x, M.z, 18, 2.6); chSparks(M.x, M.z, 24, 0.7, 1.9); steam(5, 1.8); chShake(0.8);
          });
          { const t = (u - 0.44) / 0.17; ring.visible = t < 1; ring.position.set(M.x, 0.07, M.z); ring.scale.setScalar(H * s1 * (1.2 + 6 * t)); ring.material.opacity = 0.9 * Math.max(0, 1 - t); }
          if (u >= 0.5) once('len', () => { W0.sm.visible = false; W1.sm.visible = true;   // 새 마디가 밀려 나온다 — 앞뒤 끝에서 불티 · 먼지
            if (h1 > h0) { chShake(0.5); for (const sx of [-1, 1]) for (const sz of [-1, 0, 1]) { const [wx, wz] = chTcW(M, sx * h1, sz * H * 0.8); chSparks(wx, wz, 7, 0.6, 1.2); puff(wx, 0.4, wz, 0xd8cfbd, 0.5, rand(1.4, 2), 0.6, M.ux * sx * 2.4 + rand(-0.6, 0.6), 0.6, M.uz * sx * 2.4 + rand(-0.6, 0.6), 0.7); } } });
          W1.ws.forEach((w, j) => { const t = (u - 0.58 - (np - 1 - (j >> 1)) * 0.035) / 0.1; w.position.z = w.sz * (H - 0.42 + 0.86 * back(t)); if (t > 0) once(w, () => { const [wx, wz] = chTcW(M, w.position.x, w.sz * (H + 0.6)); for (let i = 0; i < 4; i++) puff(wx + rand(-0.3, 0.3), 0.2, wz + rand(-0.3, 0.3), 0xb9ad96, 0.4, 1.3, 0.6, rand(-1, 1), 0.5, rand(-1, 1), 0.6); if (!(j & 1)) chShake(0.24); }); });   // 새 바퀴가 앞에서부터 한 쌍씩 튀어나온다
          if (k === 1) M.hatch.scale.setScalar(Math.max(0.001, back((u - 0.46) / 0.1)));
          for (const p of pops) { const t = (u - p.u0) / 0.11; if (t <= 0) continue; p.g.scale.setScalar(Math.max(0.001, p.s * back(t))); if (p.slide) p.g.position.x = p.px - p.slide * (1 - Math.min(1, t * 1.4)); if (p.spin) p.g.rotation.y = p.spin * Math.pow(1 - Math.min(1, t), 2);   // 장갑은 빙글 돌며 물린다
            once(p, () => { const [wx, wz] = chTcW(M, p.at[0], p.at[1]); chSparks(wx, wz, p.dk ? 12 : 8, 0.6, p.dk ? 1.3 : 0.9); chShake(p.ex ? 0.2 : 0.32);
              if (p.pipe) { for (let i = 0; i < 4; i++) puff(wx, 0.5, wz, i < 2 ? 0xffa21e : 0x2e2e2e, 0.4, rand(1.3, 2.1), rand(0.35, 0.7), -M.ux * rand(2.5, 4.5) + rand(-0.5, 0.5), rand(0.4, 1.4), -M.uz * rand(2.5, 4.5) + rand(-0.5, 0.5), 0.8); }   // 배기관 — 불꽃 · 검은 연기를 뒤로 뿜으며 튀어나온다
              else for (let i = 0; i < (p.ex ? 5 : 3); i++) puff(wx + rand(-0.15, 0.15), 0.7, wz + rand(-0.15, 0.15), p.ex ? 0x2e2e2e : 0xf2ead8, 0.4, rand(1.2, 1.9), rand(0.4, 0.7), rand(-1.2, 1.2), rand(1, 2.4), rand(-1.2, 1.2), 0.7); }); }
          if (u > 0.95) once('fin', () => { steam(4, 1.5); chShake(0.25); for (const e of M.ex) if (!e.stk && e.lv <= k) { const [wx, wz] = chTcW(M, e.q.sp[0] - d1, e.q.sp[1]); for (let i = 0; i < 2; i++) puff(wx, 0.5, wz, 0x3a3a3a, 0.4, rand(1.2, 1.8), rand(0.5, 0.8), -M.ux * rand(1.5, 3), rand(0.5, 1.2), -M.uz * rand(1.5, 3), 0.7); } });   // 다 됐다 — 배기관이 한꺼번에 연기를 뿜는다
        }
      },
      end() {
        for (const o of out) chTcRoofDel(M, o.t); for (const p of pops) { p.g.scale.setScalar(p.s); if (p.slide) p.g.position.x = p.px; if (p.spin) p.g.rotation.y = 0; }
        scene.remove(ring); chTcLvLook(M, k);
      },
    };
  }
  let chTcUpOn = false, chTcUp = null;
  function chTcUpAim(U, d) {                    // 카메라 거리가 d일 때 그 공장이 화면 가운데에 오는 카메라 자리
    const a = chShA, d0 = camDist; chShA = 0; camDist = d; const [sx, sy] = viewCenter(), o = centerOn(U.ax, 0.3, U.az, sx, sy); chShA = a; camDist = d0; return o;
  }
  function chTcUpStart(k, held) {               // c1544: 증원 알람이 끝나면 — 게임을 멈춘 채 지도가 다 켜지고, 카메라가 나와 가장 가까운 공장으로 다가가서 (화면에 꽉 차게) 변신 (3초)을 보여 준 뒤 돌아온다 · 나머지 공장은 그 자리에서 바로 바뀐다
    const L = chC && !chRunOver ? chC.fac.filter((M) => !M.dead && M.lv < k) : [], set = (M) => { for (let j = M.lv + 1; j <= k; j++) chTcLvGo(M, j).end(); };
    const busy = held || acqOpen || lvOpen || !!menuOv || tutOpen || !me;   // 다른 창이 게임을 잡고 있으면 연출 없이 바꾸기만
    let M0 = null, bd = Infinity; if (!busy) for (const M of L) { const d = Math.hypot(M.x - me.foot.x, M.z - me.foot.z); if (d < bd) { bd = d; M0 = M; } }
    for (const M of L) if (M !== M0) set(M);
    if (!M0) { if (!busy) { paused = false; last = 0; } return; }
    for (let j = M0.lv + 1; j < k; j++) chTcLvGo(M0, j).end();
    chTcUpOn = true; paused = true; stopInput(); fog.visible = false;
    for (const b of bodies) if (b.shotT >= 0) b.shotT = -1; for (const M of chC.fac) for (const t of M.rts.concat(M.tur)) { t.shotT = -1; if (t.tracer) t.tracer.visible = false; }   // 멈춘 화면에 총알 선이 굳어 남지 않게
    const H = CH_TC_FAC_S / 2, h1 = CH_TC_HX[k], s1 = CH_TC_SC[k], pl = M0.ex.reduce((m, e) => (!e.stk && e.lv <= k ? Math.max(m, e.len) : m), 0);
    const rear = (h1 + (pl ? pl + 0.3 : 0.2)) * s1, front = (h1 + (k >= 3 ? 0.4 + CH_TC_GD_R : k >= 2 ? 1.25 : 0.2)) * s1, Ex = rear + front + 0.8, Ez = 2 * Math.max((H + 0.9) * s1, k >= 3 ? (1.41 + CH_TC_GD_R) * s1 : 0) + 0.8;   // 다 바뀐 공장이 차지하는 자리 (앞뒤 · 좌우)
    const hz = Math.abs(M0.ux) > 0.5, wX = hz ? Ex : Ez, wZ = hz ? Ez : Ex, now = performance.now(), sy = viewCenter()[1];
    const ppu = Math.min(stage.clientWidth * 0.94 / wX, sy * 2 * 0.9 / (wZ * SIN_P)), dz = Math.max(DIST * 0.24, Math.min(camDist, canvas.clientHeight / (2 * Math.tan(FOV * Math.PI / 360)) / ppu));   // 공장이 화면에 꽉 차는 카메라 거리
    const U = chTcUp = { M: M0, k, ph: 0, t0: now, last: now, tr: null, d0: camDist, dz, ax: M0.x + M0.ux * (front - rear) / 2, az: M0.z + M0.uz * (front - rear) / 2, fx: camOff.x, fz: camOff.y, T0: 0.5 + 0.35 * Math.min(1, bd / 20) };
    const o = chTcUpAim(U, dz); U.ox = o.x; U.oz = o.z;
  }
  function chTcUpStep(now) {                    // 멈춘 동안 — 카메라 · 변신 그림 · 연기 · 불티 · 조각만 움직인다
    const U = chTcUp; if (!U) { chTcUpOn = false; return; }
    const dt = Math.min(0.05, Math.max(0, (now - U.last) / 1000)), ez = (t) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2); U.last = now;
    if (U.ph === 0) { const t = Math.min(1, (now - U.t0) / 1000 / U.T0), e = ez(t); camDist = U.d0 + (U.dz - U.d0) * e; camOff.set(U.fx + (U.ox - U.fx) * e, U.fz + (U.oz - U.fz) * e);   // 다가간다
      if (t >= 1) { U.tr = chTcLvGo(U.M, U.k); U.ph = 1; U.t0 = now; } }
    else if (U.ph === 1) { const u = Math.min(1, (now - U.t0) / 1000 / CH_TC_UP_T); U.tr.step(u, dt);
      camDist = U.dz * (u < 0.44 ? 1 - 0.14 * ez(u / 0.44) : 0.86 + 0.14 * U.tr.back((u - 0.44) / 0.2)); { const o = chTcUpAim(U, camDist); camOff.set(o.x, o.z); }   // 끓는 동안 천천히 더 다가가다가, 터지는 순간 튕겨 물러난다
      if (u >= 1) { U.tr.end(); U.ph = 2; U.t0 = now; } }
    else if (U.ph === 2) { if (now - U.t0 > 500) { U.ph = 3; U.t0 = now; U.fx = camOff.x; U.fz = camOff.y; } }   // 다 바뀐 모습을 잠깐 보여 준다
    else { const t = Math.min(1, (now - U.t0) / 1000 / 0.6), e = ez(t); camDist = U.dz + (U.d0 - U.dz) * e; camOff.set(U.fx * (1 - e), U.fz * (1 - e));   // 돌아온다
      if (t >= 1) { camDist = U.d0; camOff.set(0, 0); chTcUpOn = false; chTcUp = null; fog.visible = true; if (!acqOpen && !lvOpen && !menuOv) { paused = false; last = 0; } } }
    if (U.ph >= 1) { stepFx(dt); stepChips(dt); }
    camVel.set(0, 0); place(); draw(0); renderer.render(scene, camera);
  }
'''
MLS = {'ML0': sub(ml[0], "앞(가운데 쪽) 출고 문", "앞(가운데 쪽) 출고 문 · c1544: 증원 단계마다 커지고 바퀴 (2 → 8개) · 배기관 · 터렛 · 장갑이 붙는다 (몸통도 길어진다)"),
       'ML1': ml[1], 'ML2': ml[2], 'ML3': sub(ml[3], "par = g) =>", "par = cur) =>"), 'ML13': ml[13], 'ML14': ml[14], 'ML15': ml[15], 'ML16': "    cur = g;\n" + ml[16],
       'ML17': sub(ml[17], "chTcPtMake(g, pk, ry)", "chTcPtMake(gF, pk, ry)"), 'ML18': ml[18], 'ML19': ml[19], 'ML20': ml[20], 'ML21': ml[21],
       'ML22': sub(ml[22], "vent, ndl, stk, wh, roll: 0,", "vent, ndl, stk: [], wh: [], roll: 0, sc: CH_TC_SC[0], hx: CH_TC_HX[0], lv: 0, rts: [], sn: [], pp: [], wr: 0, wset, ex, dk, hatch, red, roof: [roofA, roofB], gF, gR, st,"),
       'ML23': ml[23], 'GUN1': gun1, 'GUN2': gun2}
for k_, v_ in MLS.items():
    assert NEW_M.count('%%' + k_ + '%%') == 1, k_
    NEW_M = NEW_M.replace('%%' + k_ + '%%', v_)
assert '%%' not in NEW_M
rep(mc, NEW_M)

# 공장 안 자리 → 맵 자리 (공장 크기만큼 늘린다) · 크기를 안 곱하는 것 (콜라이더 상자 기준 자리)
rep("  const chTcW = (M, lx, lz) => { const c = Math.cos(M.g.rotation.y), s = Math.sin(M.g.rotation.y); return [M.x + lx * c + lz * s, M.z - lx * s + lz * c]; };",
    "  const chTcW = (M, lx, lz) => { const c = Math.cos(M.g.rotation.y), s = Math.sin(M.g.rotation.y), k = M.sc || 1 /* c1544: 공장 크기만큼 */; return [M.x + (lx * c + lz * s) * k, M.z + (-lx * s + lz * c) * k]; };\n"
    "  const chTcW0 = (M, lx, lz) => { const c = Math.cos(M.g.rotation.y), s = Math.sin(M.g.rotation.y); return [M.x + lx * c + lz * s, M.z - lx * s + lz * c]; };   // c1544: 크기를 안 곱한 자리 (이미 맵 길이로 잰 것)")
rep("if (CHAPTER && chC) chTcFacCol();   /* c1540:", "if (CHAPTER && chC) { chTcFacCol(); for (const M of chC.fac) if (!M.dead) chTcGdPin(M); /* c1544: 기관포 장갑은 제자리 */ }   /* c1540:")
# 기관포 장갑 — 싸인 기관포의 틱 · 인공지능 · 터질 때 · 테이저 · 적 소개
rep("      for (const t of M.tur) { const G3 = t.tcG, ok = t.kind === 'citizen' && t.hp > 0 && bodies.includes(t);",
    "      for (const t of M.tur) { if (t.tcOut) { const gd = t.tcGdBy; if (gd && gd.kind === 'citizen' && gd.hp > 0 && bodies.includes(gd)) { chTcRoofTick1(M, t, dt, live); continue; } chTcGdOff(t); } /* c1544: 장갑에 싸인 기관포 — 몸 목록 밖이라 안 맞는다 · 사격은 지붕 터렛과 같은 틱 */ const G3 = t.tcG, ok = t.kind === 'citizen' && t.hp > 0 && bodies.includes(t);")
rep("    if (CHAPTER && c.tbFac) c.stunT = 0;   /* c1429: 공장 = 사물 — 감전 없음 (전기 폭탄 등) */",
    "    if (CHAPTER && c.tcGd) { c.stunT = 0; c.vel.set(0, 0); return; }   /* c1544: 기관포 장갑 — 맞아 주기만 한다 (공격 · 이동 · 감전 없음) */\n"
    "    if (CHAPTER && c.tbFac) c.stunT = 0;   /* c1429: 공장 = 사물 — 감전 없음 (전기 폭탄 등) */")
rep("if (CHAPTER && c.shR) chTbShDie(c); if (CHAPTER && c.tbFac) chTbFacDie(c);   /* c1403 */",
    "if (CHAPTER && c.shR) chTbShDie(c); if (CHAPTER && c.tbFac) chTbFacDie(c);   /* c1403 */ if (CHAPTER && c.tcGd) chTcGdDie(c);   /* c1544: 기관포 장갑 */")
rep("    for (const t of M.tur.concat(M.shr)) chTcPartGone(t);",
    "    for (const t of M.tur) chTcGdOff(t);   /* c1544: 장갑에 싸여 있던 기관포도 같이 터진다 */\n    for (const t of M.tur.concat(M.shr)) chTcPartGone(t);")
rep("c.mad || c.shR || c.shP || c.turret || c.gtCar || !(c.drone || c.robot)) return false;", "c.mad || c.shR || c.shP || c.turret || c.gtCar || c.tcGd /* c1544: 기관포 장갑 */ || !(c.drone || c.robot)) return false;")
rep("if (c.kind !== 'citizen' || c.stunT > 0 || (CHAPTER && c.tbFac) /* c1429: 공장 = 사물 — 테이저 대상 아님 */) continue;",
    "if (c.kind !== 'citizen' || c.stunT > 0 || (CHAPTER && (c.tbFac || c.tcGd /* c1544: 기관포 장갑도 */)) /* c1429: 공장 = 사물 — 테이저 대상 아님 */) continue;")
rep("b.tcFac || b.tcTur /* c1534: 공장 기관포는 터렛 소개 안 띄움 */", "b.tcFac || b.tcTur /* c1534: 공장 기관포는 터렛 소개 안 띄움 */ || b.tcGd /* c1544 */")
# 공장이 터질 때
rep(between("    if (M.rt) { const t = M.rt; M.rt = null;", "/* c1531: 지붕 터렛도 같이 터진다 */"),
    "    for (const t of M.rts.slice()) { boom(t.foot.x, t.foot.z); debris(t.foot.x, t.foot.z, 8, [0x785c31, 0x2a2f35, 0x151515], 0.35, 6); chTcRoofDel(M, t); }   /* c1531: 지붕 터렛도 같이 터진다 */")
rep("    for (const m of [M.pt.tr, M.pt.tr2]) if (m) scene.remove(m); M.pt.tr = M.pt.tr2 = null; M.pt.lzZ = null; M.pt.shT = -1;",
    "    for (const P of [M.pt].concat(M.sn)) { for (const m of [P.tr, P.tr2]) if (m) scene.remove(m); P.tr = P.tr2 = null; P.lzZ = null; P.shT = -1; }")
# 콜라이더 · 맞는 거리 · 돌아가는 길 — 공장 크기 · 몸통 길이만큼
rep("    const HX = CH_TC_FAC_S / 2 + 0.1, HZ = CH_TC_FAC_S / 2 + 0.9; return Math.min(d,",
    "    const HX = (M.hx + 0.1) * M.sc, HZ = M.hz * M.sc /* c1544: 공장 크기 · 몸통 길이만큼 */; return Math.min(d,")
rep("    const HX = CH_TC_FAC_S / 2 + 0.1, HZ = CH_TC_FAC_S / 2 + 0.9;\n    for (const M of chC.fac) { if (M.dead) continue; const c = Math.cos(M.g.rotation.y), s = Math.sin(M.g.rotation.y);",
    "    for (const M of chC.fac) { if (M.dead) continue; const HX = (M.hx + 0.1) * M.sc, HZ = M.hz * M.sc /* c1544: 공장 크기 · 몸통 길이만큼 */, c = Math.cos(M.g.rotation.y), s = Math.sin(M.g.rotation.y);")
rep("    const r = (c.r || BODY) + 0.3, HB = CH_TC_FAC_S / 2 + 0.1, HF = CH_TC_FAC_S / 2 + 0.9, HZ = CH_TC_FAC_S / 2 + 0.9;",
    "    const r = (c.r || BODY) + 0.3;")
rep("    for (const M of chC.fac) { if (M.dead) continue; const co = Math.cos(M.g.rotation.y), si = Math.sin(M.g.rotation.y), L = (x, z) =>",
    "    for (const M of chC.fac) { if (M.dead) continue; const HB = (M.hx + 0.1) * M.sc, HF = (M.hx + 0.9) * M.sc, HZ = M.hz * M.sc /* c1544: 공장 크기 · 몸통 길이만큼 */, co = Math.cos(M.g.rotation.y), si = Math.sin(M.g.rotation.y), L = (x, z) =>")
rep("return chTcW(M, ax, s * (HZ + r)); }", "return chTcW0(M, ax, s * (HZ + r)); }")
rep("      return chTcW(M, bx > ax ? HF + r : -HB - r, Math.sign(az) * (HZ + r));", "      return chTcW0(M, bx > ax ? HF + r : -HB - r, Math.sign(az) * (HZ + r));")
# 출고 자리 · 문 앞 연출 — 몸통 앞 끝에서 잰다
rep("const [x0, z0] = chTcW(M, CH_TC_FAC_S / 2 + 1.9 /* c1527:", "const [x0, z0] = chTcW(M, M.hx /* c1544: 몸통 앞 끝 */ + 1.9 /* c1527:")
rep("const [bx, bz] = chTcW(M, CH_TC_FAC_S / 2 + 1.3,", "const [bx, bz] = chTcW(M, M.hx + 1.3,")
rep("    M.pop = 0.35; const [px, pz] = chTcW(M, CH_TC_FAC_S / 2 + 0.5, 0);", "    M.pop = 0.35; const [px, pz] = chTcW(M, M.hx + 0.5, 0);")
rep("[x, z] = chTcW(Q, CH_TC_FAC_S / 2 + 3.6, 0);", "[x, z] = chTcW(Q, Q.hx + 3.6, 0);")
# 매 틱 — 바퀴 홈 · 뒷바퀴 흙먼지 · 배기관 연기 · 저격 터렛 · 고정 방패
rep("for (const tr of M.wh) tr.forEach((m, j) => { m.position.x = -0.63 + j * 0.18 + M.roll; m.visible = m.position.x < 0.66; });",
    "for (const tr of M.wh) tr.forEach((m, j) => { m.position.x = -tr.h + j * 0.18 + M.roll; m.visible = m.position.x < tr.h + 0.03; });")
rep("const [wx, wz] = chTcW(M, -CH_TC_FAC_S / 2 * 0.55 - 0.8, sz * (CH_TC_FAC_S / 2 + 0.44)); puff(wx + rand(-0.1, 0.1), 0.15, wz + rand(-0.1, 0.1), 0xb9ad96, 0.3, 0.9, 0.7, -M.ux * 0.5, 0.25, -M.uz * 0.5, 0.35); } }",
    "const [wx, wz] = chTcW(M, M.wr - 0.7, sz * M.wz); puff(wx + rand(-0.1, 0.1), 0.15, wz + rand(-0.1, 0.1), 0xb9ad96, 0.3, 0.9, 0.7, -M.ux * 0.5, 0.25, -M.uz * 0.5, 0.35); }\n"
    "        if (M.pp.length) { const [px, pz] = M.pp[Math.floor(Math.random() * M.pp.length)], [wx, wz] = chTcW(M, px, pz); puff(wx, 0.5, wz, 0x4a4a4a, 0.3, 1.1, 0.7, -M.ux * 1.4 + rand(-0.2, 0.2), 0.5, -M.uz * 1.4 + rand(-0.2, 0.2), 0.45); } }   /* c1544: 달리는 동안 뒤쪽 배기관에서 검은 연기 */")
rep("      chTcPtTick(M, dt, live); chTcRoofTick(M, dt, live);   /* c1531: 지붕 터렛 */",
    "      chTcPtTick(M, dt, live); chTcRoofTick(M, dt, live);   /* c1531: 지붕 터렛 */\n"
    "      for (const P of M.sn) chTcPtTick(M, dt, live, P);   /* c1544: 4단계 저격 터렛 */\n"
    "      chTcGdPin(M);   /* c1544: 3단계 기관포 장갑 — 기관포 자리에 붙박이 */\n"
    "      if (M.lv >= 4) M.red.material.opacity = 0.55 + 0.45 * Math.sin(clock * 6 + M.i);")

# ── 5. 증원 연출 — 알람 → (멈춘 채) 지도 켜짐 · 카메라 이동 · 변신 → 돌아오기 ────────────────────────────
rep("(CHAPTER && (b.tcTur || b.tcFac || b.tcAn)) /* c1521 */", "(CHAPTER && (b.tcTur || b.tcFac || b.tcAn || chTcUpOn /* c1544: 증원 연출 동안은 지도가 다 켜진다 */)) /* c1521 */")
rep("  function chLitXZ(x, z) { if (!CHAPTER || typeof zCells === 'undefined' || !me) return true;",
    "  function chLitXZ(x, z) { if (!CHAPTER || typeof zCells === 'undefined' || !me || chTcUpOn /* c1544 */) return true;")
rep("  const chHoldExt = () => (mmBig && mmPaused) || !!document.getElementById('alp') || !!document.getElementById('misx');",
    "  const chHoldExt = () => (mmBig && mmPaused) || !!document.getElementById('alp') || !!document.getElementById('misx') || chTcUpOn /* c1544: 군수공장 증원 연출 */;")
rep("    else if (camAnim) stepCamAnim(now);       // 멈춘 채 카메라만 움직이는 연출 (v216)",
    "    else if (camAnim) stepCamAnim(now);       // 멈춘 채 카메라만 움직이는 연출 (v216)\n"
    "    else if (chTcUpOn) chTcUpStep(now);       // c1544: 군수공장 증원 — 변신 연출")
rep("    const bk = CHAPTER ? chBanner.shift() : null, boss = bk === 'boss',",
    "    const bk = CHAPTER ? chBanner.shift() : null, tcUp = typeof bk === 'string' && /^tc[1-4]$/.test(bk) ? +bk[2] : 0 /* c1544: 군수공장 증원 단계 — 알람 뒤에 변신 연출 */, boss = bk === 'boss',")
rep("setTimeout(() => { if (!el.dataset.wp && !acqOpen && !lvOpen && !menuOv) { paused = false; last = 0; } }, D);",
    "setTimeout(() => { if (!el.dataset.wp && !acqOpen && !lvOpen && !menuOv && !tcUp /* c1544: 멈춘 채로 변신 연출로 넘어간다 */) { paused = false; last = 0; } }, D);")
rep("for (const w of teamWait) if (w.hold) { w.hold = false; w.t += 2; } }, CHAPTER && !boss ?",
    "for (const w of teamWait) if (w.hold) { w.hold = false; w.t += 2; } if (tcUp) chTcUpStart(tcUp, !!el.dataset.wp); }, CHAPTER && !boss ?")

# ── 6. 건잭 — 키 3분의 1 낮춘 새 몸 (어깨 너비 그대로) · 팔은 때리는 상대 쪽으로 (360도) ───────────────────
rep("const CH_TC_JK_K = 3.6, CH_TC_JK_H = 0.78 /* 그림 키 (배율 전) */, CH_TC_JK_A = Math.PI - 0.16 /* 팔을 늘어뜨린 각 */;",
    "const CH_TC_JK_K = 3.6, CH_TC_JK_H = 0.52 /* 그림 키 (배율 전) · c1544: 3분의 1 낮춤 (전 0.78) — 어깨 너비는 그대로 */, CH_TC_JK_A = Math.PI - 0.36 /* 팔을 늘어뜨린 각 — 주먹이 땅에 닿는다 */;")
jk = between("    { const sh = P(G, Ci(1, 28), new THREE.MeshBasicMaterial({ color: 0x000000, transparent: true, opacity: 0.22,", "    return chTcSet(c, 'jack');\n  }\n")
NEW_JK = "\n".join([
    "    { const sh = P(G, Ci(1, 28), new THREE.MeshBasicMaterial({ color: 0x000000, transparent: true, opacity: 0.22, depthTest: false, depthWrite: false }), 0, 0.015); sh.scale.set(0.5, 0.085, 1); }   // 그림자",
    "    // c1544: 키를 3분의 1 낮춘 새 몸 — 다리는 짧고 몸통은 낮고 넓게 · 머리는 어깨 사이에 파묻히고 · 주먹은 땅에 닿는다 (고릴라처럼 웅크린 격투 로봇)",
    "    const foot = (sx) => { const g = new THREE.Group(); g.position.set(sx * 0.15, 0, 0); G.add(g);",
    "      P(g, R(0.12, 0.09), 0x2a3138, 0, 0.085); P(g, chTcPoly([[-0.11, 0], [0.11, 0], [0.092, 0.06], [-0.092, 0.06]]), 0x14181c, 0, 0); P(g, R(0.14, 0.018), 0x3d4752, 0, 0.047); return g; };",
    "    const fL = foot(-1), fR = foot(1);",
    "    G.add(B);",
    "    for (const sx of [-1, 1]) { P(B, R(0.07, 0.11), 0x23292f, sx * 0.185, 0.44); P(B, R(0.096, 0.028), 0x101318, sx * 0.185, 0.5); }   // 등 배기관 (짧고 굵게)",
    "    P(B, R(0.37, 0.07), 0x191d22, 0, 0.125);   // 골반",
    "    P(B, chTcPoly([[-0.235, 0.1], [0.235, 0.1], [0.345, 0.305], [0.275, 0.395], [-0.275, 0.395], [-0.345, 0.305]]), 0x14181c, 0, 0);   // 몸통 테두리",
    "    P(B, chTcPoly([[-0.21, 0.12], [0.21, 0.12], [0.315, 0.302], [0.258, 0.375], [-0.258, 0.375], [-0.315, 0.302]]), c.mesh.material, 0, 0);   // 몸통 (원래 재질 — 맞으면 깜빡인다)",
    "    P(B, chTcPoly([[-0.292, 0.3], [0.292, 0.3], [0.25, 0.364], [-0.25, 0.364]]), 0x74818f, 0, 0);   // 가슴 윗판",
    "    P(B, chTcPoly([[-0.185, 0.132], [0.185, 0.132], [0.208, 0.178], [-0.208, 0.178]]), 0x434e5a, 0, 0);   // 배 장갑",
    "    for (let i = 0; i < 2; i++) P(B, R(0.14, 0.012), 0x14181c, 0, 0.147 + i * 0.019);   // 방열 틈",
    "    for (const sx of [-1, 1]) P(B, chTcPoly([[0.115, 0.198], [0.235, 0.198], [0.268, 0.262], [0.148, 0.262]].map(([x0, y0]) => [x0 * sx, y0])), 0x4a5562, 0, 0);   // 가슴 옆판",
    "    P(B, Ci(0.064, 24), 0x14181c, 0, 0.238); const core = P(B, Ci(0.047, 24), 0xff9a1f, 0, 0.238); P(B, Ci(0.023, 16), 0xffe6a8, 0, 0.238);   // 가슴 동력로",
    "    P(B, chTcPoly([[-0.125, 0.355], [0.125, 0.355], [0.135, 0.415], [0.095, 0.46], [-0.095, 0.46], [-0.135, 0.415]]), 0x14181c, 0, 0);   // 머리 — 낮고 넓게 (어깨 사이에 파묻힌다)",
    "    P(B, chTcPoly([[-0.105, 0.37], [0.105, 0.37], [0.115, 0.412], [0.082, 0.443], [-0.082, 0.443], [-0.115, 0.412]]), 0x2c343c, 0, 0);",
    "    P(B, R(0.18, 0.032), 0xffb020, 0, 0.408); P(B, R(0.055, 0.011), 0xfff0c0, -0.04, 0.414);   // 눈 띠",
    "    const arm = (sx) => { const g = new THREE.Group(); g.position.set(sx * 0.28, 0.335, 0); g.rotation.z = -sx * CH_TC_JK_A; B.add(g);",
    "      P(g, R(0.08, 0.12), 0x1d2228, 0, 0.06); P(g, R(0.028, 0.12), 0x8793a0, 0, 0.06);   // 위팔 (피스톤)",
    "      P(g, chTcPoly([[-0.088, 0.09], [0.088, 0.09], [0.114, 0.215], [-0.114, 0.215]]), 0x14181c, 0, 0); P(g, chTcPoly([[-0.068, 0.104], [0.068, 0.104], [0.094, 0.204], [-0.094, 0.204]]), 0x5f6c7a, 0, 0);   // 아래팔",
    "      P(g, R(0.195, 0.03), 0xf2c21c, 0, 0.196); for (const k of [-1, 0, 1]) { const m = P(g, R(0.02, 0.04), 0x14181c, k * 0.062, 0.196); m.rotation.z = 0.6; }   // 손목 경고 띠",
    "      P(g, chRRect(0.118, 0.09, 0.03), 0x101318, 0, 0.268); P(g, chRRect(0.1, 0.073, 0.025), 0x97a3b1, 0, 0.268); P(g, R(0.19, 0.034), 0xcbd4de, 0, 0.312); for (const k of [-1, 0, 1]) P(g, R(0.012, 0.046), 0x4a5562, k * 0.05, 0.306);   // 주먹",
    "      return g; };",
    "    const aL = arm(-1), aR = arm(1);",
    "    for (const sx of [-1, 1]) { P(B, Ci(0.128, 24), 0x14181c, sx * 0.28, 0.345); P(B, Ci(0.106, 24), 0x3f4954, sx * 0.28, 0.345); P(B, R(0.15, 0.03), 0xf2c21c, sx * 0.28, 0.384); P(B, Ci(0.03, 12), 0xa7b2bf, sx * 0.28, 0.322); }   // 어깨",
    "    c.stick = aR; c.jk = { G, B, fL, fR, aL, aR, core, ph: Math.random() * 6, pf: 0, up: null, w: 0, sx: 1, lg: false, hit: false, aim: -Math.PI / 2, wd: -0.2, a0: 0, al: CH_TC_JK_A, ar: -CH_TC_JK_A };",
    "    return chTcSet(c, 'jack');",
    "  }",
]) + "\n"
rep(jk, NEW_JK)
ps = between("  function chTcJackPose(b, dt) {", "  }\n")
assert s[s.index(ps) + len(ps):].startswith("  function chTcShSplash("), s[s.index(ps) + len(ps):][:60]
pl = ps.split('\n')
assert pl[1].startswith("    const J = b.jk, sp =") and pl[2].startswith("    if (sp > 0.05) J.ph +=") and pl[3].startswith("    J.B.rotation.z =") and pl[4].startswith("    J.fL.position.y ="), pl[:5]
hit = between("if (!J.hit) { J.hit = true; const hx = b.foot.x + b.lungeX * (b.r + 0.4)", "0.5); } }")   # 주먹이 꽂히는 자리의 먼지 (그대로 쓴다)
NEW_PS = "\n".join([
    "  function chTcJackPose(b, dt) {                // 걸음 (좌우로 뒤뚱뒤뚱 · 발 번갈아 · 팔 흔들) · 주먹 — c1544: 상대가 어느 쪽에 있든 (360도) 그쪽 팔을 치켜들었다가 상대 쪽으로 내리꽂는다 (오른쪽 = 오른팔 · 왼쪽 = 왼팔 · 위쪽이면 팔이 위로 꺾인다)",
    pl[1], pl[2], pl[3], pl[4],
    "    const foe = b.state === 'fight' && b.locked && b.foe ? b.foe : null, lg = b.lungeT >= 0, rest = (sx) => -sx * A - s * 0.2;",
    "    const aimAt = (dx, dz) => { const l = Math.hypot(dx, dz) || 1, cx = dx / l, cy = -dz / l;   // 화면에서 본 쪽 (오른쪽 +x · 위 −z) — 팔 그림은 +y로 뻗어 있다",
    "      if (Math.abs(cx) > 0.2) J.sx = cx >= 0 ? 1 : -1;   // 거의 바로 위 · 아래면 쓰던 팔 그대로",
    "      let a = Math.atan2(-cx, cy); if (J.sx > 0 && a > 0.6) a -= Math.PI * 2; if (J.sx < 0 && a < -0.6) a += Math.PI * 2;   // 팔이 몸을 가로지르지 않는 쪽으로 돈다",
    "      J.aim = a; J.wd = a + J.sx * (cy > 0.35 ? -1 : 1) * 1.35; };   // 치켜드는 각 — 옆 · 아래를 칠 땐 위로, 위를 칠 땐 바깥 옆으로 뺐다가",
    "    let ext = 1;",
    "    if (lg) { const q = b.lungeT / LUNGE_IN;",
    "      if (!J.lg) { J.lg = true; J.hit = false; aimAt(b.lungeX, b.lungeZ); const r0 = rest(J.sx); J.a0 = r0 + (J.wd - r0) * Math.max(J.w, 0.6); }",
    "      let act = J.aim; if (q < 1) { act = J.aim + (J.a0 - J.aim) * (1 - q * q); ext = 1 + 0.25 * q * q; }   // 상대 쪽으로 내리꽂는다 — 닿는 순간 팔이 쭉 나온다",
    "      else { ext = 1 + 0.25 * Math.max(0, 1 - (b.lungeT - LUNGE_IN) / LUNGE_OUT); " + hit + " }",
    "      J.w = 0; if (J.sx > 0) J.ar = act; else J.al = act; }",
    "    else { J.lg = false; let w = 0; if (foe && b.atkT < 0.35) { w = chTcHwSm(1 - Math.max(0, b.atkT) / 0.35); aimAt(foe.foot.x - b.foot.x, foe.foot.z - b.foot.z); } J.w += (w - J.w) * Math.min(1, dt * 14); }",
    "    for (const sx of [-1, 1]) { const on = sx === J.sx, key = sx > 0 ? 'ar' : 'al', r0 = rest(sx); if (lg && on) continue; const tg = on ? r0 + (J.wd - r0) * J.w : r0; J[key] += (tg - J[key]) * Math.min(1, dt * (on ? 24 : 12)); }",
    "    J.aL.rotation.z = J.al; J.aR.rotation.z = J.ar; J.aL.scale.y = J.sx < 0 ? ext : 1; J.aR.scale.y = J.sx > 0 ? ext : 1;",
    "    { const up = lg ? (J.sx > 0 ? J.aR : J.aL) : null; if (J.up !== up) { if (J.up) J.up.traverse((m) => { if (m.isMesh) m.renderOrder = 0; }); if (up) up.traverse((m) => { if (m.isMesh) m.renderOrder = 5.5; }); J.up = up; } }   // 때리는 팔은 맞는 상대(나 = 5) 위에 그린다",
    "    J.core.scale.setScalar(1 + 0.08 * Math.sin(clock * 6));",
    "    if (sp > 0.3 && (J.pf -= dt) <= 0) { J.pf = rand(0.16, 0.3); if (onView(b.foot.x, b.foot.z, 2)) { const X = (Math.random() < 0.5 ? -1 : 1) * 0.185 * CH_TC_JK_K, Y = 0.52 * CH_TC_JK_K; puff(b.foot.x + X, UP.y * Y, b.foot.z + UP.z * Y, 0x8f959b, 0.18, 0.55, 0.6, rand(-0.2, 0.2), 0.9, 0, 0.4); } }   // 배기 연기",
    "  }",
]) + "\n"
rep(ps, NEW_PS)

pathlib.Path('c1544_patch.py').write_text('C1544_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
