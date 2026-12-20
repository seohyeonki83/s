import pathlib
s = pathlib.Path('c1544.mjs').read_text()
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


# ── 1. 바닥 — 십자 길을 찻길에서 군수공장 야드로 (콘크리트 판 · 유도선 · 진행 화살표 · 안전띠 · 대기선 · 적치 칸) + 건물 둘레선 · 문 앞 안전띠 ─────────────
OLD_FLOOR = between("    if (CH_TYPEC) {   /* c1531: 타입 C — 십자 길 = 도로", "m.frustumCulled = false; scene.add(m); }\n    }\n")
NEW_FLOOR = "\n".join([
    "    if (CH_TYPEC) {   /* c1545: 타입 C — 군수공장지대. 십자 길 = 콘크리트 야드 (판 줄눈 · 가운데 유도선과 진행 화살표 · 가장자리 안전띠 · 교차로 앞 대기선 · 가운데 공터의 헬기장 고리 · 양옆 적치 칸 — 네 팔이 똑같고 팔마다 좌우 대칭) / 건물 구역 = 모래빛 바닥 (바둑판 무늬는 그대로 비친다) + 건물 둘레선 · 문 앞 안전띠 · 적치장 */",
    "      const W = CH_TC_W, Q = CH_TC_B, L = CH_TC_L, S = Q - W, zm = new THREE.MeshBasicMaterial({ color: 0xcdb98c, transparent: true, opacity: 0.38, depthTest: false, depthWrite: false }), yardMat = flatMat(0x7d8287);",
    "      for (const sx of [-1, 1]) for (const sz of [-1, 1]) flat(S, S, sx * (W + S / 2), sz * (W + S / 2), zm, -0.93);",
    "      flat(L * 2, W * 2, 0, 0, yardMat, -0.9); for (const sg of [-1, 1]) flat(W * 2, L - W, 0, sg * (L + W) / 2, yardMat, -0.9);   // 가로 길 통째 + 세로 길 위 · 아래 토막 (겹치지 않게)",
    "      const G = { j: [], w: [], k: [], y: [] }; let ux = 1, uz = 0, ox = 0, oz = 0;   // 줄눈 · 하양 · 검정 · 노랑 (아래에서 위 차례) / 지금 그리는 틀 — a = (ux, uz) 쪽 · b = 그 옆 · (ox, oz) 에서부터",
    "      const poly = (K, pts) => { const q = pts.map(([a, b]) => [ox + a * ux - b * uz, oz + a * uz + b * ux]); for (let i = 1; i + 1 < q.length; i++) G[K].push(q[0][0], 0, q[0][1], q[i][0], 0, q[i][1], q[i + 1][0], 0, q[i + 1][1]); };",
    "      const rect = (K, a0, b0, a1, b1) => poly(K, [[a0, b0], [a1, b0], [a1, b1], [a0, b1]]);",
    "      const haz = (a0, a1, b0, b1, sg = 1, s0 = a0) => { rect('k', a0, b0, a1, b1); const d = b1 - b0; for (let a = s0 + 0.12; a + 0.4 + d <= a1 - 0.06; a += 0.8) poly('y', sg > 0 ? [[a, b0], [a + 0.4, b0], [a + 0.4 + d, b1], [a + d, b1]] : [[a + d, b0], [a + 0.4 + d, b0], [a + 0.4, b1], [a, b1]]); };   // 안전띠 — 검정 바탕에 노란 빗금 (sg = 빗금 기울기 · 좌우 대칭용)",
    "      const chev = (K, a, w, h, t) => { for (const sg of [-1, 1]) poly(K, [[a, 0], [a + t, 0], [a + h + t, sg * w], [a + h, sg * w]]); };   // 가운데(−a 쪽)를 가리키는 꺾쇠",
    "      const arc = (K, cx, cz, r, t, t0, t1, n = 20) => { for (let i = 0; i < n; i++) { const p = t0 + (t1 - t0) * i / n, q = t0 + (t1 - t0) * (i + 1) / n, P = (an, rr) => [cx + Math.cos(an) * rr, cz + Math.sin(an) * rr], A = P(p, r - t), B2 = P(p, r + t), C = P(q, r + t), D = P(q, r - t); G[K].push(A[0], 0, A[1], B2[0], 0, B2[1], C[0], 0, C[1], A[0], 0, A[1], C[0], 0, C[1], D[0], 0, D[1]); } };",
    "      const box = (K, a0, b0, a1, b1, t) => { rect(K, a0, b0, a1, b0 + t); rect(K, a0, b1 - t, a1, b1); rect(K, a0, b0 + t, a0 + t, b1 - t); rect(K, a1 - t, b0 + t, a1, b1 - t); };   // 테두리만",
    "      const EB0 = W - 0.62, EB1 = W - 0.24, CH0 = 9.0, CHP = W;   // 가장자리 안전띠 (길 안쪽 0.24 ~ 0.62) · 진행 화살표 (9칸부터 4.78칸마다)",
    "      for (const [dx, dz] of [[1, 0], [0, 1], [-1, 0], [0, -1]]) { ux = dx; uz = dz;",
    "        for (let a = W; a < L; a += W / 2) rect('j', a - 0.03, -W, a + 0.03, W); for (const b of [-W / 2, W / 2]) rect('j', 0, b - 0.03, L, b + 0.03);   // 콘크리트 판 줄눈 (2.39칸 판)",
    "        for (const sg of [-1, 1]) haz(EB0, L, sg > 0 ? EB0 : -EB1, sg > 0 ? EB1 : -EB0, sg, EB1);   // 가장자리 안전띠 — 교차로 귀퉁이에서 옆 팔의 띠와 맞물린다",
    "        { let a0 = W + 1.71; const seg = (a1) => { if (a1 > a0) { rect('k', a0, -0.17, a1, 0.17); rect('y', a0, -0.085, a1, 0.085); } };   // 가운데 유도선 — 노란 줄 + 검은 테 (화살표 자리는 끊는다 · 대기선 바깥까지만 — 가운데 공터는 비운다)",
    "          for (let c = CH0; c + 2 < L; c += CHP) { seg(c - 0.3); a0 = c + 1.95; for (const o of [0, 0.62]) { chev('k', c + o - 0.09, 1.05, 0.7 * 1.05 / 0.95, 0.48); chev('y', c + o, 0.95, 0.7, 0.3); } } seg(L); }   // 진행 화살표 — 두 겹 꺾쇠가 맵 가운데를 가리킨다 (공장이 오는 쪽)",
    "        { const h0 = W + 0.45; rect('k', h0, -EB0, h0 + 1.26, EB0);   // 교차로 앞 대기선 — 끊긴 두 줄 (교차로 쪽) + 이어진 두 줄",
    "          for (const o of [0.1, 0.4]) for (let b = 0.3; b < EB0; b += 1.2) for (const sg of [-1, 1]) rect('y', h0 + o, sg * b, h0 + o + 0.16, sg * Math.min(EB0, b + 0.6));",
    "          for (const o of [0.7, 1.0]) rect('y', h0 + o, -EB0, h0 + o + 0.16, EB0); }",
    "        for (let c = CH0 + CHP / 2 + 0.8; c + 1.3 < L; c += CHP) for (const sg of [-1, 1]) { const b0 = sg > 0 ? 1.3 : -3.5, b1 = sg > 0 ? 3.5 : -1.3, a0 = c - 1.3, a1 = c + 1.3;   // 양옆 적치 칸 — 흰 테두리 + 귀퉁이 굵은 ㄱ자",
    "          box('w', a0, b0, a1, b1, 0.07); for (const [ca, cb, da, db] of [[a0, b0, 1, 1], [a1, b0, -1, 1], [a0, b1, 1, -1], [a1, b1, -1, -1]]) { rect('w', ca, cb, ca + da * 0.55, cb + db * 0.17); rect('w', ca, cb, ca + da * 0.17, cb + db * 0.55); } }",
    "      }",
    "      ux = 1; uz = 0;",
    "      arc('k', 0, 0, 3.2, 0.2, 0, Math.PI * 2, 72); arc('y', 0, 0, 3.2, 0.11, 0, Math.PI * 2, 72);   // 가운데 공터 — 헬기장처럼 단순하게: 노란 고리 하나",
    "      for (const [dx, dz] of [[1, 0], [0, 1], [-1, 0], [0, -1]]) { ux = dx; uz = dz; poly('w', [[1.15, 0], [2.2, -0.62], [2.2, 0.62]]); }   // 고리 안 — 가운데를 가리키는 흰 세모 넷 (사방 대칭)",
    "      ux = 1; uz = 0;",
    "      for (const q of CH_MAP.b) { if (q.t !== 'house') continue; ox = q.x; oz = q.z; ux = 1; uz = 0;   // 건물 — 둘레선 (벽에서 0.45칸) + 정문 앞 안전띠",
    "        box('w', -q.w / 2 - 0.45, -q.d / 2 - 0.45, q.w / 2 + 0.45, q.d / 2 + 0.45, 0.07);",
    "        for (const sd of q.doors) { const nx = sd === 'e' ? 1 : sd === 'w' ? -1 : 0, nz = sd === 's' ? 1 : sd === 'n' ? -1 : 0, hf = nx ? q.w / 2 : q.d / 2, dw = DOOR / 3 + 0.3; ux = -nz; uz = nx; haz(-dw, dw, -(hf + 1.15), -(hf + 0.2)); } }",
    "      { const inMat = new THREE.MeshBasicMaterial({ color: 0x8d979c, transparent: true, opacity: 0.92, depthTest: false, depthWrite: false });   // 건물 안 — 공장 바닥 (푸른 잿빛) + 벽을 따라 도는 노란 안전선",
    "        for (const q of CH_MAP.b) { if (q.t !== 'house') continue; flat(q.w, q.d, q.x, q.z, inMat, -0.925); ox = q.x; oz = q.z; ux = 1; uz = 0; const hw = q.w / 2 - 0.8, hd = q.d / 2 - 0.8; box('k', -hw - 0.035, -hd - 0.035, hw + 0.035, hd + 0.035, 0.16); box('y', -hw, -hd, hw, hd, 0.09); } }",
    "      ox = 0; oz = 0; ux = 1; uz = 0;",
    "      for (const [a0, b0, a1, b1] of CH_MAP.pads || []) { box('w', a0, b0, a1, b1, 0.07); for (const [ca, cb, da, db] of [[a0, b0, 1, 1], [a1, b0, -1, 1], [a0, b1, 1, -1], [a1, b1, -1, -1]]) { rect('w', ca, cb, ca + da * 0.55, cb + db * 0.17); rect('w', ca, cb, ca + da * 0.17, cb + db * 0.55); } }   // 적치장 — 길의 적치 칸과 같은 흰 테두리 + 귀퉁이 ㄱ자",
    "      for (const [K, col, op, o] of [['j', 0x14181c, 0.2, -0.899], ['w', 0xf2f2ea, 0.62, -0.897], ['k', 0x14171b, 0.6, -0.895], ['y', 0xf2c21c, 0.8, -0.893]]) { const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.BufferAttribute(new Float32Array(G[K]), 3));",
    "        const m = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ color: col, transparent: true, opacity: op, depthTest: false, depthWrite: false, side: THREE.DoubleSide })); m.position.y = 0.031; m.renderOrder = o; m.frustumCulled = false; scene.add(m); }",
    "    }",
]) + "\n"
rep(OLD_FLOOR, NEW_FLOOR)


