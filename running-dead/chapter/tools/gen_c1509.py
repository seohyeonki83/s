import pathlib
s = pathlib.Path('c1508.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))

# ── 1. 네잎클로버 — 팡 터지며 위로 확 솟구쳐(0.12초) · 더 크게 · 번쩍 → 잠깐 멈췄다가 → 샥 사라진다 (전: 천천히 커지며 3초 가까이)
rep("const f = puff(x, 1.1, z, 0xffffff, 0.5, 2.1 * 1.2, 2.4 * 1.2 /* c1506: 1.2배 · c837: 2배 */, 0, 0.65, 0, 1); f.s.material.map = chCloverTex; f.late = true; f.s.renderOrder = UI_ME + 60;",
    "const f = puff(x, 1.0, z, 0xffffff, 0.4, 0.4, 9, 0, 0, 0, 1); f.s.material.map = chCloverTex; f.late = true; f.clv = true; f.s.renderOrder = UI_ME + 60;   /* c1509: 움직임은 fx 쪽 f.clv */\n"
    "    { const w = puff(x, 2.6, z, 0xffffff, 0.8, 5.2, 0.24, 0, 0, 0, 1, 0.08); w.s.material.map = flashTex; w.peak = true; w.late = true; w.s.renderOrder = UI_ME + 59; }   /* c1509: 솟구친 클로버 자리에서 하얗게 번쩍 */")
rep("      if (f.t < 0) continue;\n      const u = Math.min(1, f.t / f.life), e = 1 - (1 - u) * (1 - u);",
    "      if (f.t < 0) continue;\n"
    "      if (f.clv) { const t = f.t; let sc, y, op = 1;   /* c1509: 네잎클로버 — 0.12초 만에 팡 솟구침 → 살짝 줄며 자리 잡고 → 0.4초 멈춤 → 0.14초 만에 샥 (위로 빠지며 작아지고 사라짐) */\n"
    "        if (t < 0.12) { const k = t / 0.12, e2 = 1 - (1 - k) * (1 - k); sc = 0.4 + 3.4 * e2; y = 1.0 + 1.8 * e2; }\n"
    "        else if (t < 0.22) { sc = 3.8 - 0.5 * (t - 0.12) / 0.1; y = 2.8; }\n"
    "        else if (t < 0.62) { sc = 3.3; y = 2.8 + 0.06 * Math.sin((t - 0.22) * 16); }\n"
    "        else { const k = Math.min(1, (t - 0.62) / 0.14); sc = 3.3 * (1 - 0.7 * k); y = 2.8 + 1.4 * k; op = 1 - k; }\n"
    "        f.s.scale.setScalar(sc); f.s.position.y = y; f.s.material.opacity = op; if (t >= 0.76) { scene.remove(f.s); f.s.material.dispose(); fx.splice(i, 1); } continue; }\n"
    "      const u = Math.min(1, f.t / f.life), e = 1 - (1 - u) * (1 - u);")

# ── 2. 행운 보상 — 전부 다른 것처럼 땅에 떨어져서 줍는다 (유전자 · 보석 · 특성 · 세팅은 1.3배 크게 · 강화제는 그대로)
rep("    else if (r === 2) chGemEat({ x, z });   // 보석 1 — 바로 위 보석 칸으로\n"
    "    else if (r === 3) { CH_SV.tpB = (CH_SV.tpB || 0) + 3; chSave(); chLuckFly(x, z, CH_TP_I(18), 3, '#d7b8ff'); }   // 특성 포인트 3\n"
    "    else { CH_SV.limB = (CH_SV.limB || 0) + 1; chSave(); chLuckFly(x, z, CH_SP_I(18), 1, '#4fe0c0'); }   // 한계 도전 세팅 포인트 1\n",
    "    else if (r === 2) chGemDrop(x, z, space, 1.3);   // 보석 1 (c1509: 땅에 떨어진다 · 1.3배)\n"
    "    else chLuckDrop(x, z, space, r === 3 ? 'tp' : 'sp');   // 특성 포인트 3 · 한계 도전 세팅 포인트 1 (c1509: 땅에 떨어지고, 주우면 위로 날아가 박힌다)\n")
rep("    if (r === 0) chGeneDrop(x, z, space, 5 + Math.floor(Math.random() * 6));   // 유전자 5~10 (그대로)",
    "    if (r === 0) chGeneDrop(x, z, space, 5 + Math.floor(Math.random() * 6), 1.3);   // 유전자 5~10 (c1509: 1.3배)")
rep("function chGeneDrop(x, z, space, nn) {", "function chGeneDrop(x, z, space, nn, sc = 1) {")
rep("p.s.renderOrder = UI - 1; p.s.scale.set(0.8, 0.8, 1); p.s.position.set(x, 0.7, z); scene.add(p.s);",
    "p.s.renderOrder = UI - 1; p.s.scale.set(0.8 * sc, 0.8 * sc, 1) /* c1509: 행운은 1.3배 */; p.s.position.set(x, 0.7, z); scene.add(p.s);")
rep("  function chGemDrop(x, z, space) {", "  function chGemDrop(x, z, space, sc = 1) {")
rep("p.s = new THREE.Sprite(new THREE.SpriteMaterial({ map: chGemTex(), transparent: true, depthTest: false, depthWrite: false })); p.s.renderOrder = UI - 1; p.s.scale.set(1.11, 1.11, 1);",
    "p.s = new THREE.Sprite(new THREE.SpriteMaterial({ map: chGemTex(), transparent: true, depthTest: false, depthWrite: false })); p.s.renderOrder = UI - 1; p.s.scale.set(1.11 * sc, 1.11 * sc, 1) /* c1509 */;")
# 특성 · 세팅 포인트 줍는 것
rep("  function chGemHud() {",
    "  let chLkTexC = {};   /* c1509: 행운 — 특성 포인트 · 세팅 포인트 그림 (아이콘과 같은 모양) */\n"
    "  const chLkTex = (k) => chLkTexC[k] || (chLkTexC[k] = chTexOf(96, 96, (g) => { g.scale(4, 4);\n"
    "    if (k === 'tp') { g.translate(0, 3); const P = new Path2D('M12 1.5c.9 5.2 2.3 6.6 7.5 7.5v.1c-5.2.9-6.6 2.3-7.5 7.5h-.1c-.9-5.2-2.3-6.6-7.5-7.5V9c5.2-.9 6.6-2.3 7.5-7.5z'); g.lineJoin = 'round'; g.lineWidth = 3; g.strokeStyle = '#2a1747'; g.stroke(P); g.fillStyle = '#c79bff'; g.fill(P); g.lineWidth = 1.1; g.strokeStyle = '#f1e3ff'; g.stroke(P); g.translate(0, -3); g.beginPath(); g.arc(12, 12, 2, 0, 7); g.fillStyle = 'rgba(255,255,255,.85)'; g.fill(); }\n"
    "    else { const P = new Path2D('M7.5 2.5h9a5 5 0 0 1 5 5v9a5 5 0 0 1-5 5h-9a5 5 0 0 1-5-5v-9a5 5 0 0 1 5-5z'); g.lineWidth = 3.4; g.strokeStyle = '#06201d'; g.stroke(P); g.fillStyle = '#0f3a35'; g.fill(P); g.lineWidth = 2; g.strokeStyle = '#4fe0c0'; g.stroke(P);\n"
    "      g.lineCap = 'round'; g.lineWidth = 1.8; g.beginPath(); for (const y of [8, 12, 16]) { g.moveTo(6.5, y); g.lineTo(17.5, y); } g.stroke(); g.fillStyle = '#d6fff4'; for (const [cx, cy] of [[10, 8], [14.5, 12], [9, 16]]) { g.beginPath(); g.arc(cx, cy, 2, 0, 7); g.fill(); } } }));\n"
    "  function chLuckDrop(x, z, space, k) {   /* c1509: 보석처럼 팡 튀어나와 땅에 떨어진다 (1.3배) — 주우면 chLuckEat */\n"
    "    const a = Math.random() * 6.283, r = rand(1.2, 2); let tx = x + Math.cos(a) * r, tz = z + Math.sin(a) * r;\n"
    "    if (spaceOf(tx, tz) !== (space || null) || blocked(x, z, tx, tz)) { tx = x + Math.cos(a) * 0.25; tz = z + Math.sin(a) * 0.25; }\n"
    "    const p = { kind: 'enh', ek: 'cash', lk: k, lt: chLkTex(k), x: tx, z: tz, x0: x, z0: z, space, t: -0.05 };\n"
    "    p.s = new THREE.Sprite(new THREE.SpriteMaterial({ map: p.lt, transparent: true, depthTest: false, depthWrite: false })); p.s.renderOrder = UI - 1; p.s.scale.set(1.11 * 1.3, 1.11 * 1.3, 1); p.s.position.set(x, 0.7, z); scene.add(p.s);\n"
    "    pickups.push(p);\n"
    "    for (let i = 0; i < 10; i++) { const b = i / 10 * Math.PI * 2; puff(x, 0.5, z, i % 2 ? (k === 'tp' ? 0xc79bff : 0x4fe0c0) : 0xffffff, 0.4, 1.2, 0.5, Math.cos(b) * 2.5, 0.7, Math.sin(b) * 2.5, 0.85); }\n"
    "  }\n"
    "  function chLuckEat(p) { if (chRunOver) return;   /* c1509: 주운 순간 저장 · 위 유전자 줄 옆으로 날아가 +N */\n"
    "    if (p.lk === 'tp') { CH_SV.tpB = (CH_SV.tpB || 0) + 3; chSave(); chLuckFly(p.x, p.z, CH_TP_I(18), 3, '#d7b8ff'); }\n"
    "    else { CH_SV.limB = (CH_SV.limB || 0) + 1; chSave(); chLuckFly(p.x, p.z, CH_SP_I(18), 1, '#4fe0c0'); } }\n"
    "  function chGemHud() {")
rep("chWhiteOf(p.gem ? chGemTex() : chEnhTex(p.ek))", "chWhiteOf(p.lt || (p.gem ? chGemTex() : chEnhTex(p.ek)))")
rep("else if (p.kind === 'enh') (p.gem ? chGemEat : chEnhEat)(p);", "else if (p.kind === 'enh') (p.lk ? chLuckEat : p.gem ? chGemEat : chEnhEat)(p);")

pathlib.Path('c1509_patch.py').write_text('C1509_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
