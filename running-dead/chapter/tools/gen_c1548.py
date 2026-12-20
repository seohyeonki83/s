import pathlib
s = pathlib.Path('c1547.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
def seg(a, b, inc=True):
    assert s.count(a) == 1, (s.count(a), a[:60]); i = s.index(a); j = s.index(b, i); return s[i:j + (len(b) if inc else 0)]

# ── 1. 글 — "군수공장" 대신 "보스" ─────────────
rep("if (CH_TYPEC) return '군수공장 전부 파괴';", "if (CH_TYPEC) return '보스 전부 파괴';   /* c1548 */")
rep("s = (chC.stg === 0 ? '군수공장<br>증원까지 ' : '다음 군수공장<br>증원까지 ')", "s = (chC.stg === 0 ? '보스 변신까지 ' : '다음 보스<br>변신까지 ')")
rep("['군수공장 증원 ' + k.slice(2) + '단계', '군수공장이 더 강한 병력을 내보낸다']", "['보스 변신 ' + k.slice(2) + '단계', '보스가 더 강해진다']")
rep("CH_TYPEC ? '군수공장 파괴' /* c1515 · c1540 */", "CH_TYPEC ? '보스 전부 파괴' /* c1548 */")

# ── 2. 바닥 — 덩어리로 나눈다 (십자 길 · 가운데 광장 · 건물 구역) · 줄은 최소 ─────────────
OLD = seg("    if (CH_TYPEC) {   /* c1545: 타입 C — 군수공장지대.", "m.frustumCulled = false; scene.add(m); }\n    }\n")
NEW = "\n".join([
"    if (CH_TYPEC) {   /* c1548: 타입 C 바닥 — 덩어리로 나눈다. 십자 길 (잿빛) · 가운데 광장 (짙은 잿빛 네모) · 건물 구역 (모래빛) · 건물 안 (푸른 잿빛) 이 색으로 갈린다. 줄은 최소: 길 가장자리 노란 줄 하나 · 가운데 유도선과 꺾쇠 (검은 테 없음) · 광장의 흰 세모 넷 · 문 앞 노란 칸 · 적치장은 살짝 어두운 네모 */",
"      const W = CH_TC_W, Q = CH_TC_B, L = CH_TC_L, S = Q - W, zm = new THREE.MeshBasicMaterial({ color: 0xcdb98c, transparent: true, opacity: 0.5, depthTest: false, depthWrite: false }), yardMat = flatMat(0x7d8287), midMat = flatMat(0x5c6268);",
"      for (const sx of [-1, 1]) for (const sz of [-1, 1]) flat(S, S, sx * (W + S / 2), sz * (W + S / 2), zm, -0.93);",
"      flat(L * 2, W * 2, 0, 0, yardMat, -0.9); for (const sg of [-1, 1]) flat(W * 2, L - W, 0, sg * (L + W) / 2, yardMat, -0.9);",
"      flat(W * 2, W * 2, 0, 0, midMat, -0.8995);   // 가운데 광장",
"      const G = { d: [], w: [], y: [] }; let ux = 1, uz = 0, ox = 0, oz = 0;",
"      const poly = (K, pts) => { const q = pts.map(([a, b]) => [ox + a * ux - b * uz, oz + a * uz + b * ux]); for (let i = 1; i + 1 < q.length; i++) G[K].push(q[0][0], 0, q[0][1], q[i][0], 0, q[i][1], q[i + 1][0], 0, q[i + 1][1]); };",
"      const rect = (K, a0, b0, a1, b1) => poly(K, [[a0, b0], [a1, b0], [a1, b1], [a0, b1]]);",
"      const chev = (K, a, w, h, t) => { for (const sg of [-1, 1]) poly(K, [[a, 0], [a + t, 0], [a + h + t, sg * w], [a + h, sg * w]]); };",
"      const CH0 = 9.0, CHP = W;",
"      for (const [dx, dz] of [[1, 0], [0, 1], [-1, 0], [0, -1]]) { ux = dx; uz = dz;",
"        for (const sg of [-1, 1]) rect('y', W, sg * (W - 0.36), L, sg * (W - 0.22));   // 길 가장자리 — 노란 줄 하나",
"        { let a0 = W + 0.8; const sg2 = (a1) => { if (a1 > a0) rect('y', a0, -0.085, a1, 0.085); };   // 가운데 유도선 + 꺾쇠 (맵 가운데를 가리킨다)",
"          for (let c = CH0; c + 2 < L; c += CHP) { sg2(c - 0.3); a0 = c + 1.95; for (const o of [0, 0.62]) chev('y', c + o, 0.95, 0.7, 0.3); } sg2(L); }",
"        poly('w', [[1.05, 0], [2.4, -0.9], [2.4, 0.9]]);   // 광장 — 가운데를 가리키는 흰 세모",
"      }",
"      for (const q of CH_MAP.b) { if (q.t !== 'house') continue; ox = q.x; oz = q.z;   // 정문 앞 노란 칸",
"        for (const sd of q.doors) { const nx = sd === 'e' ? 1 : sd === 'w' ? -1 : 0, nz = sd === 's' ? 1 : sd === 'n' ? -1 : 0, hf = nx ? q.w / 2 : q.d / 2, dw = DOOR / 3 + 0.3; ux = -nz; uz = nx; rect('y', -dw, -(hf + 0.95), dw, -(hf + 0.25)); } }",
"      { const inMat = new THREE.MeshBasicMaterial({ color: 0x8d979c, transparent: true, opacity: 0.92, depthTest: false, depthWrite: false }); for (const q of CH_MAP.b) if (q.t === 'house') flat(q.w, q.d, q.x, q.z, inMat, -0.925); }   // 건물 안 — 한 가지 색",
"      ox = 0; oz = 0; ux = 1; uz = 0;",
"      for (const [a0, b0, a1, b1] of CH_MAP.pads || []) rect('d', a0, b0, a1, b1);   // 적치장 — 살짝 어두운 네모",
"      for (const [K, col, op, o] of [['d', 0x14181c, 0.16, -0.899], ['w', 0xf2f2ea, 0.4, -0.897], ['y', 0xf2c21c, 0.6, -0.893]]) { const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.BufferAttribute(new Float32Array(G[K]), 3));",
"        const m = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ color: col, transparent: true, opacity: op, depthTest: false, depthWrite: false, side: THREE.DoubleSide })); m.position.y = 0.031; m.renderOrder = o; m.frustumCulled = false; scene.add(m); }",
"    }",
]) + "\n"
rep(OLD, NEW)

# ── 3. 지붕 — 단순하게 (한 가지 색 · 두 지붕면 · 검은 테두리) ─────────────
OLD = seg("    const chTcRoof = (B) => {", "return new THREE.MeshBasicMaterial({ map: t, transparent: true, depthTest: false, depthWrite: false });\n    };\n")
NEW = "\n".join([
"    const chTcRoof = (B) => {                  /* c1548: 군수공장지대 지붕 — 단순하게. 한 가지 색 + 두 지붕면 (밝은 쪽 · 그늘 쪽) + 용마루 한 줄 + 검은 테두리 */",
"      const PX = 44, w = B.x1 - B.x0 - WALL, d = B.z1 - B.z0 - WALL, cw = Math.round(w * PX), ch = Math.round(d * PX), c = document.createElement('canvas'), n = chTcRoofN++; c.width = cw; c.height = ch;",
"      const g = c.getContext('2d'), hz = w >= d, Lg = hz ? cw : ch, Sh = hz ? ch : cw;",
"      if (!hz) { g.translate(cw, 0); g.rotate(Math.PI / 2); }",
"      g.fillStyle = ['#3a4148', '#3f4638', '#463f3a'][n % 3]; g.fillRect(0, 0, Lg, Sh);",
"      g.fillStyle = 'rgba(255, 255, 255, 0.07)'; g.fillRect(0, 0, Lg, Sh / 2); g.fillStyle = 'rgba(0, 0, 0, 0.16)'; g.fillRect(0, Sh / 2, Lg, Sh / 2);",
"      g.fillStyle = 'rgba(0, 0, 0, 0.4)'; g.fillRect(0, Sh / 2 - 2, Lg, 4);",
"      g.strokeStyle = '#111417'; g.lineWidth = 7; g.strokeRect(3.5, 3.5, Lg - 7, Sh - 7);",
"      const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return new THREE.MeshBasicMaterial({ map: t, transparent: true, depthTest: false, depthWrite: false });",
"    };",
]) + "\n"
rep(OLD, NEW)

# ── 4. 소품 — 절반쯤 단순하게 (덩어리만 · 무늬 · 반사광 · 작은 부품 없음) ─────────────
D = {
 'fdrum': "chFl(g, 40, 3, 20, 9, '#22251a'); chBx(g, 12, 10, w - 24, h - 18, '#5d6b3a'); chFl(g, 12, 54, w - 24, 28, '#e2c84a');",
 'shells': "for (let i = 0; i < 4; i++) { const x = 13 + i * 27; chPoly(g, [[x, 54], [x + 3, 30], [x + 11, 8], [x + 19, 30], [x + 22, 54]], '#5d6b3a'); chBx(g, x, 54, 22, 56, '#c9a34a'); } chBx(g, 6, 100, w - 12, 26, '#7a4f28');",
 'missile': "chDot(g, 62, 95, 10, '#1d2026'); chDot(g, 176, 95, 10, '#1d2026'); chBx(g, 32, 74, 176, 12, '#f2b21c'); chPoly(g, [[12, 10], [44, 30], [44, 58], [12, 78]], '#5d6b3a'); chBx(g, 36, 26, 150, 36, '#d9dde3'); chPoly(g, [[186, 26], [234, 44], [186, 62]], '#d42a1e');",
 'barrels': "for (const x of [52, 168]) chPole(g, x, 108, x, 30, 9, '#8a5a30'); chBx(g, 34, 100, 152, 9, '#6b4426'); for (const [y, x0] of [[28, 8], [50, 18], [72, 8]]) { chBx(g, x0, y, 184, 14, '#4a4f5c'); chBx(g, x0 + 176, y - 4, 26, 22, '#353944'); }",
 'gearp': "chBx(g, 16, 106, 96, 14, '#8a5a30'); g.save(); g.translate(64, 58); for (let i = 0; i < 10; i++) { g.rotate(Math.PI / 5); chBx(g, -9, -50, 18, 16, '#6c7386'); } g.restore(); chDot(g, 64, 58, 39, '#8e949c'); chDot(g, 64, 58, 15, '#353944');",
 'engine': "chPole(g, 28, 122, 42, 88, 7, '#d9641a'); chPole(g, 119, 122, 105, 88, 7, '#d9641a'); chBx(g, 20, 86, 107, 10, '#f08a24'); for (let i = 0; i < 4; i++) chBx(g, 42 + i * 17, 6, 10, 18, '#c9a34a'); chBx(g, 34, 22, 80, 24, '#4a4f5c'); chBx(g, 28, 44, 92, 44, '#6c7386'); chDot(g, 54, 68, 15, '#353944');",
 'turretp': "chBx(g, 16, 106, 140, 14, '#8a5a30'); chBx(g, 96, 44, 92, 14, '#353944'); chBx(g, 178, 38, 20, 26, '#22262c'); chBx(g, 28, 86, 116, 20, '#3d4726'); g.beginPath(); g.moveTo(34, 88); g.quadraticCurveTo(38, 16, 86, 16); g.quadraticCurveTo(134, 16, 138, 88); g.closePath(); g.fillStyle = '#5d6b3a'; g.fill(); g.lineWidth = 7; g.strokeStyle = 'rgba(0, 0, 0, 0.85)'; g.stroke();",
 'robarm': "chBx(g, 26, 198, 84, 24, '#4a4f5c'); chBx(g, 44, 172, 48, 28, '#6c7386'); chPole(g, 68, 172, 50, 80, 22, '#f08a24'); chPole(g, 50, 80, 130, 46, 18, '#f08a24'); chPole(g, 130, 46, 150, 86, 9, '#6c7386'); chPole(g, 150, 88, 136, 112, 5, '#22262c'); chPole(g, 150, 88, 168, 110, 5, '#22262c'); chDot(g, 68, 172, 15, '#353944'); chDot(g, 50, 80, 14, '#353944'); chDot(g, 130, 46, 11, '#353944');",
 'gen': "chDot(g, 38, 108, 10, '#1d2026'); chDot(g, 128, 108, 10, '#1d2026'); chBx(g, 118, 6, 12, 26, '#353944'); chBx(g, 10, 28, 146, 72, '#f2b21c'); chBx(g, 98, 40, 46, 34, '#22262c'); chFl(g, 10, 86, 146, 14, '#1d2026');",
 'weld': "chPole(g, 12, 22, 12, 150, 5, '#3a3f47'); chDot(g, 22, 158, 11, '#1d2026'); chBx(g, 22, 42, 26, 106, '#2f6fb5'); chBx(g, 52, 56, 26, 92, '#8f1c14'); chBx(g, 16, 146, 68, 10, '#3a3f47');",
 'toolc': "chDot(g, 26, 130, 8, '#1d2026'); chDot(g, 96, 130, 8, '#1d2026'); chBx(g, 10, 56, 102, 68, '#c8281d'); for (let i = 0; i < 2; i++) chFl(g, 16, 68 + i * 26, 90, 14, '#8f1c14'); chBx(g, 18, 14, 86, 42, '#d42a1e');",
 'reel': "chDot(g, 78, 66, 46, '#8a5a30'); g.save(); g.beginPath(); g.arc(78, 66, 43, 0, 7); g.clip(); chFl(g, 60, 0, 60, 128, '#1d2026'); g.restore(); chDot(g, 50, 66, 46, '#b98a54'); chDot(g, 50, 66, 11, '#3a2410');",
 'jerry': "for (const [x, c] of [[6, '#5d6b3a'], [39, '#4d5a30'], [72, '#5d6b3a']]) { chBx(g, x + 3, 8, 9, 13, '#22251a'); chBx(g, x, 20, 30, 62, c); }",
 'hbar': "const P = [[22, 10], [144, 10], [158, 88], [8, 88]]; chPoly(g, P, '#f2c21c'); g.save(); g.beginPath(); P.forEach(([x, y], i) => i ? g.lineTo(x, y) : g.moveTo(x, y)); g.closePath(); g.clip(); for (const x of [10, 90]) chPoly(g, [[x, 88], [x + 30, 88], [x + 62, 10], [x + 32, 10]], '#1d2026', 0); g.restore(); chPoly(g, P, 'rgba(0, 0, 0, 0)');",
 'forklift': "chBx(g, 156, 20, 12, 162, '#353944'); chBx(g, 160, 170, 62, 9, '#22262c'); chPole(g, 52, 46, 52, 108, 6, '#353944'); chPole(g, 138, 46, 148, 112, 6, '#353944'); chBx(g, 44, 36, 102, 10, '#353944'); chBx(g, 70, 82, 34, 24, '#22262c'); chBx(g, 22, 104, 132, 60, '#f2b21c'); chBx(g, 14, 112, 26, 52, '#4a4f5c'); chDot(g, 54, 178, 21, '#1d2026'); chDot(g, 134, 182, 17, '#1d2026');",
 'plates': "chBx(g, 12, 124, 130, 10, '#6b4426'); chPole(g, 77, 16, 77, 124, 8, '#8a5a30'); for (const [o, c] of [[20, '#4a4f5c'], [0, '#8e949c']]) { chPoly(g, [[84, 22 + o * 0.3], [98, 22 + o * 0.3], [118 + o, 124], [104 + o, 124]], c); chPoly(g, [[70, 22 + o * 0.3], [56, 22 + o * 0.3], [36 - o, 124], [50 - o, 124]], c); }",
 'mech': "chBx(g, 10, 14, 12, 192, '#f2b21c'); chBx(g, 119, 14, 12, 192, '#f2b21c'); chBx(g, 6, 8, 129, 14, '#f2b21c'); chBx(g, 24, 116, 14, 44, '#4d5a30'); chBx(g, 103, 116, 14, 44, '#4d5a30'); chBx(g, 38, 94, 65, 66, '#5d6b3a'); chBx(g, 48, 58, 45, 38, '#4d5a30'); chFl(g, 54, 70, 33, 10, '#d42a1e'); chDot(g, 32, 106, 12, '#353944'); chDot(g, 109, 106, 12, '#353944'); chBx(g, 52, 160, 37, 12, '#353944');",
 'press': "chBx(g, 14, 206, 138, 30, '#3d5a48'); chBx(g, 22, 40, 22, 170, '#4c7a5a'); chBx(g, 122, 40, 22, 170, '#4c7a5a'); chBx(g, 14, 20, 138, 44, '#4c7a5a'); chBx(g, 70, 64, 26, 52, '#c9ccd1'); chBx(g, 52, 114, 62, 16, '#353944'); chBx(g, 44, 176, 78, 14, '#6c7386');",
 'lathe': "chBx(g, 20, 96, 44, 38, '#3d5a48'); chBx(g, 154, 96, 44, 38, '#3d5a48'); chBx(g, 10, 78, 198, 20, '#4c7a5a'); chBx(g, 14, 22, 56, 58, '#4c7a5a'); chBx(g, 80, 50, 68, 12, '#c9a34a'); chBx(g, 162, 40, 36, 40, '#4c7a5a'); chDot(g, 78, 56, 15, '#8e949c');",
 'ctrl': "chBx(g, 54, 10, 14, 26, '#f08a24'); chBx(g, 26, 100, 70, 58, '#4a4f5c'); chBx(g, 12, 36, 98, 66, '#6c7386'); chBx(g, 22, 44, 50, 34, '#0f2a1c'); for (const [x, y, c] of [[90, 52, '#d42a1e'], [90, 72, '#3fbf6f']]) { g.beginPath(); g.arc(x, y, 6, 0, 7); g.fillStyle = c; g.fill(); }",
 'wrack': "chBx(g, 10, 20, 12, 126, '#4a4f5c'); chBx(g, 144, 20, 12, 126, '#4a4f5c'); for (let i = 0; i < 3; i++) { const x = 46 + i * 34; chBx(g, x, 10, 8, 84, '#22262c'); chBx(g, x - 4, 92, 16, 38, '#8a5a30'); } chBx(g, 10, 54, 146, 8, '#6c7386'); chBx(g, 10, 126, 146, 20, '#353944');",
 'wbench': "chFl(g, 0, 0, w, h, '#15181c'); chFl(g, 5, 5, w - 10, h - 10, '#8f9aa6'); chFl(g, 14, 12, 32, 24, '#353944'); chFl(g, 150, 14, 46, 28, '#c8281d'); g.fillStyle = '#c9a34a'; g.beginPath(); g.arc(92, 48, 15, 0, 7); g.fill();",
 'conv': "chFl(g, 0, 0, w, h, '#15181c'); chFl(g, 4, 4, w - 8, h - 8, '#f2b21c'); chFl(g, 4, 12, w - 8, h - 24, '#2b2f36'); for (const x of [24, 98, 172]) { chFl(g, x, 26, 40, 24, '#c9a34a'); g.fillStyle = '#5d6b3a'; g.beginPath(); g.moveTo(x + 40, 26); g.lineTo(x + 60, 38); g.lineTo(x + 40, 50); g.fill(); }",
 'prack': "chFl(g, 0, 0, w, h, '#15181c'); chFl(g, 5, 5, w - 10, h - 10, '#4a4f5c'); const C = ['#5d6b3a', '#c9a34a', '#8e949c', '#5d6b3a']; for (let i = 0; i < 4; i++) chFl(g, 10 + i * 53.5, 10, 49, h - 20, C[i]);",
 'hull': "for (const y of [4, h - 34]) { chFl(g, 4, y, w - 8, 30, '#0d0f12'); chFl(g, 7, y + 3, w - 14, 24, '#2b2f36'); } chFl(g, 18, 24, w - 36, h - 48, '#0d0f12'); chFl(g, 22, 28, w - 44, h - 56, '#5d6b3a'); g.fillStyle = '#0d0f12'; g.beginPath(); g.arc(150, h / 2, 37, 0, 7); g.fill(); g.fillStyle = '#c9a34a'; g.beginPath(); g.arc(150, h / 2, 33, 0, 7); g.fill(); g.fillStyle = '#1b1e16'; g.beginPath(); g.arc(150, h / 2, 24, 0, 7); g.fill(); chFl(g, 34, 44, 62, h - 88, '#6c7386');",
 'spal': "chFl(g, 0, 0, w, h, '#2a1a0e'); chFl(g, 5, 5, w - 10, h - 10, '#9c6a3c'); for (let r = 0; r < 3; r++) { const y = 13 + r * 30; chFl(g, 14, y, 80, 20, '#c9a34a'); g.fillStyle = '#5d6b3a'; g.beginPath(); g.moveTo(94, y); g.lineTo(130, y + 10); g.lineTo(94, y + 20); g.fill(); }",
 'pstack': "chFl(g, 0, 0, w, h, '#0d0f12'); chFl(g, 4, 4, w - 8, h - 8, '#4a4f5c'); chFl(g, 14, 14, w - 36, h - 36, '#0d0f12'); chFl(g, 17, 17, w - 42, h - 42, '#8e949c');",
}
SRC = pathlib.Path('c1545_props.js').read_text().split('\n')
for k, body in D.items():
    L = [x for x in SRC if x.startswith('    ' + k + ':')]; assert len(L) == 1, k
    old = L[0]; i = old.index('draw: (g, w, h) => {') + len('draw: (g, w, h) => {'); j = old.rindex(' } },')
    rep(old, old[:i] + ' ' + body + old[j:])

# ── 5. 군수공장 — 덩어리로 다시 그린다 (몸통 · 바퀴 · 터렛이 색과 테두리로 갈린다 · 무늬 없음) ─────────────
# 바퀴 — 검은 덩어리 (황동 축 없음 · 홈은 흐릿하게)
rep("tr.push(add(F(0.08, WT - 0.12, 0x41474e, -0.4518), 0, 0, w)); tr.h = WL / 2 - 0.095; tr.forEach((m, j) => { m.position.x = -tr.h + j * 0.18; m.visible = m.position.x < tr.h + 0.03; }); add(F(0.38, 0.28, 0xb8893a, -0.4516), 0, 0, w); add(D(0, 0.08, 10, 0x2a1d0a, -0.4514), 0, 0, w);",
    "tr.push(add(F(0.08, WT - 0.12, 0x23282e, -0.4518), 0, 0, w)); tr.h = WL / 2 - 0.095; tr.forEach((m, j) => { m.position.x = -tr.h + j * 0.18; m.visible = m.position.x < tr.h + 0.03; });   /* c1548: 축 장식 없음 */")
# 마디 이음매 — 줄 하나만
rep("add(F(0.09, S - 0.04, 0x17130f, -0.4437), px, 0, sm); for (const sz of [-1, 1]) { add(F(0.3, 0.22, 0x17130f, -0.44365), px, sz * (H - 0.13), sm); add(F(0.24, 0.16, 0xb8893a, -0.4436), px, sz * (H - 0.13), sm); } }",
    "add(F(0.09, S - 0.04, 0x17130f, -0.4437), px, 0, sm); }")
# 몸통 — 검은 테 + 한 덩어리 (가운데 띠 · 리벳 없음)
rep(" X(add(F(S - 0.44, 0.24, 0xb8893a, -0.442, 0.85), 0, 0), -0.44);   // 차대 · 녹슨 철판 지붕 · 가운데 황동 띠\n    for (const sx of [-1, 1]) for (const sz of [-1, 1]) for (const t of [0.35, 0.75]) add(D(0, 0.06, 8, 0xd9b46a, -0.44), sx * H * 0.88, sz * H * t, sx > 0 ? gF : gR);   // 리벳\n",
    "   /* c1548: 차대 · 지붕 (가운데 띠 · 리벳 없음) */\n")
rep("X(add(F(S + 0.16, S + 0.16, 0x1a1d21, -0.448), 0, 0), 0.16);", "X(add(F(S + 0.24, S + 0.24, 0x101317, -0.448), 0, 0), 0.24);")
# 환기구 없음 · 문은 노란 덩어리 하나 · 경고등은 점만
rep("const vent = []; for (const sz of [-1, 1]) for (let j = 0; j < 3; j++) { const px = 0.2 + j * 0.4 /* c1544: 뒤쪽 터렛 자리를 비운다 */, pz = sz * H * 0.62; add(F(0.4, 0.24, 0xff9a2a, -0.441, 0.25), px, pz); vent.push(add(F(0.28, 0.14, 0xff9a2a, -0.44, 1), px, pz)); }",
    "const vent = [];   /* c1548: 환기구 없음 */")
rep("add(F(0.5, 1.64, 0xf2c230, -0.438), H - 0.25, 0); for (let j = 0; j < 6; j++) add(F(0.1, 0.14, 0x15171a, -0.437), H - 0.45, -0.82 + 0.07 + j * 0.3);",
    "add(F(0.5, 1.64, 0xf2c230, -0.438), H - 0.25, 0);")
rep("for (const sz of [-1, 1]) { add(D(0, 0.24, 14, 0xff3030, -0.438, 0.25), H - 0.25, sz * 1.04); light.push(", "for (const sz of [-1, 1]) { light.push(")
# 굴뚝 · 배기관 · 압력계 · 덮개
rep("add(D(0, r, 18, 0x2a2420, -0.441), 0, 0, q); add(D(r * 0.78, r, 18, 0xb8893a, -0.44), 0, 0, q); add(D(0, r * 0.58, 14, 0x0d0b0a, -0.439), 0, 0, q);",
    "add(D(0, r, 18, 0x101317, -0.441), 0, 0, q); add(D(0, r * 0.62, 14, 0x000000, -0.439), 0, 0, q);")
rep("add(F(L + 0.1, w + 0.1, 0x0b0c0e, -0.4496), -L / 2, 0, q); add(F(L, w, 0x59616b, -0.4495), -L / 2, 0, q); add(F(L, w * 0.3, 0x9ea9b5, -0.4494), -L / 2, 0, q);\n      for (const px of [-0.24, -L * 0.62]) add(F(0.11, w + 0.1, 0xb8893a, -0.4493), px, 0, q);\n      add(F(0.26, w + 0.24, 0x0b0c0e, -0.4492), -L + 0.06, 0, q); add(F(0.18, w + 0.16, 0x2e3238, -0.4491), -L + 0.06, 0, q); add(F(0.07, w + 0.16, 0xff8a1e, -0.449, 0.9), -L - 0.015, 0, q);",
    "add(F(L + 0.12, w + 0.12, 0x101317, -0.4496), -L / 2, 0, q); add(F(L, w, 0x59616b, -0.4495), -L / 2, 0, q); add(F(0.12, w, 0xff8a1e, -0.449, 0.9), -L + 0.06, 0, q);   /* c1548: 관 하나 + 달아오른 끝 */")
rep("mkStk(-1.3, sz * 1.12, 0, 0.3); mkStk(-1.3, sz * 0.52, 3, 0.25);", "mkStk(-1.38, sz * 1.32, 0, 0.26); mkStk(-1.36, sz * 0.46, 3, 0.22);")
rep("add(D(0, 0.17, 16, 0x3a2f22, -0.441), -1.52, 0); add(D(0, 0.135, 16, 0xe9e1cf, -0.44), -1.52, 0); const ndl = new THREE.Group(); add(ndl, -1.52, 0); add(F(0.12, 0.035, 0xc62828, -0.439), 0.05, 0, ndl);",
    "const ndl = new THREE.Group(); add(ndl, -1.52, 0);   /* c1548: 압력계 없음 */")
rep("add(F(0.64, 0.84, 0x4a4036, -0.441), 0, 0, hatch); for (const q of [-0.36, 0.36]) { add(F(0.64, 0.1, 0xf2c230, -0.4405), 0, q, hatch); for (let j = 0; j < 3; j++) add(F(0.07, 0.1, 0x15171a, -0.44), -0.2 + j * 0.2, q, hatch); } add(F(0.64, 0.035, 0x15171a, -0.44), 0, 0, hatch);",
    "add(F(0.62, 0.82, 0x2b3036, -0.441), 0, 0, hatch);")
# 덧댄 장갑 — 단계마다 덩어리 하나씩
rep("for (const sz of [-1, 1]) { add(F(0.52, 0.13, 0xb8893a, -0.4436), sx * (H - 0.36), sz * (H - 0.165), q); add(F(0.13, 0.52, 0xb8893a, -0.4436), sx * (H - 0.165), sz * (H - 0.36), q); add(D(0, 0.045, 8, 0x2a1d0a, -0.4434), sx * (H - 0.165), sz * (H - 0.165), q); } }",
    "for (const sz of [-1, 1]) add(F(0.36, 0.36, 0xb8893a, -0.4436), sx * (H - 0.22), sz * (H - 0.22), q); }")
rep("add(F(0.26, S + 0.48, 0x3b4148, -0.439), H + 0.12, 0, q); for (let j = 0; j < 9; j++) add(F(0.26, 0.2, j % 2 ? 0x15171a : 0xf2c230, -0.4388), H + 0.12, (j - 4) * 0.43, q); }",
    "add(F(0.24, S + 0.46, 0xf2c230, -0.439), H + 0.12, 0, q); }")
rep("X(add(F(S - 0.78, 0.28, 0x59626c, -0.4432), 0, sz * (H - 0.26), q), -0.78); for (let j = 0; j < 7; j++) add(D(0, 0.04, 8, 0xcfd6dd, -0.4431), -1.5 + j * 0.5, sz * (H - 0.26), q); } }",
    "X(add(F(S - 0.78, 0.28, 0x7f8c99, -0.4432), 0, sz * (H - 0.26), q), -0.78); } }")
rep("add(F(0.1, S - 0.06, 0xc62828, -0.4437), sx * (H - 0.05), 0, q2); for (const sz of [-1, 1]) add(D(0, 0.1, 12, 0xff3030, -0.4433), sx * (H - 0.165), sz * (H - 0.165), q2); } }",
    "add(F(0.1, S - 0.06, 0xc62828, -0.4437), sx * (H - 0.05), 0, q2); } }")
# 터렛 — 둥근 덩어리 (검은 테 + 밝은 잿빛 원판 + 검은 총 한 덩어리) · 더 크게
TUR = lambda cx: "add(D(%s0.66, 30, 0x101317, -0.4375), %s, 0, G2); %sadd(D(%s0.58, 30, 0xc7ced6, -0.437), %s, 0, G2);" 
rep("add(F(0.98, 1.2, 0x1a1d21, -0.4375), 0, 0, G2); add(F(0.84, 1.06, 0x5d4a36, -0.437), 0, 0, G2); for (const q of [-0.43, 0.43]) add(F(0.84, 0.09, 0xb8893a, -0.4365), 0, q, G2); add(D(0.36, 18, 0x23272c, -0.436), 0, 0, G2); add(gun, 0, 0, G2); add(D(0.27, 18, 0x4a4f57, -0.4355), 0, 0, gun); for (const q of [-0.09, 0, 0.09]) add(F(0.62, 0.055, 0x0d0f12, -0.435), 0.42, q, gun); add(F(0.1, 0.3, 0x0d0f12, -0.4345), 0.7, 0, gun); add(D(0.12, 12, 0x6b7380, -0.434), 0, 0, gun); t.tcG = { gun, G2 }; }",
    "add(D(0.66, 30, 0x101317, -0.4375), 0, 0, G2); add(D(0.58, 30, 0xc7ced6, -0.437), 0, 0, G2); add(gun, 0, 0, G2); add(F(0.66, 0.2, 0x101317, -0.435), 0.5, 0, gun); add(D(0.3, 20, 0x101317, -0.4345), 0, 0, gun); add(D(0.2, 16, 0x4a525b, -0.434), 0, 0, gun); t.tcG = { gun, G2 }; }   /* c1548: 둥근 터렛 — 검은 테 · 밝은 원판 · 총 한 덩어리 */")
rep("add(F(0.98, 1.2, 0x1a1d21, -0.4375), 0, 0, G2); const pl = add(F(0.84, 1.06, 0x5d4a36, -0.437), 0, 0, G2); for (const q of [-0.43, 0.43]) add(F(0.84, 0.09, 0xb8893a, -0.4365), 0, q, G2); add(D(0, 0.36, 18, 0x23272c, -0.436), 0.1, 0, G2); add(gun, 0.1, 0, G2); add(D(0, 0.27, 18, 0x4a4f57, -0.4355), 0, 0, gun); for (const q of [-0.09, 0, 0.09]) add(F(0.62, 0.055, 0x0d0f12, -0.435), 0.42, q, gun); add(F(0.1, 0.3, 0x0d0f12, -0.4345), 0.7, 0, gun); add(D(0, 0.12, 12, 0x6b7380, -0.434), 0, 0, gun); t.tcG = { gun, pl, G2 }; }",
    "add(D(0, 0.66, 30, 0x101317, -0.4375), 0.1, 0, G2); const pl = add(D(0, 0.58, 30, 0xc7ced6, -0.437), 0.1, 0, G2); add(gun, 0.1, 0, G2); for (const q of [-0.13, 0.13]) add(F(0.7, 0.17, 0x101317, -0.435), 0.52, q, gun); add(D(0, 0.33, 20, 0x101317, -0.4345), 0, 0, gun); add(D(0, 0.22, 16, 0xd23a2a, -0.434), 0, 0, gun); t.tcG = { gun, pl, G2 }; }   /* c1548: 둥근 기관포 — 총열 둘 · 빨간 가운데 (부술 수 있는 것) */")
rep("chTcRoofTur(M, -0.55, sd * 0.98, 0.85); inn.push({ g: t.tcG.G2, s: 0.85,", "chTcRoofTur(M, -0.45, sd * 0.98, 1); inn.push({ g: t.tcG.G2, s: 1,")
rep("chTcRoofTur(M, -0.88, 0, 0.85);", "chTcRoofTur(M, -0.88, 0, 1);")
rep("P.rx = -0.55; P.lz = sd * 0.98; P.lx = P.rx - (M.hx - CH_TC_FAC_S / 2); P.ts = 0.8;", "P.rx = -0.45; P.lz = sd * 0.98; P.lx = P.rx - (M.hx - CH_TC_FAC_S / 2); P.ts = 1 /* c1548: 더 크게 */;")
# 3단계 기관포 장갑 — 테 + 판 한 덩어리
OLD = seg("    arc(R - 0.19, R + 0.19, A + 0.03, 0x0e151c, -0.43595);", "    G.position.set(t.tcFx, 0, t.tcLz); M.gF.add(G); c.tcGdG = G;", inc=False)
rep(OLD, "    arc(R - 0.19, R + 0.19, A + 0.03, 0x0e151c, -0.43595); arc(R - 0.12, R + 0.12, A, 0x86a9c6, -0.4359);   /* c1548: 검은 테 + 강철빛 판 한 덩어리 */\n")

pathlib.Path('c1548_patch.py').write_text('C1548_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