# ── 2. 새 사물 — 군수 부품 · 정비 설비 (c1545_props.js 의 두 덩어리를 그대로 넣는다 · 타입 C 에서만 만든다) + 부서질 때 조각 색 둘 ─────────────
import re
SRC = pathlib.Path('c1545_props.js').read_text()
NEW_PROP = SRC.split('//PROP_BEGIN\n')[1].split('//PROP_END')[0].rstrip('\n')
NEW_SLAB = SRC.split('//SLAB_BEGIN\n')[1].split('//SLAB_END')[0].rstrip('\n')
a = line("  for (const k of CH_ENH_K) CH_BITS['eb_' + k] = CH_ENH[k].bits;")
rep(a, a + "\n  CH_BITS.yel = [0xf2b21c, 0xc98f12, 0x2b2b2b, 0x8e949c]; CH_BITS.brass = [0xc9a34a, 0x8a6a2a, 0x5d6b3a, 0x2b2b2b];   /* c1545: 노란 장비 · 놋쇠 탄 조각 */")
a = line("  for (const P of Object.values(CH_PROP)) { P.geo = new THREE.PlaneGeometry(P.w, P.h);")
rep(a, "  if (CH_TYPEC) Object.assign(CH_PROP, {   /* c1545: 군수공장지대 사물 — 연료통 · 포탄 · 유도탄 · 포신 · 톱니 · 엔진 · 포탑 · 로봇 팔 · 발전기 · 용접기 · 공구함 · 전선 릴 · 제리캔 · 안전 가림막 · 지게차 · 장갑판 · 정비 중인 로봇 · 프레스 · 선반 · 제어반 · 총기 거치대 */\n" + NEW_PROP + "\n  });\n" + a)
a = line("  for (const S of Object.values(CH_SLAB)) S.tex = chTexOf(S.px[0], S.px[1], S.draw);")
rep(a, "  if (CH_TYPEC) Object.assign(CH_SLAB, {   /* c1545: 위에서 본 네모 — 작업대 · 컨베이어 · 부품 선반 · 조립 중인 차체 · 포탄 팰릿 · 강판 더미 */\n" + NEW_SLAB + "\n  });\n" + a)
a = "CH_ELEC = new Set(['pc', 'tv', 'atm', 'radio', 'vending', 'scope', 'server', 'monitor']);"
rep(a, "CH_ELEC = new Set(['pc', 'tv', 'atm', 'radio', 'vending', 'scope', 'server', 'monitor', 'gen', 'ctrl' /* c1545: 발전기 · 제어반 */]);")
def pdim(key):                        # 사물의 [부딪힘 반지름, 그림 폭] — 새 사물 파일이나 게임 원본에서 읽는다
    m = re.search(r'^\s*' + key + r':\s*\{ r: ([\d.]+), w: ([\d.]+),', NEW_PROP, re.M) or re.search(r'^    ' + key + r':\s*\{ r: ([\d.]+), w: ([\d.]+),', s, re.M)
    assert m, key
    return '[' + m.group(1) + ', ' + m.group(2) + ']'
