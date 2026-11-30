import pathlib
s = pathlib.Path('c671.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))
def line(anchor):                              # 그 글이 든 줄 전체 (한 줄뿐이어야 한다)
    assert s.count(anchor) == 1, (anchor[:90], s.count(anchor))
    i = s.index(anchor); a = s.rfind('\n', 0, i) + 1; b = s.find('\n', i); return s[a:b]
def sub(anchor, x, y, n=1):                    # 그 줄 안에서 x → y
    L = line(anchor); assert L.count(x) == n, (anchor[:60], x[:80], L.count(x)); rep(L, L.replace(x, y))

# ── c672-1: 저장 — 강화제 5종 보유량 ──
rep("    try { localStorage.removeItem('rd_genes'); } catch (e) {} return o; })();",
    "    o.enh = Object.assign({ awaken: 0, mutate: 0, taser: 0, cash: 0, bomb: 0 }, o.enh || {});   /* c672: 무기 강화제 보유량 */\n"
    "    try { localStorage.removeItem('rd_genes'); } catch (e) {} return o; })();")

# ── c672-2: 강화제 5종 — 정의 · 그림 (조각 · 박스 · 수송차가 같이 쓴다) ──
ENH = r'''  // ── c672: 무기 강화제 5종 — 각성 가루 · 변이 가루 · 배터리 · 현금 · 폭발 가루 ──
  //   판 안에서 줍는 재화 (유전자처럼 줍는 즉시 저장된다). 강화제 박스(건물 안)와 수송차(길)에서 흩어져 나오고, 나만 줍는다. 쓰는 곳 = 아웃게임 강화제 탭
  const CH_ENH_K = ['awaken', 'mutate', 'taser', 'cash', 'bomb'];
  const CH_ENH = {
    awaken: { nm: '각성 가루', wp: '각성 주사', col: '#ff8a1f', hi: '#ffc98a', hex: 0xff8a1f, box: ['#f08a24', '#b9600c', '#ffd9a8'], bits: [0xf08a24, 0xb9600c, 0xffffff, 0x3a3f47] },
    mutate: { nm: '변이 가루', wp: '변이 주사', col: '#a45cff', hi: '#d9bcff', hex: 0xa45cff, box: ['#9a5cf0', '#6a34b8', '#e2ccff'], bits: [0x9a5cf0, 0x6a34b8, 0xffffff, 0x3a3f47] },
    taser:  { nm: '배터리', wp: '테이저건', col: '#ffd21f', hi: '#fff3a8', hex: 0xffd21f, box: ['#f2c81e', '#b88f08', '#fff3b0'], bits: [0xf2c81e, 0xb88f08, 0x22252b, 0xffffff] },
    cash:   { nm: '현금', wp: '현금', col: '#4d535d', hi: '#9aa1ad', hex: 0x9aa1ad, box: ['#474c55', '#282b31', '#9aa1ad'], bits: [0x474c55, 0x282b31, 0x58c878, 0x9aa1ad] },
    bomb:   { nm: '폭발 가루', wp: '자폭 스위치', col: '#cfd3d8', hi: '#ffffff', hex: 0xcfd3d8, box: ['#c6cad0', '#8d939b', '#f4f5f7'], bits: [0xc6cad0, 0x8d939b, 0x2b2f36, 0xffb020] },
  };
  for (const k of CH_ENH_K) CH_BITS['eb_' + k] = CH_ENH[k].bits;
  function chEnhPic(g, k, cx, cy, u, cross) {   // 안쪽 그림 — (cx, cy) 가운데, 반 크기 u. cross = 약품 박스 · 구급차의 십자 (각성 · 변이)
    g.save(); g.lineCap = 'round'; g.lineJoin = 'round';
    const INK = '#12161c';
    if (cross && (k === 'awaken' || k === 'mutate')) {
      g.fillStyle = CH_ENH[k].col; g.fillRect(cx - u * 0.3, cy - u * 0.86, u * 0.6, u * 1.72); g.fillRect(cx - u * 0.86, cy - u * 0.3, u * 1.72, u * 0.6);
    } else if (k === 'awaken') {              // 위로 솟는 겹화살
      const chev = (y) => { g.beginPath(); g.moveTo(cx - u * 0.74, y + u * 0.36); g.lineTo(cx, y - u * 0.36); g.lineTo(cx + u * 0.74, y + u * 0.36); g.stroke(); };
      for (const [w, c] of [[u * 0.66, INK], [u * 0.34, '#ffffff']]) { g.lineWidth = w; g.strokeStyle = c; chev(cy - u * 0.4); chev(cy + u * 0.44); }
    } else if (k === 'mutate') {              // 세 갈래 돌기
      for (const [pad, c] of [[u * 0.16, INK], [0, '#ffffff']]) { g.fillStyle = c; for (let i = 0; i < 3; i++) { const a = -Math.PI / 2 + i * Math.PI * 2 / 3; g.beginPath(); g.arc(cx + Math.cos(a) * u * 0.5, cy + Math.sin(a) * u * 0.5, u * 0.36 + pad, 0, Math.PI * 2); g.fill(); } }
      g.fillStyle = INK; g.beginPath(); g.arc(cx, cy, u * 0.2, 0, Math.PI * 2); g.fill();
    } else if (k === 'taser') {               // 건전지 + 번개
      g.fillStyle = INK; g.fillRect(cx - u * 0.58, cy - u * 0.7, u * 1.16, u * 1.62); g.fillRect(cx - u * 0.26, cy - u * 0.98, u * 0.52, u * 0.34);
      g.fillStyle = '#ffffff'; g.fillRect(cx - u * 0.4, cy - u * 0.52, u * 0.8, u * 1.26);
      g.fillStyle = INK; g.beginPath(); for (const [i, [px, py]] of [[0.14, -0.42], [-0.26, 0.16], [-0.02, 0.16], [-0.14, 0.66], [0.26, 0.02], [0.02, 0.02]].entries()) g[i ? 'lineTo' : 'moveTo'](cx + px * u, cy + (py + 0.02) * u); g.closePath(); g.fill();
    } else if (k === 'cash') {                // 지폐
      g.fillStyle = INK; g.fillRect(cx - u * 0.98, cy - u * 0.62, u * 1.96, u * 1.24);
      g.fillStyle = '#58c878'; g.fillRect(cx - u * 0.82, cy - u * 0.46, u * 1.64, u * 0.92);
      g.fillStyle = '#d6f5df'; g.beginPath(); g.arc(cx, cy, u * 0.27, 0, Math.PI * 2); g.fill();
      g.fillStyle = '#2f8a4c'; for (const sx of [-1, 1]) { g.beginPath(); g.arc(cx + sx * u * 0.58, cy, u * 0.1, 0, Math.PI * 2); g.fill(); }
    } else {                                  // 폭발 — 뾰족한 별
      const star = (r0, r1, c) => { g.beginPath(); for (let i = 0; i < 16; i++) { const a = -Math.PI / 2 + i * Math.PI / 8, r = i % 2 ? r1 : r0; g[i ? 'lineTo' : 'moveTo'](cx + Math.cos(a) * r, cy + Math.sin(a) * r); } g.closePath(); g.fillStyle = c; g.fill(); };
      star(u * 1.0, u * 0.56, INK); star(u * 0.72, u * 0.4, '#ff7a1a'); star(u * 0.4, u * 0.2, '#ffe14a');
    }
    g.restore();
  }
  function chEnhDraw(g, k, S) {                // 강화제 한 알 — 육각 모양은 다섯 종류가 같고, 색과 안쪽 그림만 다르다
    const E = CH_ENH[k], c = S / 2, R = S * 0.47;
    const hex = (r) => { g.beginPath(); for (let i = 0; i < 6; i++) { const a = Math.PI / 6 + i * Math.PI / 3; g[i ? 'lineTo' : 'moveTo'](c + Math.cos(a) * r, c + Math.sin(a) * r); } g.closePath(); };
    g.lineJoin = 'round';
    hex(R); g.fillStyle = '#0b0e12'; g.fill();
    hex(R * 0.86); g.fillStyle = E.col; g.fill();
    g.save(); hex(R * 0.86); g.clip(); g.fillStyle = 'rgba(255, 255, 255, 0.26)'; g.fillRect(0, 0, S, c * 0.7); g.fillStyle = 'rgba(0, 0, 0, 0.2)'; g.fillRect(0, c * 1.44, S, S); g.restore();
    hex(R * 0.8); g.lineWidth = S * 0.028; g.strokeStyle = E.hi; g.stroke();
    chEnhPic(g, k, c, c, S * 0.235);
  }
  const chEbDraw = (k, big) => (g, w, h) => {  // 강화제 박스 — 뚜껑 달린 단단한 상자. 모양은 같고 색 · 가운데 표식만 다르다 (약품 박스 둘은 십자)
    const [c0, c1, c2] = CH_ENH[k].box, lid = big ? 34 : 26, top = big ? 12 : 10, by = top + lid - 4, bh = h - by - 8, cx = w / 2, cy = by + bh / 2 + 1, rb = big ? 46 : 33;
    chBx(g, 10, by, w - 20, bh, c0);                                            // 몸통
    chFl(g, 10, by + bh - (big ? 16 : 12), w - 20, big ? 16 : 12, 'rgba(0, 0, 0, 0.22)');   // 아래 그늘
    for (const x of [big ? 34 : 26, w - (big ? 34 : 26)]) { chFl(g, x - (big ? 9 : 7), by, big ? 18 : 14, bh, 'rgba(0, 0, 0, 0.3)'); chFl(g, x - (big ? 4 : 3), by + 4, big ? 8 : 6, bh - 8, 'rgba(255, 255, 255, 0.16)'); }   // 띠 둘
    chBx(g, 5, top, w - 10, lid, c1);                                           // 뚜껑
    chFl(g, 5, top, w - 10, big ? 8 : 6, c2);                                   // 뚜껑 윗면 빛
    for (const x of [big ? 34 : 26, w - (big ? 34 : 26)]) { chFl(g, x - (big ? 8 : 6), top + lid - (big ? 12 : 9), big ? 16 : 12, big ? 20 : 15, '#12161c'); chFl(g, x - (big ? 5 : 4), top + lid - (big ? 9 : 7), big ? 10 : 8, big ? 14 : 11, '#d9dde3'); }   // 걸쇠
    g.beginPath(); g.arc(cx, cy, rb, 0, Math.PI * 2); g.fillStyle = '#12161c'; g.fill();
    g.beginPath(); g.arc(cx, cy, rb - (big ? 7 : 5), 0, Math.PI * 2); g.fillStyle = '#f6f7f9'; g.fill();
    chEnhPic(g, k, cx, cy, (rb - (big ? 7 : 5)) * 0.74, true);
  };
'''
rep("  const CH_PROP = {\n", ENH + "  const CH_PROP = {\n")

# ── c672-3: 박스 사물 10종 (중 · 대 × 5종) — 체력 = 보물상자와 같다 (내 기본 공격 3.75대) ──
rep("  for (const P of Object.values(CH_PROP)) { P.geo = new THREE.PlaneGeometry(P.w, P.h); P.tex = chTexOf(P.px[0], P.px[1], P.draw); }",
    "  for (const k of CH_ENH_K) {                  // c672: 강화제 박스 — 중자리(1~2개) · 대자리(3~5개)\n"
    "    CH_PROP['ebM_' + k] = { r: 0.56, w: 1.25, h: 1.1, hits: 3.75, f: 1.2, bits: 'eb_' + k, px: [160, 140], draw: chEbDraw(k, false) };\n"
    "    CH_PROP['ebL_' + k] = { r: 0.8, w: 1.8, h: 1.55, hits: 3.75, f: 2, bits: 'eb_' + k, px: [230, 198], draw: chEbDraw(k, true) };\n"
    "  }\n"
    "  for (const P of Object.values(CH_PROP)) { P.geo = new THREE.PlaneGeometry(P.w, P.h); P.tex = chTexOf(P.px[0], P.px[1], P.draw); }")

# ── c672-4: 박스 놓기 — 계획 (건물별 개수 · 종류) → 사물 놓을 때 먼저 자리를 잡는다 (5분의 1 빼기에서 제외) ──
rep("    chFurnPlan = [];\n    for (const B of chFurnSpaces) chFurnOne(B);",
    "    chFurnPlan = []; chEbPlan();   /* c672 */\n    for (const B of chFurnSpaces) chFurnOne(B);\n    for (const B of buildings) if (B.bxPlan && B.bxPlan.length) chEbForce(B);   /* c672: 자리를 못 잡은 박스 */")
sub("const P = chFurnPlan, want = Math.round(P.length * (1 - 0.8 * 0.75))", "want = Math.round(P.length * (1 - 0.8 * 0.75))", "want = Math.round(P.filter((e) => !e.box).length * (1 - 0.8 * 0.75))")
sub("for (const i of idx) { if (cut >= want) break; const e = P[i]; if (e.cut) continue;", "const e = P[i]; if (e.cut) continue;", "const e = P[i]; if (e.cut || e.box) continue;   /* c672: 강화제 박스는 안 뺀다 */")
sub("for (const e of P) if (!e.cut) { if (e.slab) chAddSlab(e.type, e.x, e.z, e.h ? Math.PI / 2 : 0, e.S); else chAddProp(e.type, e.x, e.z).space = e.S; }",
    "else chAddProp(e.type, e.x, e.z).space = e.S; }", "else { const p = chAddProp(e.type, e.x, e.z); p.space = e.S; if (e.box) chEbInit(p, e); } }")
rep("    const N = (a, b) => a + Math.floor(Math.random() * (b - a + 1)), P = (p) => Math.random() < p;\n    if (S.parent) {",
    "    while (T.bxPlan && T.bxPlan.length) { const q = T.bxPlan[0], ty = (q.big ? 'ebL_' : 'ebM_') + q.k; if (!(wall('prop', ty, 1, 0.45) || scatter(ty, 1, 0.45) || wall('prop', ty, 1, 0.08) || scatter(ty, 1, 0.08))) { if (q.big && S.parent) { q.big = false; continue; }   /* 방에도 대자리가 안 들어가면 중자리로 */ break; } chFurnPlan[chFurnPlan.length - 1].box = q; T.bxPlan.shift(); }   /* c672: 강화제 박스 — 다른 사물보다 먼저 (홀에 못 놓으면 방에) */\n"
    "    const N = (a, b) => a + Math.floor(Math.random() * (b - a + 1)), P = (p) => Math.random() < p;\n    if (S.parent) {")
rep("  function chFurnPlace() {",
    "  // ── c672: 강화제 박스 ──\n"
    "  //   랜드마크(9종)마다 1~2개 · 창고 0~1개. 집 · 튜토리얼 · 군사기지 건물에는 없다. 중자리 85% (1~2개) · 대자리 15% (3~5개).\n"
    "  //   종류: 병원 · 헬스장 = 각성 또는 변이 (반반) · 군부대 = 폭발 가루 · 은행 = 현금 · 경찰서 = 배터리 · 소방서 = 배터리 또는 폭발 가루 (그 맵에서 모자란 쪽이 더 잘 나온다 —\n"
    "  //   배터리 확률 = 군부대 수 ÷ (군부대 + 경찰서)) · 편의점 · 마트 · 도서관 · 창고 = 그 맵에서 지금까지 가장 적게 깔린 종류부터 채운다.\n"
    "  //   박스는 건물 안 사물처럼 놓이고 밀리지만, 노리는 순위는 보물상자와 똑같다 (nearSafe). 부서지면 든 만큼 흩어진다\n"
    "  const CH_EB_LM = { hospital: () => (Math.random() < 0.5 ? 'awaken' : 'mutate'), gym: () => (Math.random() < 0.5 ? 'awaken' : 'mutate'), army: () => 'bomb', bank: () => 'cash', police: () => 'taser', fire: (p) => (Math.random() < p ? 'taser' : 'bomb'), conv: null, mart: null, library: null, store: null };\n"
    "  const CH_EB_BIG = 0.15, CH_EB_AVG = [1.5, 4];   // 대자리 확률 · 든 양의 기댓값 (중 · 대)\n"
    "  let chEbStat = { n: 0, put: 0, sup: {}, broke: 0 };\n"
    "  function chEbPlan() {\n"
    "    for (const B of buildings) { B.bxPlan = null; B.bxs = null; }\n"
    "    chEbStat = { n: 0, put: 0, sup: { awaken: 0, mutate: 0, taser: 0, cash: 0, bomb: 0 }, broke: 0 }; for (const k of CH_ENH_K) chRunEnh[k] = 0; if (chEnhEl) chEnhEl.innerHTML = '';\n"
    "    if (CH_TUT) return;\n"
    "    const Bs = buildings.filter((B) => !B.parent && CH_EB_LM[B.type] !== undefined), nA = Bs.filter((B) => B.type === 'army').length, nP = Bs.filter((B) => B.type === 'police').length, pBat = nA + nP ? nA / (nA + nP) : 0.5;\n"
    "    const sup = chEbStat.sup, free = [];\n"
    "    for (const B of Bs) { B.bxPlan = []; const f = CH_EB_LM[B.type], n = B.type === 'store' ? Math.floor(Math.random() * 2) : 1 + Math.floor(Math.random() * 2);\n"
    "      for (let i = 0; i < n; i++) { const q = { k: f ? f(pBat) : null, big: Math.random() < CH_EB_BIG }; B.bxPlan.push(q); chEbStat.n++; if (q.k) sup[q.k] += CH_EB_AVG[q.big ? 1 : 0]; else free.push(q); } }\n"
    "    for (let i = free.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [free[i], free[j]] = [free[j], free[i]]; }\n"
    "    for (const q of free) { let m = Infinity; for (const k of CH_ENH_K) m = Math.min(m, sup[k]); const pool = CH_ENH_K.filter((k) => sup[k] <= m + 1e-9); q.k = pool[Math.floor(Math.random() * pool.length)]; sup[q.k] += CH_EB_AVG[q.big ? 1 : 0]; }\n"
    "  }\n"
    "  function chEbForce(B) {                      // 자리를 못 잡은 박스 (좁은 건물) — 홀을 격자로 훑어 방 · 문 앞 · 금고 · 다른 박스에서 가장 떨어진 자리에 중자리로 놓고, 겹치는 보통 사물은 뺀다\n"
    "    while (B.bxPlan.length) { const q = B.bxPlan[0]; q.big = false; const ty = 'ebM_' + q.k, r = CH_PROP[ty].r; let best = null, bg = -Infinity;\n"
    "      for (let x = B.x0 + r + 0.3; x <= B.x1 - r - 0.3 + 1e-6; x += 0.3) for (let z = B.z0 + r + 0.3; z <= B.z1 - r - 0.3 + 1e-6; z += 0.3) {\n"
    "        let g = B.rooms ? chSafeGap(B, x, z, r) : 9;\n"
    "        if (B.safe && !B.safe.dead && !B.safe.room) g = Math.min(g, Math.hypot(x - B.safe.foot.x, z - B.safe.foot.z) - B.safe.r - r - 0.3);\n"
    "        for (const o of objs) if (o.type === 'door' && !o.off && (o.B === B || o.L.out === B)) g = Math.min(g, Math.hypot(x - o.L.cx, z - o.L.cz) - r - 1.3);\n"
    "        for (const D of B.doors || []) g = Math.min(g, Math.hypot(x - D.cx, z - D.cz) - r - 1.3);\n"
    "        for (const e of chFurnPlan) if (e.box && e.S === B) g = Math.min(g, Math.hypot(x - e.x, z - e.z) - r - CH_PROP[e.type].r - 0.2);\n"
    "        if (g > bg) { bg = g; best = [x, z]; } }\n"
    "      if (!best || bg < 0) break;\n"
    "      for (const e of chFurnPlan) if (!e.box && e.S === B && !e.cut) { const er = e.slab ? Math.max(CH_SLAB[e.type].L, CH_SLAB[e.type].W) / 2 : CH_PROP[e.type].r; if (Math.hypot(e.x - best[0], e.z - best[1]) < r + er + 0.1) { e.cut = true; for (const k of chFurnPlan) if (k.dep === e) k.cut = true; } }\n"
    "      chFurnPlan.push({ S: B, slab: false, type: ty, x: best[0], z: best[1], dep: null, box: q }); B.bxPlan.shift(); chEbStat.forced = (chEbStat.forced || 0) + 1; }\n"
    "  }\n"
    "  function chEbInit(p, e) { const T = e.S.parent || e.S; p.box = e.box; p.bxB = T; (T.bxs = T.bxs || []).push(p); chEbStat.put++; }\n"
    "  function chEbBreak(b) {                      // 박스가 부서졌다 → 든 만큼 흩어진다 (수송차보다 좁게)\n"
    "    const q = b.box, n = q.big ? 3 + Math.floor(Math.random() * 3) : 1 + Math.floor(Math.random() * 2), L = b.bxB && b.bxB.bxs, i = L ? L.indexOf(b) : -1; if (i >= 0) L.splice(i, 1);\n"
    "    chEbStat.broke++; chEnhDrop(q.k, n, b.foot.x, b.foot.z, b.space, 0.7, 1.5);\n"
    "  }\n"
    "  function chFurnPlace() {")

# ── c672-5: 박스 = 보물상자와 같은 순위 (nearSafe가 박스도 돌려준다) · 부서지면 강화제 ──
rep("      const b = S.safe;\n      if (!b || b.dead) continue;",
    "      for (let bi = -1, nb = S.bxs ? S.bxs.length : 0; bi < nb; bi++) { const b = bi < 0 ? S.safe : S.bxs[bi];   /* c672: 강화제 박스도 금고와 같은 순위 */\n      if (!b || b.dead) continue;")
sub("(b.space === z.space || chSafeReach(z, b))) return b;", "(b.space === z.space || chSafeReach(z, b))) return b;", "(b.space === z.space || chSafeReach(z, b))) { const nd = Math.hypot(b.foot.x - z.foot.x, b.foot.z - z.foot.z) - b.r; if (nd < nsD) { nsD = nd; nsB = b; } } }")
rep("  function nearSafe(z) {                      // 나랑 같은 공간, 인지거리 안의 안 부서진 금고\n",
    "  function nearSafe(z) {                      // 나랑 같은 공간, 인지거리 안의 안 부서진 금고\n    let nsB = null, nsD = Infinity;   /* c672: 금고 · 강화제 박스 중 겉면이 가장 가까운 것 */\n")
rep("    return null;\n  }\n  // ── 부술 수 있는 사물 (v239)", "    return nsB;\n  }\n  // ── 부술 수 있는 사물 (v239)")
rep("    if (b.prop) { const P = CH_PROP[b.prop]; if (b.prop === 'pump') boom(b.foot.x, b.foot.z);",
    "    if (b.prop) { const P = CH_PROP[b.prop]; if (b.box) chEbBreak(b);   /* c672 */ if (b.prop === 'pump') boom(b.foot.x, b.foot.z);")

# ── c672-6: 강화제 조각 — 흩어져 나오기 · 줍기 (즉시 저장) · 왼쪽 위 표시 · 결과창 ──
sub("if (p.kind === 'gene' && p.t < 0.45) {", "if (p.kind === 'gene' && p.t < 0.45) {", "if ((p.kind === 'gene' || p.kind === 'enh') && p.t < 0.45) {")
sub("p.s.position.set(p.x, 0, p.z).addScaledVector(UP, (p.kind === 'gene' ? 0.7 : 1.0) + Math.sin(p.t * 3) * 0.12);", "(p.kind === 'gene' ? 0.7 : 1.0)", "(p.kind === 'gene' || p.kind === 'enh' ? 0.7 : 1.0)")
rep("        scene.remove(p.s); p.s.material.map.dispose(); p.s.material.dispose();\n        pickups.splice(i, 1);",
    "        scene.remove(p.s); if (p.kind !== 'enh') p.s.material.map.dispose();   /* c672: 강화제 그림은 같이 쓴다 */ p.s.material.dispose();\n        pickups.splice(i, 1);")
rep("if (p.kind === 'heart') chHeartEat(); else if (p.kind === 'gene') chGeneEat(p); else pendingAward.push(p.kind);",
    "if (p.kind === 'heart') chHeartEat(); else if (p.kind === 'gene') chGeneEat(p); else if (p.kind === 'enh') chEnhEat(p);   /* c672 */ else pendingAward.push(p.kind);")
rep("    for (const p of pickups) {                                            // c20: 안 주운 아이템",
    "    for (const p of pickups) { if (p.kind === 'enh') { const ex = X(p.x), ey = Z(p.z); g.fillStyle = 'rgba(0, 0, 0, 0.85)'; g.beginPath(); g.arc(ex, ey, 3.1 * u, 0, Math.PI * 2); g.fill(); g.fillStyle = CH_ENH[p.ek].col; g.beginPath(); g.arc(ex, ey, 2.2 * u, 0, Math.PI * 2); g.fill(); continue; }   /* c672: 강화제 = 그 색 작은 점 */                                            // c20: 안 주운 아이템")
rep("    for (const p of pickups) {                 // v415: 안 주운 아이템은 미니맵에 늘 보인다",
    "    for (const p of pickups) { if (p.kind === 'enh') { const ex = X(p.x), ey = Z(p.z); mmCtx.fillStyle = 'rgba(0, 0, 0, 0.85)'; mmCtx.beginPath(); mmCtx.arc(ex, ey, 3.1 * mmDpr, 0, Math.PI * 2); mmCtx.fill(); mmCtx.fillStyle = CH_ENH[p.ek].col; mmCtx.beginPath(); mmCtx.arc(ex, ey, 2.2 * mmDpr, 0, Math.PI * 2); mmCtx.fill(); continue; }   /* c672 */                 // v415: 안 주운 아이템은 미니맵에 늘 보인다")
rep("    for (const p of pickups) marks.push([{ x0: p.x, x1: p.x, z0: p.z, z1: p.z }, null, '#ffd25a', 0.5, p]);",
    "    for (const p of pickups) if (p.kind !== 'enh') marks.push([{ x0: p.x, x1: p.x, z0: p.z, z1: p.z }, null, '#ffd25a', 0.5, p]);   /* c672: 강화제 조각은 가장자리 표시 없음 (미니맵 점만) */")
ENH2 = r'''  // ── c672: 강화제 조각 — 유전자처럼 뾰로롱 튀어나와 땅에 떨어진다. 나만 줍고, 줍는 즉시 저장된다 ──
  const chRunEnh = { awaken: 0, mutate: 0, taser: 0, cash: 0, bomb: 0 }, chEnhTexC = {}, chEnhUrl = {};
  let chEnhEl = null;
  const chEnhTex = (k) => chEnhTexC[k] || (chEnhTexC[k] = chTexOf(96, 96, (g) => chEnhDraw(g, k, 96)));
  const chEnhImg = (k, px) => { if (!chEnhUrl[k]) { const c = document.createElement('canvas'); c.width = c.height = 96; chEnhDraw(c.getContext('2d'), k, 96); chEnhUrl[k] = c.toDataURL(); } return `<img src="${chEnhUrl[k]}" width="${px}" height="${px}" style="display:block;flex:none">`; };
  function chEnhDrop(k, n, x, z, space, r0, r1) {   // n개가 사방으로 — r0~r1칸 (박스는 좁게 · 수송차는 넓게). 벽 · 다른 건물 · 강 너머로는 안 튄다
    const a0 = Math.random() * 6.283, E = CH_ENH[k];
    for (let i = 0; i < n; i++) {
      const a = a0 + i / n * 6.283 + rand(-0.35, 0.35), r = rand(r0, r1); let tx = x + Math.cos(a) * r, tz = z + Math.sin(a) * r;
      for (let t = 1; t <= 6 && (spaceOf(tx, tz) !== (space || null) || blocked(x, z, tx, tz) || (!space && chNearRiver(tx, tz, 0.3))); t++) { const q = t < 6 ? r * (1 - t / 6) : 0.2; tx = x + Math.cos(a) * q; tz = z + Math.sin(a) * q; }
      const p = { kind: 'enh', ek: k, x: tx, z: tz, x0: x, z0: z, space, t: -i * 0.05 };
      p.s = new THREE.Sprite(new THREE.SpriteMaterial({ map: chEnhTex(k), transparent: true, depthTest: false, depthWrite: false })); p.s.renderOrder = UI - 1; p.s.scale.set(0.74, 0.74, 1); p.s.position.set(x, 0.7, z); scene.add(p.s);
      pickups.push(p);
    }
    for (let i = 0; i < 10; i++) { const a = i / 10 * Math.PI * 2; puff(x, 0.5, z, i % 2 ? E.hex : 0xffffff, 0.4, 1.2, 0.5, Math.cos(a) * 2.5, 0.7, Math.sin(a) * 2.5, 0.85); }
  }
  function chEnhHud() {
    if (!chEnhEl) { chEnhEl = document.createElement('div'); chEnhEl.id = 'enh'; chEnhEl.style.cssText = 'position:absolute;left:max(16px, env(safe-area-inset-left, 0px));z-index:4;pointer-events:none;display:flex;align-items:center;gap:7px;font:800 11px/1 system-ui,sans-serif;color:#fff;text-shadow:0 1px 3px rgba(0,0,0,0.85)'; stage.appendChild(chEnhEl); }
    chEnhEl.style.top = 'calc(' + (chMisEl ? 88 : 52) + 'px + env(safe-area-inset-top, 0px))';
    chEnhEl.innerHTML = CH_ENH_K.filter((k) => chRunEnh[k]).map((k) => `<span data-k="${k}" style="display:flex;align-items:center;gap:2px">${chEnhImg(k, 15)}${chRunEnh[k]}</span>`).join('');
  }
  function chEnhEat(p) {
    if (chRunOver) return; const k = p.ek, E = CH_ENH[k];
    CH_SV.enh[k] = (CH_SV.enh[k] || 0) + 1; chRunEnh[k]++; chSave(); chEnhHud();
    { const el = chEnhEl.querySelector('[data-k="' + k + '"]'); if (el && el.animate) el.animate([{ transform: 'scale(1.7)' }, { transform: 'scale(1)' }], { duration: 260, easing: 'ease-out' }); }
    for (let i = 0; i < 6; i++) { const a = i / 6 * Math.PI * 2; puff(p.x, 0.7, p.z, i % 2 ? E.hex : 0xffffff, 0.3, 0.9, 0.4, Math.cos(a) * 1.4, 1.0, Math.sin(a) * 1.4, 0.8); }
  }
  const chEnhRow = () => { const ks = CH_ENH_K.filter((k) => chRunEnh[k]); return ks.length ? `<div style="display:flex;align-items:center;gap:10px;padding:7px 10px;border-radius:12px;background:#1a2029;margin-top:6px"><span style="width:26px;display:flex;justify-content:center">${chEnhImg(ks[0], 20)}</span><span style="flex:1;font:800 14px system-ui">무기 강화제</span><span style="display:flex;align-items:center;gap:8px;font:900 14px system-ui">${ks.map((k) => `<span style="display:flex;align-items:center;gap:2px">${chEnhImg(k, 16)}${chRunEnh[k]}</span>`).join('')}</span></div>` : ''; };   // 결과창 한 줄 — 이번 판에 주운 강화제
'''
rep("  // ── c108: 유전자 (재화) — 시민 한 명을 감염시킬 때마다 1개", ENH2 + "  // ── c108: 유전자 (재화) — 시민 한 명을 감염시킬 때마다 1개")
sub("row('🧟', '적 처치 · 감염', chRunGenes, false) + R.map(([ic, nm, g, nw]) => row(ic, nm, g, nw)).join('');", ".join('');", ".join('') + chEnhRow();   /* c672 */")

# ── c672-7: 수송차 5종 — 주황 십자 구급차(각성) · 보라 십자 구급차(변이) · 회색 수송차(폭발) · 검은 현금 수송차(현금) · 노란 수송차(배터리) ──
rep("    cash:    { name: '현금 수송차', kl: 1.3, kw: 1.3, hp: 1.3, mass: 1.4, col: [0x55615a] },",
    "    cash:    { name: '현금 수송차', kl: 1.3, kw: 1.3, hp: 1.3, mass: 1.4, col: [0x55615a] },\n"
    "    xawaken: { name: '각성 구급차', kl: 1.3, kw: 1.3, hp: 1.3, mass: 1.4, col: [0xf6f6f4] },   // c672: 강화제 수송차 5종 — 크기 · 체력 · 무게는 전부 밴(구급차)과 같다\n"
    "    xmutate: { name: '변이 구급차', kl: 1.3, kw: 1.3, hp: 1.3, mass: 1.4, col: [0xf6f6f4] },\n"
    "    xbomb:   { name: '폭발물 수송차', kl: 1.3, kw: 1.3, hp: 1.3, mass: 1.4, col: [0x8f959d] },\n"
    "    xcash:   { name: '현금 수송차', kl: 1.3, kw: 1.3, hp: 1.3, mass: 1.4, col: [0x24262b] },\n"
    "    xtaser:  { name: '배터리 수송차', kl: 1.3, kw: 1.3, hp: 1.3, mass: 1.4, col: [0xf0c020] },")
sub("if (type !== 'moto') rr(2, 4, 252, 120, type === 'truck' || type === 'fire' || type === 'cash' || type === 'parcel' ? 10 : 24, '#0c0c0e');",
    "type === 'cash' || type === 'parcel' ? 10 : 24", "type === 'cash' || type === 'parcel' || type === 'xbomb' || type === 'xcash' || type === 'xtaser' ? 10 : 24")
rep("    } else if (type === 'ambul') {\n",
    "    } else if (type === 'xawaken' || type === 'xmutate') {   // c672: 강화제 구급차 — 흰 몸통에 그 색 띠와 지붕 십자 (주황 = 각성 · 보라 = 변이)\n"
    "      const ac = CH_ENH[type.slice(1)].col;\n"
    "      rr(6, 8, 244, 112, 14, mix(col, 0)); g.fillStyle = ac; g.fillRect(10, 13, 174, 10); g.fillRect(10, 105, 174, 10);\n"
    "      rr(54, 30, 100, 68, 10, mix(col, -0.08)); g.fillStyle = ac; g.fillRect(76, 52, 56, 24); g.fillRect(92, 36, 24, 56);\n"
    "      rr(190, 18, 44, 92, 9, GL); rr(196, 26, 20, 76, 4, mix(col, -0.08)); g.fillStyle = ac; g.fillRect(176, 38, 9, 52); g.fillRect(22, 34, 9, 60); lamps(16, 92);\n"
    "    } else if (type === 'xbomb' || type === 'xcash' || type === 'xtaser') {   // c672: 강화제 수송차 — 각진 장갑 몸통 · 지붕 판 한가운데 그 종류 표식 (회색 = 폭발 · 검정 = 현금 · 노랑 = 배터리)\n"
    "      const k = type.slice(1), dk = k === 'cash';\n"
    "      rr(6, 8, 244, 112, 8, mix(col, 0)); g.fillStyle = mix(col, dk ? 0.3 : -0.34); g.fillRect(8, 14, 240, 6); g.fillRect(8, 108, 240, 6);\n"
    "      rr(20, 26, 156, 76, 6, mix(col, dk ? 0.16 : k === 'taser' ? 0.3 : 0.22));\n"
    "      if (k === 'bomb') { g.save(); g.beginPath(); g.rect(146, 26, 24, 76); g.clip(); g.fillStyle = '#f2c21a'; g.fillRect(146, 26, 24, 76); g.strokeStyle = '#17191d'; g.lineWidth = 8; for (let y = 10; y < 130; y += 20) { g.beginPath(); g.moveTo(140, y + 16); g.lineTo(176, y - 8); g.stroke(); } g.restore(); g.fillStyle = '#f2c21a'; g.fillRect(26, 26, 10, 76); }\n"
    "      else if (k === 'cash') { g.fillStyle = '#e8c33a'; g.fillRect(150, 26, 12, 76); g.fillRect(30, 26, 12, 76); }\n"
    "      else { g.fillStyle = '#17191d'; g.fillRect(150, 26, 12, 76); g.fillRect(30, 26, 12, 76); }\n"
    "      g.beginPath(); g.arc(96, 64, 31, 0, Math.PI * 2); g.fillStyle = '#12161c'; g.fill(); g.beginPath(); g.arc(96, 64, 26, 0, Math.PI * 2); g.fillStyle = '#f6f7f9'; g.fill(); chEnhPic(g, k, 96, 64, 19, true);\n"
    "      rr(196, 22, 36, 84, 6, GL); rr(202, 30, 12, 68, 3, mix(col, 0.1)); g.fillStyle = k === 'bomb' ? '#ff5a2a' : k === 'cash' ? '#e8c33a' : '#17191d'; g.fillRect(182, 54, 8, 20); lamps(16, 92);\n"
    "    } else if (type === 'ambul') {\n")
# 추첨 — 다섯 종류가 같은 확률 (섞은 주머니에서 하나씩)
L0 = line("const chLootRoll = () => { if (Math.random() >= CH_LOOT_P) return null;")
rep(L0, "  const chLootRoll = () => { if (Math.random() >= CH_LOOT_P) return null; if (!chLootBag.length) { for (const k of CH_ENH_K) chLootBag.push(k); for (let i = chLootBag.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [chLootBag[i], chLootBag[j]] = [chLootBag[j], chLootBag[i]]; } } return chLootBag[chLootBag.length - 1]; };   /* c672: 수송차 5종이 같은 확률 (다섯 대마다 한 종류씩 한 번) */\n"
    "  const CH_LOOT_WHO = { awaken: () => ['', ''], mutate: () => ['', ''], cash: () => ['police', Math.random() < 0.5 ? 'vig' : 'attacker'], taser: () => ['guard', 'guard'], bomb: () => ['soldier', 'attacker'] };   // c672: 탄 사람 — 구급차 = 구급대원 둘 · 현금 = 경찰 + 빨강/주황 · 배터리 = 노랑 둘 · 폭발 = 군인 + 주황")
sub("const type = loot || (F && F.type) || chCarPick(), car = chCivCar(type, x, z, Math.atan2(g.d1z, g.d1x))", "const type = loot || (F && F.type) || chCarPick()", "const type = (loot ? 'x' + loot : null) /* c672 */ || (F && F.type) || chCarPick()")
L1 = line("if (loot === 'cash') { who.length = 0; who.push('police', Math.random() < 0.5 ? 'vig' : 'attacker'); }")
rep(L1, "      if (loot) { who.length = 0; for (const w of CH_LOOT_WHO[loot]()) who.push(w); }   // c672: 수송차 5종의 탄 사람")
sub("chExact = car.loot === 'cash'; chNoW = true;", "chExact = car.loot === 'cash';", "chExact = !!car.loot;   /* c672: 수송차에서 내리는 사람은 말한 그대로 */")
L2 = line("const mine = CH_LOOT_CAR[car.loot].filter((k) => !chFull(k))")
L3 = line("if (pool.length) { car.lootGot = pool[Math.floor(Math.random() * pool.length)]; dropPickup(car.lootGot, car.x, car.z, null); }")
rep(L2 + "\n" + L3,
    "    const k = car.loot;                       // c672: 반은 그 종류 무기, 반은 그 종류 강화제 5~8개가 사방으로 넓게 (무기를 끝까지 올렸으면 강화제)\n"
    "    if (Math.random() < 0.5 && !chFull(k)) { car.lootGot = k; dropPickup(k, car.x, car.z, null); }\n"
    "    else { car.lootGot = 'enh'; car.lootN = 5 + Math.floor(Math.random() * 4); chEnhDrop(k, car.lootN, car.x, car.z, null, 1.6, 3.4); }")
pathlib.Path('c672_patch.py').write_text('C672_R = ' + repr(R) + '\n')
print(len(R))
