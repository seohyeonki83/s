import pathlib, re
s = pathlib.Path('c1084.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b) if n == 1 else (a, b, n))
def line(anchor):
    assert s.count(anchor) == 1, (anchor[:90], s.count(anchor))
    i = s.index(anchor); a = s.rfind('\n', 0, i) + 1; b = s.find('\n', i); return s[a:b]
def subs(anchor, pairs):
    L = line(anchor); N = L
    for x, y in pairs:
        assert N.count(x) == 1, (anchor[:60], x[:80], N.count(x)); N = N.replace(x, y)
    rep(L, N)
def sub(anchor, x, y): subs(anchor, [(x, y)])

# ── c1085 ① 팀 Z 없앰 — 발동(보물상자 90%)도 같이. 남은 팀 Z 코드는 불리지 않는다 ──
rep("    if (CHAPTER) chTzTick(dt);   // c1067\n",
    "    // c1085: 팀 Z 없앰 — 보물상자 90% 발동도 같이 (chTzTick을 안 부른다)\n")

# ── c1085 ② 위험 지역 — 죽은 사람이 다시 나올 때마다 한 명당 배회 경찰(50%) 또는 진압 로봇(50%) 하나가 아무 단락에나 같이 나온다 ──
rep("  function chRespawnTick(dt) {\n",
    "  function chDangerUnit() {   // c1085: 아무 단락(넓이 비율 · 군사기지 빼고) 안 보이는 자리에 배회 경찰 50% · 진압 로봇 50% — 다시 채우기 목록엔 안 넣는다 (죽어도 다시 안 나오고, 짝 스폰을 또 부르지 않는다)\n"
    "    const Z = CH_MAP.zones, nz = CH_MAP.typeB ? CH_MAP.typeB.nz : -1, area = Z.map(([a, b, c, d], i) => i === nz ? 0 : (c - a) * (d - b)), tot = area.reduce((s, v) => s + v, 0);\n"
    "    let r = Math.random() * tot, zi = -1; do { zi++; r -= area[zi]; } while (r >= 0 && zi < Z.length - 1);\n"
    "    const p = chHiddenSpot(zi, 1.2); if (!p) return null;\n"
    "    const ex = chExact, nm = chNoMix; chExact = true; chNoMix = true;   // 말한 그대로 (색 낮추기 · 진압 로봇 섞기 없이 — 반반은 아래에서 정한다)\n"
    "    const c = chPut(p[0], p[1], chRoamArea(p[0], p[1]), 'police'); chExact = ex; chNoMix = nm;   // 배회 경찰과 같은 자리 둘레 돌기 (chPut이 post = area)\n"
    "    c.dz = true; if (Math.random() < 0.5) chMakeSg(c);\n"
    "    return c;\n"
    "  }\n"
    "  function chDanger(n) { if (!CHAPTER || CH_TUT) return; for (let i = 0; i < n; i++) chDangerUnit(); }   // c1085: 다시 나온 사람 수만큼\n"
    "  function chRespawnTick(dt) {\n")
sub("if (gSum && Math.random() * (miss + gSum) >= miss) {",
    "if (p) { chGang(G, p); P.t = CH_RE_ONE * G.types.length; }",
    "if (p) { const n0 = bodies.length; chGang(G, p); chDanger(bodies.length - n0); P.t = CH_RE_ONE * G.types.length; }   /* c1085 */")
sub("if (p) P.list.push(type === 'police' ? chCop(p) : chPut(p[0], p[1], chRoamArea(p[0], p[1]), type)); }",
    "if (p) P.list.push(type === 'police' ? chCop(p) : chPut(p[0], p[1], chRoamArea(p[0], p[1]), type)); }",
    "if (p) { P.list.push(type === 'police' ? chCop(p) : chPut(p[0], p[1], chRoamArea(p[0], p[1]), type)); chDanger(1); } }   /* c1085 */")
sub("chPop.gt[zi] = CH_RE_GANG; const p = chHiddenSpot(zi, 2.5); if (p) chGang(dead[Math.floor(Math.random() * dead.length)], p);",
    "if (p) chGang(dead[Math.floor(Math.random() * dead.length)], p);",
    "if (p) { const n0 = bodies.length; chGang(dead[Math.floor(Math.random() * dead.length)], p); chDanger(bodies.length - n0); }   /* c1085 */")

# ── c1085 ③ 맵 — 작은 단락 없음. 작은 단락이 있던 그룹 6개 중 3개는 '작은 단락 둘을 붙인 큰 단락' 한 칸, 3개는 그 자리를 비운다 ──
#    전체 넓이 그대로 (큰 30 + 작은 6 = 큰 33칸) · 경찰서(작은 단락 3)와 편의점 · 도서관(작은 단락 2)은 붙인 단락마다 하나씩 그대로 나온다
SRCL = "    const SRC = M.zones.map(([x0, z0, x1, z1], zi) => ({ zi, x0, z0, w: x1 - x0, h: z1 - z0, big: z1 - z0 > 60 }));\n"
rep(SRCL + "    for (let seed = seed0 >>> 0, tries = 0; ;",
    SRCL + "    SRC.push({ zi: -1, pair: true, w: SRC[2].w, h: SRC[2].h + SRC[3].h, big: true });   // c1085: 4 = 작은 단락 둘(2 · 3)을 붙인 큰 단락 (51 × 81.6 — 큰 단락과 같은 크기)\n"
    "    for (let seed = seed0 >>> 0, tries = 0; ;")
sub("const zones = [], groups = [], smallG = new Set(shuffle([0, 1, 2, 3, 4, 5, 6, 7, 8]).slice(0, 6));",
    "const zones = [], groups = [], smallG = new Set(shuffle([0, 1, 2, 3, 4, 5, 6, 7, 8]).slice(0, 6));",
    "const zones = [], groups = [], smallG = shuffle([0, 1, 2, 3, 4, 5, 6, 7, 8]).slice(0, 6), pairG = new Set(smallG.slice(0, 3)), holeG = new Set(smallG.slice(3));   /* c1085: 작은 단락 대신 — 붙인 단락 3 · 빈자리 3 */")
subs("const kinds = shuffle(smallG.has(g) ? [0, 1, ri(2), 2 + ri(2)] : [0, 1, 0, 1])", [
    ("smallG.has(g) ? [0, 1, ri(2), 2 + ri(2)] : [0, 1, 0, 1]", "pairG.has(g) ? [0, 1, ri(2), 4] : holeG.has(g) ? [0, 1, ri(2), -1] : [0, 1, 0, 1]"),
    ("zs = kinds.map((si, s) => { const k = ri(4)", "zs = kinds.map((si, s) => { if (si < 0) return null; const k = ri(4)"),
    ("r: s >> 1, c: s & 1, g }; });", "r: s >> 1, c: s & 1, g }; }).filter(Boolean);   /* c1085: -1 = 빈자리 */")])
subs("for (const G of groups) { const gcx = G.zs.reduce(", [
    ("0) / 8, gcz", "0) / (2 * G.zs.length), gcz"),
    ("0) / 8;", "0) / (2 * G.zs.length);   /* c1085: 단락이 3개인 그룹도 */")])
rep("      return chWorldBuild(M, SRC, zones, cross, seed, rnd);\n",
    "      for (const z of zones) if (SRC[z.si].pair) {   // c1085: 붙인 단락 — 세로로 긴 칸이면 위아래, 가로로 긴 칸이면 옆으로 두 조각. 조각마다 돌리기 · 뒤집기 따로, 둘째 조각은 대로가 첫째와 한 줄로 이어지게 뒤집는다\n"
    "        const v = z.k % 2 === 0, ord = ri(2) ? [2, 3] : [3, 2]; let ref = null;\n"
    "        z.parts = ord.map((si, i) => { const S = SRC[si], Av = M.ave[S.zi] && M.ave[S.zi].V, k = (v ? 0 : 1) + 2 * ri(2); let f = ri(2);\n"
    "          const at = (ff) => { let u = Av.c - S.x0, w = (Av.a + Av.b) / 2 - S.z0, W = S.w, H = S.h; if (ff) u = W - u; for (let n = 0; n < k; n++) { const t = u; u = H - w; w = t; const q = W; W = H; H = q; } return v ? u : w; };\n"
    "          if (Av) { if (ref === null) ref = at(f); else if (Math.abs(at(1 - f) - ref) < Math.abs(at(f) - ref)) f = 1 - f; }\n"
    "          const W = k % 2 ? S.h : S.w, H = k % 2 ? S.w : S.h, x0 = v ? z.x0 : z.x0 + i * W, z0 = v ? z.z0 + i * H : z.z0;\n"
    "          return { si, k, f, x0, z0, x1: x0 + W, z1: z0 + H }; });\n"
    "      }\n"
    "      return chWorldBuild(M, SRC, zones, cross, seed, rnd);\n")
# chWorldBuild — 단락 하나를 조각(parts)마다 옮겨 놓는다 (보통 단락은 조각 하나 = 자기 자신)
a = s.index("      const S = SRC[Z.si], k = Z.k, f = Z.f;\n")
b = s.index("    });\n", s.index("      for (const F of M.fuel) if (F.zone === Z.si)"))
blk = s[a:b]
nb = blk
def cut(x, y):
    global nb
    assert nb.count(x) == 1, (x[:80], nb.count(x)); nb = nb.replace(x, y)
cut("      out.zones.push([Z.x0, Z.z0, Z.x1, Z.z1]); if (Z.g === 4) out.startZ.push(zi);\n", "")
cut("return [Z.x0 + u, Z.z0 + v]; };", "return [P.x0 + u, P.z0 + v]; };")
cut("{ const N = M.net[Z.si]; out.net.push({ nodes: N.nodes.map(([x, z]) => pt(x, z)), edges: N.edges }); }",
    "{ const N = M.net[P.si], o = NN.nodes.length; for (const [x, z] of N.nodes) NN.nodes.push(pt(x, z)); for (const e of N.edges) NN.edges.push([e[0] + o, e[1] + o].concat(e.slice(2))); }   // c1085: 조각마다 이어 붙인다")
cut("{ const A = M.ave[Z.si], o = { V: null, H: null };", "{ const A = M.ave[P.si], o = AO.V || AO.H ? { V: null, H: null } : AO;   // c1085: 둘째 조각 대로는 more로")
cut("        out.ave.push(o); }", "        if (o !== AO) (AO.more = AO.more || []).push(o); }")
cut("      const S = SRC[Z.si], k = Z.k, f = Z.f;\n",
    "      out.zones.push([Z.x0, Z.z0, Z.x1, Z.z1]); if (Z.g === 4) out.startZ.push(zi);\n"
    "      const NN = { nodes: [], edges: [] }, AO = { V: null, H: null };   // c1085: 교통망 · 대로 — 조각들을 모아 단락 하나로\n"
    "      for (const P of Z.parts || [Z]) {\n"
    "      const S = SRC[P.si], k = P.k, f = P.f;\n")
nb = nb.replace('Z.si', 'P.si')
nb += ("      }\n"
       "      if (Z.parts) {   // c1085: 두 조각 사이 = 맞붙은 순환도로 두 줄 (넓은 길) — 건너편과 한 줄로 이어지는 길(바깥 순환도로 · 대로)은 차가 건너가게 잇고, 칸 나누기(chBlockOf)에 두 줄을 더한다\n"
       "        const [A, B] = Z.parts, v = Math.abs(A.x0 - B.x0) < 1e-6, bd = v ? A.z1 : A.x1, ax = v ? 1 : 0, nA = M.net[A.si].nodes.length, Nd = NN.nodes;\n"
       "        for (let i = 0; i < nA; i++) { if (Math.abs(Nd[i][ax] - (bd - RH)) > 0.01) continue;\n"
       "          for (let j = nA; j < Nd.length; j++) { if (Math.abs(Nd[j][ax] - (bd + RH)) > 0.01 || Math.abs(Nd[j][1 - ax] - Nd[i][1 - ax]) > 0.5) continue;\n"
       "            const e = NN.edges.find((q) => (q[0] === i || q[1] === i) && Math.abs(Nd[q[0] === i ? q[1] : q[0]][1 - ax] - Nd[i][1 - ax]) < 0.01);\n"
       "            NN.edges.push([i, j, e ? e[2] : RH, e ? e[3] : RH / 2]); } }\n"
       "        AO.ring = [bd - RH, bd + RH].map((c) => ({ d: v ? 'H' : 'V', c, hw: RH }));\n"
       "      }\n"
       "      out.net.push(NN); out.ave.push(AO);\n")
rep(blk, nb)
sub("{ const A = CH_MAP.ave[zi]; if (A.V) V.push({ c: A.V.c, hw: A.V.hw }); if (A.H) H.push({ c: A.H.c, hw: A.H.hw }); }",
    "{ const A = CH_MAP.ave[zi]; if (A.V) V.push({ c: A.V.c, hw: A.V.hw }); if (A.H) H.push({ c: A.H.c, hw: A.H.hw }); }",
    "{ const A0 = CH_MAP.ave[zi]; for (const A of [A0].concat(A0.more || [])) { if (A.V) V.push({ c: A.V.c, hw: A.V.hw }); if (A.H) H.push({ c: A.H.c, hw: A.H.hw }); } for (const R of A0.ring || []) (R.d === 'V' ? V : H).push({ c: R.c, hw: R.hw }); }   /* c1085: 붙인 단락 — 둘째 조각 대로 · 가운데 순환도로 두 줄 */")
rep("for (const A of CH_MAP.ave) { const r = CH_MAP.ring / 2 + 1.25;",
    "for (const A of CH_MAP.ave.flatMap((q) => [q].concat(q.more || []))) { const r = CH_MAP.ring / 2 + 1.25;", 2)   # c1085: 둘째 조각 대로에도 횡단보도 · 정지선 · 맨홀

# ── c1085 ④ 판 도중 나가기 — 에너지 반환 (판 시작 5): 수상함 전 4 · 수상함 3 · 경계(특수부대 출동) 2 · 보스 등장 1 · 보스를 잡으면 0 ──
rep("  function togglePause() {\n",
    "  function chQuitEn() {   // c1085: 지금 나가면 돌려받는 에너지 — Type B(거점)는 경계 2 · 기지에 들어가면 1 · 기지를 함락하면 0\n"
    "    if (!CH_RUN || chRunOver || chSf.won) return 0;\n"
    "    if (CH_TYPEB ? chB && chB.entered : chSf.bossOut) return CH_TYPEB || chBossAlive() ? 1 : 0;\n"
    "    const lv = chALv(); return lv >= 2 || chSf.on ? 2 : lv >= 1 ? 3 : 4;\n"
    "  }\n"
    "  function togglePause() {\n")
rep("      const q = document.createElement('button'); q.type = 'button'; q.textContent = '나가기';\n"
    "      q.style.cssText = 'margin-top:28px;",
    "      if (CH_RUN) { const n = chQuitEn(), t = document.createElement('div'); t.className = 'qen';   // c1085: 나가기 버튼 위 — 지금 나가면 돌려받는 에너지\n"
    "        t.innerHTML = n ? `종료 시 에너지 ${CH_EN_I(17)}<b style=\"font-weight:900;color:#ffd34d\">${n}개</b> 반환` : '종료 시 에너지 반환 없음';\n"
    "        t.style.cssText = 'margin-top:26px;display:flex;align-items:center;gap:5px;font:800 15px system-ui,sans-serif;color:#eef2f6;text-shadow:0 1px 6px rgba(0,0,0,.85)'; ov.appendChild(t); }\n"
    "      const q = document.createElement('button'); q.type = 'button'; q.textContent = '나가기';\n"
    "      q.style.cssText = 'margin-top:' + (CH_RUN ? 12 : 28) + 'px;")
rep("q.addEventListener('click', (e) => { e.stopPropagation(); chRunOver = true; try { window.name = ''; } catch (er) {} location.reload(); });",
    "q.addEventListener('click', (e) => { e.stopPropagation(); const n = chQuitEn(); if (n > 0) { chEn(); CH_SV.en += n; chSave(); } /* c1085: 에너지 반환 */ chRunOver = true; try { window.name = ''; } catch (er) {} location.reload(); });")

rep("    openMenu(ov, '계속');\n",
    "    openMenu(ov, '계속');\n"
    "    if (CHAPTER) { const k = ov.querySelector('.okBtn'), q = [...ov.querySelectorAll('button')].find((x) => x.textContent === '나가기');   // c1085: 나가기가 아래 '계속' 동그라미에 닿으면 글자 묶음을 그만큼 위로 (화면 높이에 따라)\n"
    "      if (k && q) { const over = q.getBoundingClientRect().bottom + 22 - k.getBoundingClientRect().top; if (over > 0) ov.style.paddingBottom = 2 * over + 'px'; } }\n")

pathlib.Path('c1085_patch.py').write_text('C1085_R = ' + repr(R) + '\n')