OUTT = ['fdrum', 'jerry', 'shells', 'ammo', 'missile', 'barrels', 'turretp', 'gearp', 'plates', 'engine', 'reel', 'crate', 'gen', 'weld', 'toolc', 'cone', 'hbar', 'forklift']
PD = '{ ' + ', '.join(k + ': ' + pdim(k) for k in OUTT) + ' }'


# ── 3. 맵 — 건물 크기 셋 (특대 · 중 · 소) + 줄 그은 적치장과 군수 물자 (전의 드럼통 · 상자 · 쓰레기통은 없앤다) ─────────────
OLD_ZONE = between("    const PT = ['drum', 'drum', 'drum', 'crate', 'crate', 'box', 'box', 'bags', 'cone', 'bin', 'pile'];\n", "        pp.push([u, v]); M.props.push([t, sx * (W + u), sz * (W + v)]); break;\n      }\n    }\n")
DOOR_OLD = between("      for (const p of put) {                       // 문 — 앞이 트인 벽 중에서 (길 쪽 벽 먼저)\n", "sideK: Math.floor(R() * 3) });\n      }\n")
assert OLD_ZONE.count(DOOR_OLD) == 1 and DOOR_OLD.count("        b.push({ x: sx * (W + cu)") == 1
DOOR_NEW = DOOR_OLD.replace("        b.push({ x: sx * (W + cu)", "        p.dk = k; b.push({ x: sx * (W + cu)")
NEW_ZONE = "\n".join([
    "    /* c1545: 군수공장지대 — 건물 크기 셋 (특대 · 중 · 소): 네 구역 중 한 곳은 특대 1채, 나머지 세 곳은 중 1채 + 소 1채. 빈 땅은 줄 그은 적치장 (연료 · 탄약 · 유도탄 · 포 부품 · 기계 부품 · 정비 장비) + 낱개 몇 개 */",
    "    const PD = " + PD + ";   // 밖에 놓는 사물 [부딪힘 반지름, 그림 폭]",
    "    const SZ = { L: [8.6, 9.6, 6.6, 7.6], M: [5.0, 5.8, 4.2, 4.8], S: [3.7, 4.2, 3.3, 3.8] };   // 건물 [가로 최소, 최대, 세로 최소, 최대] — 특대 · 중 · 소",
    "    const KIND = [['fdrum', 'fdrum', 'fdrum', 'fdrum', 'fdrum', 'jerry'], ['shells', 'shells', 'ammo', 'ammo', 'ammo'], ['missile', 'missile'], ['barrels', 'turretp', 'gearp'], ['plates', 'engine', 'gearp', 'reel', 'crate'], ['gen', 'weld', 'toolc', 'reel', 'jerry']];   // 적치장 종류 — 연료 · 탄약 · 유도탄 · 포 부품 · 기계 부품 · 정비 장비",
    "    const LOOSE = ['cone', 'cone', 'hbar', 'hbar', 'fdrum', 'jerry', 'crate'], hit = (a, c, m) => a[0] < c[2] + m && a[2] > c[0] - m && a[1] < c[3] + m && a[3] > c[1] - m, big = Math.floor(R() * 4); let zi = 0, kq = [];",
    "    for (const k in PD) M.pr[k] = PD[k][0]; M.pads = [];",
    "    for (const sx of [-1, 1]) for (const sz of [-1, 1]) {",
    "      hill(sx * W, sz * Q, sx * (L + PAD), sz * (L + PAD)); hill(sx * Q, sz * W, sx * (L + PAD), sz * Q);",
    "      const K = zi++ === big ? ['L'] : ['M', 'S']; let put = [];",
    "      for (let tr = 0; tr < 80; tr++) {            // 건물 — 서로 · 구역 가장자리와 띄운다",
    "        put = [];",
    "        for (const t of K) for (let k = 0; k < 200; k++) {",
    "          const q = SZ[t]; let w = rr(q[0], q[1]), d = rr(q[2], q[3]); if (R() < 0.5) [w, d] = [d, w];",
    "          const mu = S - 1.5 - w, mv = S - 1.5 - d; let u0 = rr(1.3, mu), v0 = rr(1.3, mv);   // 길 쪽 1.3칸 · 산 쪽 1.5칸을 비운다",
    "          if (t === 'L') { const e = R() < 0.5; if (w > d) v0 = e ? rr(1.3, 1.9) : rr(mv - 0.5, mv); else u0 = e ? rr(1.3, 1.9) : rr(mu - 0.5, mu); }   // 특대는 한쪽으로 붙여서 적치장 자리를 남긴다",
    "          if (put.some((p) => u0 < p.u1 + 1.8 && u0 + w > p.u0 - 1.8 && v0 < p.v1 + 1.8 && v0 + d > p.v0 - 1.8)) continue;   // 건물 사이 1.8칸",
    "          put.push({ u0, v0, u1: u0 + w, v1: v0 + d, t: 'house' }); break;",
    "        }",
    "        if (put.length >= (tr < 60 ? K.length : 1)) break;   // 다 들어갈 때까지 다시 놓아 본다",
    "      }",
]) + "\n" + DOOR_NEW + "\n".join([
    "      const front = put.map((p) => { const cu = (p.u0 + p.u1) / 2, cv = (p.v0 + p.v1) / 2; return p.dk === 'u-' ? [p.u0 - 2.6, cv - 1.6, p.u0, cv + 1.6] : p.dk === 'u+' ? [p.u1, cv - 1.6, p.u1 + 2.6, cv + 1.6] : p.dk === 'v-' ? [cu - 1.6, p.v0 - 2.6, cu + 1.6, p.v0] : [cu - 1.6, p.v1, cu + 1.6, p.v1 + 2.6]; });   // 문 앞 — 비워 둔다",
    "      const pads = [], pp = [];",
    "      for (let i = 0; i < 2; i++) for (let k = 0; k < 300; k++) {   // 적치장 2칸 (3 × 2.4칸) — 건물 · 문 앞 · 서로와 띄운다. 자리가 없으면 덜 놓는다",
    "        const h = R() < 0.5, pw = h ? 3 : 2.4, pd = h ? 2.4 : 3, u0 = rr(0.5, S - 0.7 - pw), v0 = rr(0.5, S - 0.7 - pd), r = [u0, v0, u0 + pw, v0 + pd];",
    "        if (put.some((p) => hit(r, [p.u0, p.v0, p.u1, p.v1], 1)) || front.some((f) => hit(r, f, 0.1)) || pads.some((q) => hit(r, q, 0.9))) continue;",
    "        pads.push(r); break;",
    "      }",
    "      for (const r of pads) {                      // 칸 안 — 그 종류 물건을 줄 맞춰서 (화면 위쪽 줄부터 · 가운데 정렬 · 칸에 안 들어가는 줄은 뺀다)",
    "        const x0 = sx > 0 ? W + r[0] : -(W + r[2]), x1 = sx > 0 ? W + r[2] : -(W + r[0]), z0 = sz > 0 ? W + r[1] : -(W + r[3]), z1 = sz > 0 ? W + r[3] : -(W + r[1]), rowsL = [];",
    "        if (!kq.length) { kq = KIND.map((q, i) => i); for (let i = kq.length - 1; i > 0; i--) { const j = Math.floor(R() * (i + 1)); [kq[i], kq[j]] = [kq[j], kq[i]]; } }   // 여섯 종류를 돌아가며 (다 쓰면 다시 섞는다)",
    "        const kd = kq.pop(), T = KIND[kd], wd = (t) => Math.max(2 * PD[t][0], PD[t][1]);",
    "        for (let i = 0; i < T.length;) { const row = []; let ws = 0; for (; i < T.length; i++) { const ww = wd(T[i]); if (row.length && ws + 0.1 + ww > x1 - x0 - 0.3 + 1e-6) break; ws += (row.length ? 0.1 : 0) + ww; row.push(T[i]); } rowsL.push([row, ws, Math.max(...row.map((t) => 2 * PD[t][0]))]); }",
    "        while (rowsL.length > 1 && rowsL.reduce((a, q) => a + q[2], 0) > z1 - z0 + 1e-6) rowsL.pop();",
    "        const n = rowsL.length, tot = rowsL.reduce((a, q) => a + q[2], 0), g = Math.max(0, Math.min(0.14, (z1 - z0 - 0.2 - tot) / Math.max(1, n - 1))); let z = z0 + (z1 - z0 - tot - g * (n - 1)) / 2;",
    "        for (const [row, ws, rh] of rowsL) { let x = (x0 + x1) / 2 - ws / 2; for (const t of row) { const ww = wd(t); M.props.push([t, x + ww / 2, z + rh / 2]); x += ww + 0.1; } z += rh + g; }",
    "        M.pads.push([x0, z0, x1, z1, kd]);",
    "      }",
    "      const lo = Array.from({ length: 2 + Math.floor(R() * 2) }, () => LOOSE[Math.floor(R() * LOOSE.length)]); if (R() < 0.5) lo.unshift('forklift');",
    "      for (const t of lo) for (let k = 0; k < 80; k++) {   // 낱개 2~3개 — 고깔 · 안전 가림막 · 연료통 · 제리캔 · 나무 상자 (+ 두 구역에 한 대꼴로 지게차 — 적치장 옆에)",
    "        const r = PD[t][0]; let u = rr(0.9, S - 0.9), v = rr(0.9, S - 0.9);",
    "        if (t === 'forklift' && pads.length && k < 50) { const q = pads[Math.floor(R() * pads.length)], sd = Math.floor(R() * 4); u = sd < 2 ? (sd ? q[2] + 1.3 : q[0] - 1.3) : rr(q[0], q[2]); v = sd < 2 ? rr(q[1], q[3]) : (sd > 2 ? q[3] + 1.3 : q[1] - 1.3); if (u < 0.9 || u > S - 0.9 || v < 0.9 || v > S - 0.9) continue; }",
    "        const c = [u - r, v - r, u + r, v + r];",
    "        if (put.some((p) => hit(c, [p.u0, p.v0, p.u1, p.v1], 1.4)) || front.some((f) => hit(c, f, 0)) || pads.some((q) => hit(c, q, 0.45)) || pp.some((q) => Math.hypot(q[0] - u, q[1] - v) < 1.7 + r)) continue;",
    "        pp.push([u, v]); M.props.push([t, sx * (W + u), sz * (W + v)]); break;",
    "      }",
    "    }",
]) + "\n"
rep(OLD_ZONE, NEW_ZONE)
a = "    { const H = b.map((q, i) => [q, i]).filter(([q]) => q.t === 'house'), n = Math.max(1, Math.round(H.length / 4));"
rep(a, "    { const HA = b.map((q, i) => [q, i]).filter(([q]) => q.t === 'house'), H = HA.filter(([q]) => q.w * q.d >= 19) /* c1545: 철창은 중 · 특대에만 (소는 너무 작다) — 수는 전처럼 집 4채 중 1채 */, n = Math.max(1, Math.round(HA.length / 4));")


