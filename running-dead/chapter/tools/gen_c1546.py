import pathlib
s = pathlib.Path('c1545.mjs').read_text()
LN = s.split('\n')
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))


# ── 1. 건잭 뒷모습 — 북쪽 (화면 위쪽) 에 있는 상대와 싸울 때는 등을 보인다. 앞모습에서 눈 띠 · 가슴 동력로 · 가슴판을 빼고, 어깨 뒤로 보이던 배기관이 달린 동력 배낭을 등짝에 붙였다. 돌 때는 옆으로 납작해졌다가 펴진다 ─────────────
a = "    const G = new THREE.Group(); G.scale.setScalar(K); G.position.y = -c.halfH; c.mesh.add(G);   // 원점 = 발\n"
rep(a, a + "    const T = new THREE.Group(); G.add(T); const F = [], Kb = [];   /* c1546: T = 도는 몸 (그림자는 그대로) · F = 앞모습에만 · Kb = 뒷모습에만 보이는 조각 */\n")
a = "    const foot = (sx) => { const g = new THREE.Group(); g.position.set(sx * 0.15, 0, 0); G.add(g);"
rep(a, a.replace("G.add(g);", "T.add(g);"))
a = "    G.add(B);\n    for (const sx of [-1, 1]) { P(B, R(0.07, 0.11), 0x23292f, sx * 0.185, 0.44); P(B, R(0.096, 0.028), 0x101318, sx * 0.185, 0.5); }   // 등 배기관 (짧고 굵게)\n"
rep(a, "    T.add(B); const Pf = (...q) => { const m = P(...q); F.push(m); return m; }, Pk = (...q) => { const m = P(...q); m.visible = false; Kb.push(m); return m; };\n    for (const sx of [-1, 1]) { Pf(B, R(0.07, 0.11), 0x23292f, sx * 0.185, 0.44); Pf(B, R(0.096, 0.028), 0x101318, sx * 0.185, 0.5); }   // 등 배기관 (짧고 굵게) — 앞에서는 어깨 뒤로 보인다\n")
a = "    for (let i = 0; i < 2; i++) P(B, R(0.14, 0.012), 0x14181c, 0, 0.147 + i * 0.019);   // 방열 틈\n"
rep(a, a.replace("P(B, R(0.14, 0.012)", "Pf(B, R(0.14, 0.012)"))
a = "    for (const sx of [-1, 1]) P(B, chTcPoly([[0.115, 0.198], [0.235, 0.198], [0.268, 0.262], [0.148, 0.262]].map(([x0, y0]) => [x0 * sx, y0])), 0x4a5562, 0, 0);   // 가슴 옆판\n"
rep(a, a.replace("for (const sx of [-1, 1]) P(B,", "for (const sx of [-1, 1]) Pf(B,"))
a = "    P(B, Ci(0.064, 24), 0x14181c, 0, 0.238); const core = P(B, Ci(0.047, 24), 0xff9a1f, 0, 0.238); P(B, Ci(0.023, 16), 0xffe6a8, 0, 0.238);   // 가슴 동력로\n"
rep(a, "    Pf(B, Ci(0.064, 24), 0x14181c, 0, 0.238); const core = Pf(B, Ci(0.047, 24), 0xff9a1f, 0, 0.238); Pf(B, Ci(0.023, 16), 0xffe6a8, 0, 0.238);   // 가슴 동력로\n")
a = "    P(B, R(0.18, 0.032), 0xffb020, 0, 0.408); P(B, R(0.055, 0.011), 0xfff0c0, -0.04, 0.414);   // 눈 띠\n"
rep(a, "    Pf(B, R(0.18, 0.032), 0xffb020, 0, 0.408); Pf(B, R(0.055, 0.011), 0xfff0c0, -0.04, 0.414);   // 눈 띠\n")
a = "    c.stick = aR; c.jk = { G, B, fL, fR, aL, aR, core, ph: Math.random() * 6,"
BACK = "\n".join([
    "    // c1546: 뒷모습 조각 — 등짝에 붙은 동력 배낭 (위 모서리에 배기관 둘) · 뒤통수. 어깨 · 팔 위에 그린다 (등이 가장 앞이다)",
    "    Pk(B, chTcPoly([[-0.168, 0.156], [0.168, 0.156], [0.236, 0.214], [0.236, 0.348], [-0.236, 0.348], [-0.236, 0.214]]), 0x14181c, 0, 0);   // 배낭 테두리",
    "    Pk(B, chTcPoly([[-0.154, 0.174], [0.154, 0.174], [0.218, 0.224], [0.218, 0.33], [-0.218, 0.33], [-0.218, 0.224]]), 0x434e5a, 0, 0);   // 배낭",
    "    Pk(B, R(0.436, 0.03), 0x65717e, 0, 0.315);   // 윗덮개",
    "    Pk(B, R(0.23, 0.074), 0x191d22, 0, 0.247); for (let i = 0; i < 3; i++) Pk(B, R(0.196, 0.011), 0x5f6c7a, 0, 0.226 + i * 0.021);   // 방열 살",
    "    for (const sx of [-1, 1]) { Pk(B, R(0.096, 0.024), 0x14181c, sx * 0.185, 0.342); Pk(B, R(0.07, 0.17), 0x2c343c, sx * 0.185, 0.422); Pk(B, R(0.016, 0.15), 0x4a5562, sx * 0.185 - 0.014, 0.422); Pk(B, R(0.096, 0.028), 0x101318, sx * 0.185, 0.5); }   // 배기관 (앞모습과 같은 자리)",
    "    Pk(B, chTcPoly([[-0.082, 0.386], [0.082, 0.386], [0.09, 0.412], [0.066, 0.434], [-0.066, 0.434], [-0.09, 0.412]]), 0x3d4752, 0, 0); Pk(B, R(0.012, 0.046), 0x14181c, 0, 0.41);   // 뒤통수 판 · 이음매",
    "",
])
rep(a, BACK + a.replace("c.jk = { G, B,", "c.jk = { G, B, T, F, Kb, bk: 0, tv: 0,"))
# 자세 — 북쪽 상대와 싸우는 동안 등을 보인다
a = "    J.core.scale.setScalar(1 + 0.08 * Math.sin(clock * 6));\n"
rep(a, "    { const cy = lg ? -b.lungeZ / (Math.hypot(b.lungeX, b.lungeZ) || 1) : foe ? -(foe.foot.z - b.foot.z) / (Math.hypot(foe.foot.x - b.foot.x, foe.foot.z - b.foot.z) || 1) : -1, want = cy > (J.tv > 0.5 ? 0.3 : 0.5) ? 1 : 0;   /* c1546: 뒷모습 — 상대가 북쪽 (위로 60도 안) 이면 등을 보인다 · 돌아올 때는 조금 더 내려와야 (왔다 갔다 하지 않게) */\n      if (J.tv !== want) { J.tv += Math.sign(want - J.tv) * Math.min(Math.abs(want - J.tv), dt * 7); const bk = J.tv > 0.5 ? 1 : 0; if (bk !== J.bk) { J.bk = bk; for (const m of J.F) m.visible = !bk; for (const m of J.Kb) m.visible = !!bk; } J.T.scale.x = Math.max(0.12, Math.abs(Math.cos(J.tv * Math.PI))); } }\n" + a)


# ── 2. 군수공장 첫 단계 출동 — 훈련병 1 → 2 ─────────────
a = "const F = k === 0 ? ['tr'] : k === 1 ? ['tr', 'robot'] : ['soldier', 'robot'];"
rep(a, "const F = k === 0 ? ['tr', 'tr'] /* c1546: 첫 단계 훈련병 2 (전 1) */ : k === 1 ? ['tr', 'robot'] : ['soldier', 'robot'];")


# ── 3. 건물 안 인원 절반 ─────────────
a = "const h = k / 2 * (B.x1 - B.x0) * (B.z1 - B.z0) / 28 /* c1545: 건물 넓이에 비례 (소 2 · 중 3 · 특대 8명쯤) */;"
rep(a, "const h = k / 4 /* c1546: 절반 (전 k / 2) */ * (B.x1 - B.x0) * (B.z1 - B.z0) / 28 /* c1545: 건물 넓이에 비례 · c1546: 소 1 · 중 1~2 · 특대 4명쯤 */;")

pathlib.Path('c1546_patch.py').write_text('C1546_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