# ── 4. 건물 안 — 전의 창고 물건 (팰릿 · 상자 · 드럼통) 을 다 빼고 크기별 정비 · 조립 시설로 ─────────────
OLD_IN = between("      case 'house': if (CH_TYPEC) { const q = Math.min(1, W * H / 30), Q = (a, b) => Math.max(1, Math.round(N(a, b) * q));", "scatter('box', Q(1, 3)); break; }")
NEW_IN = "\n".join([
    "      case 'house': if (CH_TYPEC) {   /* c1545: 군수공장지대 — 건물 크기에 맞는 시설. 소 = 무기고 · 공구실 · 발전실 / 중 = 정비소 · 무기고 · 부품 창고 / 특대 = 조립동 (컨베이어 줄 + 프레스 + 로봇 팔 · 조립 중인 차체 · 둘레에 작업대와 설비). 여기서 놓은 것은 솎아 내지 않는다 (수를 여기서 정한다) */",
    "        const ar = (S.x1 - S.x0) * (S.z1 - S.z0), v3 = Math.floor(Math.random() * 3), i0 = chFurnPlan.length;",
    "        const drop = (type, n, aisle = 0.9) => { const D = CH_SLAB[type]; let done = 0; for (let t = 0; t < 40 * n && done < n; t++) { const h = (W >= H) === (Math.random() < 0.8) ? 0 : 1, hx = (h ? D.W : D.L) / 2 + 0.5, hz = (h ? D.L : D.W) / 2 + 0.5; if (W < 2 * hx || H < 2 * hz) continue; if (slab(type, rand(I.x0 + hx, I.x1 - hx), rand(I.z0 + hz, I.z1 - hz), h, aisle)) done++; } return done; };   // 네모를 안쪽 아무 데나 (긴 쪽을 방의 긴 쪽에 맞춰서)",
    "        const line = (type, nMax) => {             // 방의 긴 쪽으로 이어 붙인 줄 — 들어갈 자리를 다 훑어서: 길게 > 줄 끝에 프레스 자리 (pa) 가 있게 > 한쪽 벽에서 30% 쯤 (반대쪽을 넓게 비운다)",
    "          const D = CH_SLAB[type], ax = W >= H, A0 = ax ? I.x0 : I.z0, A1 = ax ? I.x1 : I.z1, B0 = ax ? I.z0 : I.x0, B1 = ax ? I.z1 : I.x1, bx = (a0, n, b) => ax ? [a0, b - D.W / 2, a0 + n * D.L, b + D.W / 2] : [b - D.W / 2, a0, b + D.W / 2, a0 + n * D.L], px = (a, b) => ax ? [a - 0.6, b - 0.6, a + 0.6, b + 0.6] : [b - 0.6, a - 0.6, b + 0.6, a + 0.6]; let best = null;",
    "          for (let n = nMax; n >= 1 && !best; n--) { const C = [];",
    "            for (let b = B0 + 0.55; b <= B1 - 0.55 + 1e-6; b += 0.2) { const fb = (b - B0) / (B1 - B0), off = Math.min(Math.abs(fb - 0.3), Math.abs(fb - 0.7));",
    "              for (let a0 = A0 + 0.6; a0 + n * D.L <= A1 - 0.6 + 1e-6; a0 += 0.1) { if (!free(bx(a0, n, b), 0.5)) continue; const hd = free(px(a0 - 0.75, b), 0.05), tl = free(px(a0 + n * D.L + 0.75, b), 0.05); C.push({ n, b, a0, pa: hd ? a0 - 0.75 : tl ? a0 + n * D.L + 0.75 : null, sc: (hd || tl ? 0 : 1) + off, sg: fb < 0.5 ? -1 : 1 }); } }",
    "            if (C.length) { const m = Math.min(...C.map((q) => q.sc)), T = C.filter((q) => q.sc <= m + 0.02); best = T[Math.floor(T.length / 2)]; } }",
    "          if (!best) return null; const { n, b, a0 } = best;",
    "          for (let i = 0; i < n; i++) { const a = a0 + (i + 0.5) * D.L, x = ax ? a : b, z = ax ? b : a; occ.push(slabBox(type, x, z, ax ? 0 : 1)); chFurnPlan.push({ S, slab: true, type, x, z, h: ax ? 0 : 1, dep: null }); }",
    "          return { ax, a0, b, n, L: D.L, W: D.W, sg: best.sg, pa: best.pa };   // sg = 가까운 벽 쪽",
    "        };",
    "        const snug = (ty) => { const r = CH_PROP[ty].r, d = r + 0.17, C = []; for (let a = J.x0 + r + 0.02; a <= J.x1 - r - 0.02; a += 0.15) C.push([a, S.z0 + d], [a, S.z1 - d]); for (let a = J.z0 + r + 0.02; a <= J.z1 - r - 0.02; a += 0.15) C.push([S.x0 + d, a], [S.x1 - d, a]); for (const [x, z] of chTcShuf(C)) if (prop(ty, x, z, 0.05)) return 1; return 0; };   // 벽에 바짝 — 둘레를 다 훑는다 (좁은 틈)",
    "        const fill = (types, n) => { const L = chTcShuf(types.slice()), cn = {}; for (let t = 0; t < 4 * L.length && chFurnPlan.length - i0 < n; t++) { const ty = L[t % L.length]; if ((cn[ty] || 0) >= 2) continue; if ((Math.random() < 0.5 ? wall('prop', ty, 1, 0.06) || scatter(ty, 1, 0.1) : scatter(ty, 1, 0.1) || wall('prop', ty, 1, 0.06)) || snug(ty)) cn[ty] = (cn[ty] || 0) + 1; } };   // 작은 것을 돌아가며 n개까지 채운다 (한 종류 2개까지 · 자리가 없으면 덜 놓인다 — 문이 둘이거나 철창 · 보물상자가 있는 방)",
    "        if (ar < 19) {                               // 소 — 문 앞을 비우면 벽 한두 쪽뿐이라 3개까지",
    "          if (v3 === 0) { wall('prop', 'wrack', 1, 0.06); fill(['ammo', 'shells', 'jerry'], 3); }   // 무기고",
    "          else if (v3 === 1) { wall('slab', 'wbench', 1, 0.3); fill(['toolc', 'weld', 'fdrum', 'jerry'], 3); }   // 공구실",
    "          else { wall('prop', 'gen', 1, 0.06); wall('prop', 'ctrl', 1, 0.06); fill(['fdrum', 'reel', 'jerry'], 3); }   // 발전실",
    "        } else if (ar < 45) {                        // 중 — 7~8개까지 (큰 것부터 놓는다)",
    "          if (v3 === 0) { wall('prop', 'lathe', 1, 0.15); scatter('engine', 1, 0.25); wall('slab', 'wbench', N(1, 2), 0.6); wall('prop', 'toolc', 1, 0.1); if (P(0.6)) wall('prop', 'ctrl', 1, 0.15); fill(['gearp', 'fdrum', 'weld', 'jerry'], 7); }   // 정비소",
    "          else if (v3 === 1) { wall('prop', 'wrack', 2, 0.1); drop('spal', 1, 0.5); wall('slab', 'prack', 1, 0.6); fill(['ammo', 'shells', 'ammo', 'jerry'], 8); }   // 무기고",
    "          else { scatter(P(0.5) ? 'plates' : 'barrels', 1, 0.25); wall('slab', 'prack', N(1, 2), 0.6); drop('pstack', 1, 0.5); fill(['gearp', 'reel', 'crate', 'ammo'], 8); }   // 부품 창고",
    "        } else {                                     // 특대 — 조립동 (20개까지)",
    "          const ln = line('conv', 3), at = (a, b) => ln.ax ? [a, b] : [b, a];",
    "          if (ln) { if (ln.pa !== null) { const [x, z] = at(ln.pa, ln.b); prop('press', x, z, 0.05); }   // 줄 끝에 프레스",
    "            for (let i = 0; i < ln.n; i++) { const a = ln.a0 + (i + 0.5) * ln.L; for (const s2 of [ln.sg, -ln.sg]) { const [x, z] = at(a, ln.b + s2 * (ln.W / 2 + 0.6)); if (prop('robarm', x, z, 0.05)) break; } }   // 컨베이어마다 로봇 팔 하나 (벽 쪽에 — 반대쪽은 차체 자리)",
    "            const hb = ln.b - ln.sg * (ln.W / 2 + 0.5 + CH_SLAB.hull.W / 2), hn = P(0.5) ? 2 : 1, c0 = ln.a0 + ln.n * ln.L / 2; let got = 0;   // 조립 중인 차체 — 줄 옆 넓은 쪽에 줄과 나란히",
    "            for (const o of hn > 1 ? [-1.6, 1.6] : P(0.5) ? [-0.8, 0.8, 0] : [0.8, -0.8, 0]) { if (got >= hn) break; const [x, z] = at(c0 + o, hb); if (slab('hull', x, z, ln.ax ? 0 : 1, 0.45)) got++; }",
    "            if (!got) drop('hull', 1, 0.8); } else drop('hull', 1, 0.8);",
    "          scatter('mech', 1, 0.3); scatter('turretp', 1, 0.3); scatter('engine', 1, 0.3);   // 정비 중인 로봇 · 포탑 · 엔진",
    "          wall('slab', 'wbench', 2, 0.6); wall('slab', 'prack', 2, 0.6); wall('prop', 'lathe', 1, 0.15); wall('prop', 'ctrl', 1, 0.15); if (P(0.7)) wall('prop', 'gen', 1, 0.15); wall('prop', 'toolc', N(1, 2), 0.1); wall('prop', 'wrack', 1, 0.1);",
    "          fill(['weld', 'gearp', 'ammo', 'crate', 'shells', 'fdrum'], 20);",
    "        }",
    "        for (let i = i0; i < chFurnPlan.length; i++) chFurnPlan[i].keep = true;",
    "        break; }",
])
rep(OLD_IN, NEW_IN)
# 솎아 낼 때 keep (타입 C 건물 안 — 수를 배치에서 정한다) 은 안 뺀다
a = "const P = chFurnPlan, want = Math.round(P.filter((e) => !e.box).length * (1 - 0.8 * 0.75))"
rep(a, "const P = chFurnPlan, want = Math.round(P.filter((e) => !e.box && !e.keep /* c1545 */).length * (1 - 0.8 * 0.75))")
a = "const e = P[i]; if (e.cut || e.box) continue;"
rep(a, "const e = P[i]; if (e.cut || e.box || e.keep /* c1545: 타입 C 건물 안은 안 뺀다 */) continue;")

# ── 5. 건물 안 인원 — 건물 넓이에 비례 (맵 전체 수는 전과 비슷하게 · 건물마다 적어도 1명) ─────────────
a = "if (B.type === 'house') { const h = k / 2; k = Math.floor(h) + (Math.random() < h % 1 ? 1 : 0); } /* c1533: 집 안 인원 절반 */ for (let i = 0; i < k; i++) inPut(B, type); } continue; }"
rep(a, "if (B.type === 'house') { const h = k / 2 * (B.x1 - B.x0) * (B.z1 - B.z0) / 28 /* c1545: 건물 넓이에 비례 (소 2 · 중 3 · 특대 8명쯤) */; k = Math.floor(h) + (Math.random() < h % 1 ? 1 : 0); } /* c1533: 집 안 인원 절반 */ for (let i = 0; i < k; i++) inPut(B, type); got += k; } if (!got) inPut(B, 'attacker');   /* c1545: 빈 건물은 없다 */ continue; }")
a = "      if (B.type === 'store' || B.type === 'house' /* c1531: 집도 창고 인원 (빈집 없음) */) { for (const [type, lo, hi] of CH_INSIDE.store) {"
rep(a, "      if (B.type === 'store' || B.type === 'house' /* c1531: 집도 창고 인원 (빈집 없음) */) { let got = 0; for (const [type, lo, hi] of CH_INSIDE.store) {")

# ── 6. 지붕 — 군수공장 지붕 (골함석 맞배지붕 · 용마루 · 채광창 · 환기구 · 번호) ─────────────
a = "    buildings.forEach((B, i) => {\n      if (B.type === 'hill') return;\n      B.roof.material = flatMat(B.gas ? 0x6e1d17 : B.type === 'house' ? CH_HOUSE_ROOF[i % CH_HOUSE_ROOF.length]"
ROOF = "\n".join([
    "    let chTcRoofN = 0;",
    "    const chTcRoof = (B) => {                  /* c1545: 군수공장지대 지붕 — 골함석 맞배지붕. 긴 쪽으로 용마루 · 환기구, 두 지붕면에 채광창 (소는 없음), 특대는 양 끝에 안전띠, 귀퉁이에 건물 번호 */",
    "      const PX = 44, w = B.x1 - B.x0 - WALL, d = B.z1 - B.z0 - WALL, cw = Math.round(w * PX), ch = Math.round(d * PX), c = document.createElement('canvas'), n = chTcRoofN++; c.width = cw; c.height = ch;",
    "      const g = c.getContext('2d'), hz = w >= d, Lg = hz ? cw : ch, Sh = hz ? ch : cw, big = w * d > 42, sm = w * d < 17;",
    "      if (!hz) { g.translate(cw, 0); g.rotate(Math.PI / 2); }   // 긴 쪽을 가로로 놓고 그린다",
    "      g.fillStyle = ['#30363b', '#343a2e', '#3a3632'][n % 3]; g.fillRect(0, 0, Lg, Sh);",
    "      g.fillStyle = 'rgba(255, 255, 255, 0.06)'; g.fillRect(0, 0, Lg, Sh / 2); g.fillStyle = 'rgba(0, 0, 0, 0.14)'; g.fillRect(0, Sh / 2, Lg, Sh / 2);   // 두 지붕면 — 빛 받는 쪽 · 그늘 쪽",
    "      for (let x = 0; x < Lg; x += 7) { g.fillStyle = 'rgba(0, 0, 0, 0.16)'; g.fillRect(x, 0, 1.5, Sh); g.fillStyle = 'rgba(255, 255, 255, 0.05)'; g.fillRect(x + 3, 0, 1.5, Sh); }   // 골함석 골",
    "      for (let x = PX * 1.2; x < Lg - 8; x += PX * 1.2) { g.fillStyle = 'rgba(0, 0, 0, 0.3)'; g.fillRect(x, 0, 2, Sh); }   // 판 이음",
    "      if (!sm) for (const fy of [0.26, 0.74]) for (let i = 0, x = PX * 0.6; x < Lg - PX * 0.5; x += PX * 1.2, i++) { if (!(i % 2)) continue; const pw = PX * 0.8, ph = Math.min(PX * 0.5, Sh * 0.16), y = Sh * fy;   // 채광창 — 한 칸 걸러 하나",
    "        g.fillStyle = '#14181c'; g.fillRect(x - pw / 2 - 2, y - ph / 2 - 2, pw + 4, ph + 4); g.fillStyle = '#5f7d8c'; g.fillRect(x - pw / 2, y - ph / 2, pw, ph); g.fillStyle = 'rgba(255, 255, 255, 0.22)'; g.fillRect(x - pw / 2, y - ph / 2, pw, ph * 0.35); }",
    "      g.fillStyle = '#14181c'; g.fillRect(0, Sh / 2 - 5, Lg, 10); g.fillStyle = '#6a737b'; g.fillRect(0, Sh / 2 - 3, Lg, 6); g.fillStyle = 'rgba(255, 255, 255, 0.25)'; g.fillRect(0, Sh / 2 - 3, Lg, 2);   // 용마루",
    "      for (let i = 0, nv = sm ? 1 : big ? 4 : 2; i < nv; i++) { const x = Lg * (i + 1) / (nv + 1), y = Sh / 2, r = PX * 0.24;   // 환기구 (둥근 팬)",
    "        g.beginPath(); g.arc(x, y, r + 2.5, 0, 7); g.fillStyle = '#14181c'; g.fill(); g.beginPath(); g.arc(x, y, r, 0, 7); g.fillStyle = '#8a939b'; g.fill();",
    "        g.strokeStyle = '#3a4046'; g.lineWidth = 2; for (let k = 0; k < 4; k++) { g.beginPath(); g.moveTo(x, y); g.lineTo(x + Math.cos(k * 1.5708 + 0.5) * r, y + Math.sin(k * 1.5708 + 0.5) * r); g.stroke(); } g.beginPath(); g.arc(x, y, r * 0.3, 0, 7); g.fillStyle = '#3a4046'; g.fill(); }",
    "      if (big) for (const x0 of [5, Lg - 15]) { g.save(); g.beginPath(); g.rect(x0, 5, 10, Sh - 10); g.clip(); g.fillStyle = '#14181c'; g.fillRect(x0, 0, 10, Sh); g.fillStyle = '#d9a514'; for (let y = -20; y < Sh + 20; y += 18) { g.beginPath(); g.moveTo(x0, y); g.lineTo(x0 + 10, y + 10); g.lineTo(x0 + 10, y + 19); g.lineTo(x0, y + 9); g.fill(); } g.restore(); }   // 특대 — 양 끝 안전띠",
    "      g.strokeStyle = '#111417'; g.lineWidth = 6; g.strokeRect(3, 3, Lg - 6, Sh - 6); g.strokeStyle = 'rgba(255, 255, 255, 0.1)'; g.lineWidth = 1.5; g.strokeRect(7, 7, Lg - 14, Sh - 14);   // 처마 테두리",
    "      g.setTransform(1, 0, 0, 1, 0, 0); { const fs = big ? 34 : sm ? 20 : 26, tx = String(n + 1).padStart(2, '0'); g.font = 'bold ' + fs + 'px sans-serif'; g.textBaseline = 'alphabetic'; const tw = g.measureText(tx).width;   // 건물 번호 (왼쪽 아래)",
    "        g.fillStyle = 'rgba(17, 20, 23, 0.82)'; g.fillRect(12, ch - 14 - fs, tw + 12, fs + 4); g.fillStyle = 'rgba(232, 235, 224, 0.9)'; g.fillText(tx, 18, ch - 16); }",
    "      const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return new THREE.MeshBasicMaterial({ map: t, transparent: true, depthTest: false, depthWrite: false });",
    "    };",
])
rep(a, ROOF + "\n    buildings.forEach((B, i) => {\n      if (B.type === 'hill') return;\n      B.roof.material = CH_TYPEC && B.type === 'house' ? chTcRoof(B) : flatMat(B.gas ? 0x6e1d17 : B.type === 'house' ? CH_HOUSE_ROOF[i % CH_HOUSE_ROOF.length]")


# 보물상자 · 철창 둘레 비우는 폭 — 타입 C 건물 안은 좁게 (상자 0.6 → 0.15칸 · 철창 0.55 → 0.2칸: 그런 건물도 벽 쪽에 설비가 들어가게. 철창 문 앞은 따로 비운다)
a = "if (sf && !sf.dead && (sf.room || T) === S) keep.push([sf.foot.x - sf.r - 0.6, sf.foot.z - sf.r - 0.6, sf.foot.x + sf.r + 0.6, sf.foot.z + sf.r + 0.6]);"
rep(a, "if (sf && !sf.dead && (sf.room || T) === S) { const m = CH_TYPEC ? 0.15 /* c1545 */ : 0.6; keep.push([sf.foot.x - sf.r - m, sf.foot.z - sf.r - m, sf.foot.x + sf.r + m, sf.foot.z + sf.r + m]); }")

a = 'for (const R of S.rooms || []) keep.push([R.x0 - 0.55, R.z0 - 0.55, R.x1 + 0.55, R.z1 + 0.55]);'
rep(a, "for (const R of S.rooms || []) { const m = CH_TYPEC ? 0.2 /* c1545 */ : 0.55; keep.push([R.x0 - m, R.z0 - m, R.x1 + m, R.z1 + m]); }")

# 보물상자와 철창 — 건물이 작아져서 둘이 겹쳐 놓이곤 했다. 철창이 있는 중 건물에는 상자를 안 넣고 (들어갈 자리가 없다), 특대는 철창과 그 문 앞을 피해서 놓는다
a = "for (const B of buildings) { B.safe = null; if (B.type === 'house' || B.type === 'store') Z[(B.x0 + B.x1 > 0 ? 2 : 0) + (B.z0 + B.z1 > 0 ? 1 : 0)].push(B); }"
rep(a, "for (const B of buildings) { B.safe = null; if ((B.type === 'house' || B.type === 'store') && !((B.rooms || []).length && (B.x1 - B.x0) * (B.z1 - B.z0) < 45) /* c1545: 철창이 있는 중 건물은 뺀다 */) Z[(B.x0 + B.x1 > 0 ? 2 : 0) + (B.z0 + B.z1 > 0 ? 1 : 0)].push(B); }")
a = ': [[rand(S.x0 + 2, S.x1 - 2), rand(S.z0 + 2, S.z1 - 2)]];   // 첫 마을 건물은 안 아무 자리 (v232)'
rep(a, ": [CH_TYPEC && (S.rooms || []).length ? chTcSafeAt(S) /* c1545 */ : [rand(S.x0 + 2, S.x1 - 2), rand(S.z0 + 2, S.z1 - 2)]];   // 첫 마을 건물은 안 아무 자리 (v232)")
a = '  function chTcSafes() {'
rep(a, "  function chTcSafeAt(S) {                    // c1545: 철창이 있는 건물의 상자 자리 — 철창과 그 문 앞 (2.4칸) 을 피해서. 다 못 피하면 가장 먼 자리\n    let best = null, bc = -1e9; for (let t = 0; t < 80 && bc < 2.4; t++) { const x = rand(S.x0 + 2, S.x1 - 2), z = rand(S.z0 + 2, S.z1 - 2), c = Math.min(...S.rooms.map((R) => Math.max(R.x0 - x, x - R.x1, R.z0 - z, z - R.z1))); if (c > bc) { bc = c; best = [x, z]; } }\n    return best;\n  }\n" + a)

# 건물 옆에 세워 두던 민간 차 (집 앞 한두 대) — 군수공장지대에는 안 세운다 (적치장 · 지게차가 그 자리를 채운다)
a = "      if (B.parent || B.type !== 'house') continue;\n      const r = Math.random(), n = r < 0.16 ? 2 : r < 0.72 ? 1 : 0; if (!n) continue;"
rep(a, a.replace("B.type !== 'house')", "B.type !== 'house' || CH_TYPEC /* c1545 */)"))

pathlib.Path('c1545_patch.py').write_text('C1545_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
