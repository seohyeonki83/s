# c1739: 자동차 테스트 — 눕힌 3D 창고 4채 (각도 다르게) · 안에 들어가면 앞쪽 벽 꺼짐 · 지붕 · 문 · 벽 부서짐은 본편 그대로
import io
S = io.open('c1738.mjs', encoding='utf-8').read(); R = []
def rep(o, n):
    global S
    assert S.count(o) == 1, (S.count(o), o[:110]); S = S.replace(o, n); R.append((o, n))
# 모서리 선 긋기를 따로 빼서 차와 건물이 같이 쓴다
a = S.index("    const G = new THREE.BufferGeometry(); G.setAttribute('position', new THREE.Float32BufferAttribute(a, 3)); G.setAttribute('pb'")
b = S.index("L.frustumCulled = false; L.ctO = 0.1; body.add(L);\n  }\n", a); old = S[a:b]
E0 = "a = [], b = [], c = [], ix = [];\n"
eloop = "    E.forEach(([p, q], n) => { for (const k of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) { a.push(...p); b.push(...q); c.push(...k); } const o = n * 4; ix.push(o, o + 1, o + 2, o, o + 2, o + 3); });\n"
rep(eloop + old + "L.frustumCulled = false; L.ctO = 0.1; body.add(L);\n  }\n", "    const L = chCtEdge(E, I.w * I.in2); L.ctO = 0.1; body.add(L);\n  }\n")
rep("K.w[i] * s], " + E0, "K.w[i] * s];\n")
edge = "  function chCtEdge(E, hw) {   // c1739: 선분들 [[점, 점]] → 화면에서 굵기가 늘 같은 선 (차 · 건물 같이)\n    const I = CH_CT_INK, col = new THREE.Color(I.col), a = [], b = [], c = [], ix = [];\n" + eloop + old.replace("value: I.w * I.in2", "value: hw") + "L.frustumCulled = false; return L;\n  }\n"
rep("  function chCtInk(body, K, all) {", edge + r"""  // ── c1739: 눕힌 3D 창고 — 어느 각도로든 돌려 놓는다. 부딪힘 · 시야 · 문 · 벽 · 지붕 규칙은 본편 건물과 같다 (buildings 목록에 넣는다) ──
  const CH_CT_H = { L: 7.4, W: 5.4, h: 1.9, rise: 1, over: 0.28, fas: 0.24, door: 2.6, dh: 1.5, seg: 2.4, px: 90, front: 0.06 };   // 길이 · 폭 · 벽 높이 · 지붕 높이 · 처마 · 지붕 두께 · 문 폭 · 문 높이 · 벽 토막 · 그림 촘촘함 · 이보다 우리 쪽을 보면 앞쪽 벽
  const CH_CT_HAT = [[1, -11.5, 65], [12.2, 1, 155], [-12.2, -0.5, 20], [-1, 14.8, -50]];   // 자리 x · z · 문이 보는 쪽 (도 — 0 = 오른쪽, 90 = 우리 쪽)
  const CH_CT_HC = { wall: ['#f3e7d0', '#b7a08a'], trim: ['#4c5874', '#351e2b'], roof: ['#5b8db8', '#335a84'], seam: ['#4b7ba6', '#294b70'], glass: ['#a8d3f2', '#5c93c4'], door: ['#f2ab3c', '#c4761f'], slat: ['#d98d26', '#9c5a17'], inn: ['#cbb497', '#8f765f'], wood: ['#cf9455', '#94602f'], bar: ['#a96f37', '#6e4421'], floor: '#8b8882', line: '#e3b64a' };
  function chCtHouse([X, Z, deg]) {
    const H = CH_CT_H, I = CH_CT_INK, T = WALL / 2, th = deg * Math.PI / 180, ct = Math.cos(th), sn = Math.sin(th), hl = H.L / 2, hw = H.W / 2, LV = CH_CT_LV;
    const W2 = (x, z) => [X + x * ct - z * sn, Z + x * sn + z * ct], lk = (nx, ny, nz) => Math.max(0, Math.min(1, ((nx * ct - nz * sn) * LV.x + ny * LV.y + (nx * sn + nz * ct) * LV.z) / LV.y));   // 건물 자리 → 땅 자리 · 이 면이 빛 받는 정도
    const mix = (n, k) => { const [p, q] = CH_CT_HC[n].map((s) => parseInt(s.slice(1), 16)); return 'rgb(' + [16, 8, 0].map((s) => Math.round((q >> s & 255) + ((p >> s & 255) - (q >> s & 255)) * k)).join() + ')'; };
    const g = new THREE.Group(), rot = new THREE.Group(); g.matrixAutoUpdate = false; g.matrix.set(1, UP.x, 0, X, 0, UP.y, 0, 0.01, 0, UP.z, 1, Z, 0, 0, 0, 1); rot.rotation.y = -th; g.add(rot); scene.add(g);
    const tex = (w, h, f) => { const c = document.createElement('canvas'); c.width = Math.round(w * H.px); c.height = Math.round(h * H.px); const q = c.getContext('2d'); q.setTransform(c.width / w, 0, 0, -c.height / h, 0, c.height); f((x, y, a, b, col) => { q.fillStyle = col; q.fillRect(x, y, a, b); }, q); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = renderer.capabilities.getMaxAnisotropy(); return t; };
    const mat = (o) => new THREE.MeshBasicMaterial(Object.assign({ transparent: true, side: THREE.DoubleSide }, o));
    const poly = (to, P, m, uv) => { const G = new THREE.BufferGeometry(); G.setAttribute('position', new THREE.Float32BufferAttribute(P.flat(), 3)); if (uv) G.setAttribute('uv', new THREE.Float32BufferAttribute(uv.flat(), 2)); G.setIndex(P.length === 3 ? [0, 1, 2] : [0, 1, 2, 0, 2, 3]); const o = new THREE.Mesh(G, m); o.frustumCulled = false; to.add(o); return o; };
    const ink = (to, E) => { const m = chCtEdge(E, I.w * 0.5); m.ctO = 0.01; to.add(m); return m; };
    const crate = (r, x, y, s, k) => { r(x, y, s, s * 0.8, mix('bar', k)); r(x + 0.05, y + 0.05, s - 0.1, s * 0.8 - 0.1, mix('wood', k)); r(x, y + s * 0.4 - 0.03, s, 0.06, mix('bar', k)); };
    const B = { ct: true, type: 'store', x0: Infinity, z0: Infinity, x1: -Infinity, z1: -Infinity, kinds: {}, doors: [], locks: [], walls: [], wos: [], faces: {}, side: false, block: -1, zone: 0, local: -1, sightW: [], sightC: [], inner: [], fs: [], fp: [], everOpen: false, tkCut: false };
    for (const [sx, sz] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) { const [x, z] = W2(sx * (hl + T), sz * (hw + T)); B.x0 = Math.min(B.x0, x); B.x1 = Math.max(B.x1, x); B.z0 = Math.min(B.z0, z); B.z1 = Math.max(B.z1, z); }
    B.ctIn = (x, z) => { const a = (x - X) * ct + (z - Z) * sn, b = -(x - X) * sn + (z - Z) * ct; return Math.abs(a) < hl && Math.abs(b) < hw; };
    // 바닥 — 콘크리트 · 노란 안전선
    { const t = tex(H.L, H.W, (r) => { r(0, 0, H.L, H.W, CH_CT_HC.floor); for (const [x, y, w, h] of [[0.55, 0.55, H.L - 1.1, 0.08], [0.55, H.W - 0.63, H.L - 1.1, 0.08], [0.55, 0.55, 0.08, H.W - 1.1]]) r(x, y, w, h, CH_CT_HC.line); for (let x = 1.85; x < H.L; x += 1.85) r(x, 0, 0.03, H.W, 'rgba(40,36,40,0.16)'); });
      const m = new THREE.Mesh(new THREE.PlaneGeometry(H.L, H.W).rotateX(-Math.PI / 2), mat({ map: t, depthTest: false, depthWrite: false })); m.position.set(X, 0.004, Z); m.rotation.y = -th; m.renderOrder = -0.8; scene.add(m); }
    const strip = (x0, x1, z0, z1, m, ro) => { const [x, z] = W2((x0 + x1) / 2, (z0 + z1) / 2), o = new THREE.Mesh(new THREE.PlaneGeometry(x1 - x0, z1 - z0).rotateX(-Math.PI / 2), m); o.position.set(x, 0.012, z); o.rotation.y = -th; o.renderOrder = ro; scene.add(o); return o; }, inkM = mat({ color: I.col, depthTest: false, depthWrite: false });
    // 벽 네 면 — n = 바깥쪽, t = 벽을 따라가는 쪽
    const sides = [], topM = mat({ color: mix('wall', 1) }), piece = (S, a, b, y0, y1, ca, cb) => {   // 토막 하나 = 상자 (겉 · 안 · 위) + 선. ca / cb = 그 끝이 건물 모서리인가
      const G = new THREE.Group(), m = (a + b) / 2, at = (u, y, v) => [S.nx * v + S.tx * (u - m), y, S.nz * v + S.tz * (u - m)], a1 = a - (ca ? T : 0), b1 = b + (cb ? T : 0), a2 = a + (ca ? T : 0), b2 = b - (cb ? T : 0), D = S.len + 2 * T, uv = (u, y) => [(u + D / 2) / D, y / H.h];
      G.position.set(S.nx * S.d + S.tx * m, 0, S.nz * S.d + S.tz * m); rot.add(G);
      const Mo = mat({ map: S.out }), Mi = mat({ map: S.inn }), R = [[a1, y0], [b1, y0], [b1, y1], [a1, y1]], uvs = R.map(([u, y]) => uv(u, y));
      poly(G, R.map(([u, y]) => at(u, y, T)), Mo, uvs); poly(G, R.map(([u, y]) => at(u, y, -T)), Mi, uvs); poly(G, [at(a1, y1, T), at(b1, y1, T), at(b1, y1, -T), at(a1, y1, -T)], topM); if (y0 > 0) poly(G, [at(a, y0, T), at(b, y0, T), at(b, y0, -T), at(a, y0, -T)], mat({ color: mix('trim', 0) }));
      ink(G, [[at(a1, y1, T), at(b1, y1, T)], [at(a2, y1, -T), at(b2, y1, -T)], [at(a1, y0, T), at(b1, y0, T)], [at(a2, y0, -T), at(b2, y0, -T)]]);
      const P = { S, G, a, b, mats: [Mo, Mi], dead: false, ends: [[a1, -1, ca], [b1, 1, cb]].map(([u, s, c]) => { const cap = new THREE.Group(); G.add(cap); poly(cap, [at(u, y0, T), at(u, y0, -T), at(u, y1, -T), at(u, y1, T)], mat({ color: mix('wall', lk(S.tx * s, 0, S.tz * s)) })); ink(cap, [[at(u, y0, T), at(u, y1, T)], [at(u, y0, -T), at(u, y1, -T)], [at(u, y1, T), at(u, y1, -T)], [at(u, y0, T), at(u, y0, -T)]]); if (c) ink(G, [[at(u, y0, T), at(u, y1, T)]]); return { cap, nb: null }; }) };
      S.P.push(P); return P; };
    for (const [id, nx, nz, len, d] of [['e', 1, 0, H.W, hl], ['s', 0, 1, H.L, hw], ['w', -1, 0, H.W, hl], ['n', 0, -1, H.L, hw]]) {
      const S = { id, nx, nz, tx: -nz, tz: nx, len, d, P: [], front: nx * sn + nz * ct > H.front, fw: [nx * ct - nz * sn, nx * sn + nz * ct] }, D = len + 2 * T, k = lk(nx, 0, nz), ki = lk(-nx, 0, -nz); sides.push(S);
      S.out = tex(D, H.h, (r) => { r(0, 0, D, H.h, mix('wall', k)); for (let i = 1, n = Math.round(D / 0.62); i < n; i++) r(i * D / n - 0.02, 0, 0.04, H.h, mix('wall', k * 0.55)); r(0, 0, D, 0.3, mix('trim', k));   // 골판 줄 · 밑단
        if (id === 'n' || id === 's') for (const u of [-2, 0, 2]) { r(D / 2 + u - 0.55, 1.02, 1.1, 0.5, mix('trim', k)); r(D / 2 + u - 0.47, 1.1, 0.94, 0.34, mix('glass', k)); r(D / 2 + u - 0.03, 1.1, 0.06, 0.34, mix('trim', k)); } });   // 높은 창
      S.inn = tex(D, H.h, (r) => { r(0, 0, D, H.h, mix('inn', ki)); r(0, 0, D, 0.14, mix('trim', ki));
        if (id === 'w') { for (const y of [0.55, 1.2]) r(0.7, y, D - 1.4, 0.08, mix('trim', ki)); for (const x of [0.7, D / 2 - 0.04, D - 0.78]) r(x, 0, 0.08, 1.5, mix('trim', ki)); for (const [x, y, s] of [[0.95, 0.14, 0.5], [1.6, 0.14, 0.42], [3.2, 0.14, 0.5], [4.0, 0.14, 0.42], [1.2, 0.63, 0.55], [3.05, 0.63, 0.42], [3.7, 0.63, 0.6], [1.0, 1.28, 0.42], [1.75, 1.28, 0.5], [3.9, 1.28, 0.5]]) crate(r, x, y, s, ki); }   // 선반
        else if (id !== 'e') for (const u of [-2, 0, 2]) { r(D / 2 + u - 0.55, 1.02, 1.1, 0.5, mix('trim', ki)); r(D / 2 + u - 0.47, 1.1, 0.94, 0.34, mix('glass', 1)); r(D / 2 + u - 0.03, 1.1, 0.06, 0.34, mix('trim', ki)); } });
      const F = B.faces[id] = { wHit: new Map(), wN: 0, wNF: -1, meT: -9 }, seg = (p, q) => { const [ax, az] = W2(S.nx * d + S.tx * p, S.nz * d + S.tz * p), [bx, bz] = W2(S.nx * d + S.tx * q, S.nz * d + S.tz * q); return [ax, az, bx, bz]; };
      S.seg = seg; const h2 = H.door / 2;
      for (const [p, q] of id === 'e' ? [[-len / 2, -h2], [h2, len / 2]] : [[-len / 2, len / 2]]) { const n = Math.max(1, Math.round((q - p) / H.seg));
        for (let i = 0; i < n; i++) { const a = p + (q - p) * i / n, b = p + (q - p) * (i + 1) / n, P = piece(S, a, b, 0, H.h, a < -len / 2 + 1e-6, b > len / 2 - 1e-6), sg = seg(a, b), hp = MY_DAMAGE * 3.5 * chObjK() * CH_WALL_T.store * 0.75 * 1.2 * 1.25;   // 벽 체력 = 본편 창고 벽
          const o = { ct: P, F, kind: 'obj', type: 'wall', B, seg: sg, foot: new THREE.Vector3((sg[0] + sg[2]) / 2, 0, (sg[1] + sg[3]) / 2), hp, maxHp: hp, hpDisp: hp, dead: false, off: false, k: CH_WALL_T.store };
          P.o = o; sg.wo = o; B.walls.push(sg); B.wos.push(o); chWallObjs.push(o); P.base = strip(...(S.nx ? [S.nx * d - T, S.nx * d + T, Math.min(S.tz * a, S.tz * b), Math.max(S.tz * a, S.tz * b)] : [Math.min(S.tx * a, S.tx * b), Math.max(S.tx * a, S.tx * b), S.nz * d - T, S.nz * d + T]), inkM, -0.5); } }
      if (id === 'e') {   // 문 — 셔터. 앞쪽 벽이 꺼져도 늘 보인다
        S.lin = piece(S, -h2, h2, H.dh, H.h, false, false);
        const G = new THREE.Group(), v = 0.05, dt = tex(H.door, H.dh, (r) => { r(0, 0, H.door, H.dh, mix('door', k)); for (let y = 0.2; y < H.dh; y += 0.22) r(0, y, H.door, 0.05, mix('slat', k)); r(H.door / 2 - 0.28, 0.24, 0.56, 0.12, mix('trim', k)); }), M = mat({ map: dt }), Mt = mat({ color: mix('door', 1) }), at = (u, y, w) => [S.nx * w + S.tx * u, y, S.nz * w + S.tz * u];
        G.add(new THREE.Object3D()); G.position.set(S.nx * d, 0, S.nz * d); rot.add(G);
        for (const w of [v, -v]) poly(G, [at(-h2, 0, w), at(h2, 0, w), at(h2, H.dh, w), at(-h2, H.dh, w)], M, [[0, 0], [1, 0], [1, 1], [0, 1]]); poly(G, [at(-h2, H.dh, v), at(h2, H.dh, v), at(h2, H.dh, -v), at(-h2, H.dh, -v)], Mt); ink(G, [[at(-h2, 0, v), at(h2, 0, v)], [at(h2, 0, v), at(h2, H.dh, v)], [at(h2, H.dh, v), at(-h2, H.dh, v)], [at(-h2, H.dh, v), at(-h2, 0, v)]]);
        const sg = seg(-h2, h2), [cx, cz] = W2(d, 0), L = { side: 'e', front: true, cx, cz, nx: S.fw[0], nz: S.fw[1], tx: -S.fw[1], tz: S.fw[0], w: H.door }, hp = MY_DAMAGE * 3.5 * 1.5 * chObjK();   // 문 체력 = 본편 창고 문
        const o = L.obj = { ct: { door: true, G, mats: [M, Mt] }, kind: 'obj', type: 'door', B, L, seg: sg, mesh: G, fill: null, gap: new THREE.Object3D(), foot: new THREE.Vector3(cx, 0, cz), hp, maxHp: hp, hpDisp: hp, dead: false, off: false };
        B.locks.push(L); B.walls.push(sg); objs.push(o); addHpBar(o, hpFoeMat); o.hpBar.visible = false; S.door = o;
        const mt = tex(0.55, H.door, (r, q) => { r(0, 0, 1, H.door, CH_CT_HC.line); q.fillStyle = CH_CT_INK.col; for (let y = -0.55; y < H.door; y += 0.52) { q.beginPath(); q.moveTo(0, y); q.lineTo(0.55, y + 0.4); q.lineTo(0.55, y + 0.66); q.lineTo(0, y + 0.26); q.fill(); } }); strip(d - 0.275, d + 0.275, -h2, h2, mat({ map: mt, depthTest: false, depthWrite: false }), -0.49);   // 문턱 줄무늬 — 부서진 뒤에도 출구 표시
      }
    }
    sides.forEach((S, i) => { const body = S.P.filter((P) => P !== S.lin); body.forEach((P, j) => { const nx = body[j + 1], pv = body[j - 1], S1 = sides[(i + 1) % 4], S0 = sides[(i + 3) % 4], fst = (Q) => Q.P.find((q) => q.a < -Q.len / 2 + 1e-6), lst = (Q) => Q.P.find((q) => q.b > Q.len / 2 - 1e-6);
      P.ends[1].nb = nx ? (Math.abs(nx.a - P.b) < 1e-6 ? nx : 'door') : () => fst(S1); P.ends[0].nb = pv ? (Math.abs(pv.b - P.a) < 1e-6 ? pv : 'door') : () => lst(S0); }); });
    { const Rf = B.roof = new THREE.Group(); rot.add(Rf); const sl = H.rise / (hw + T), ze = hw + T + H.over, ye = H.h - sl * H.over + 0.16, yr = H.h + H.rise + 0.16, xe = hl + T + H.over, len = 2 * xe, wd = Math.hypot(ze, yr - ye);   // 지붕 — 박공 두 면 + 삼각 벽
      const nY = ze / wd, nZ = (yr - ye) / wd, f = H.fas, E = [[[-xe, yr, 0], [xe, yr, 0]]];
      for (const s of [1, -1]) { const k = lk(0, nY, nZ * s), t = tex(len, wd, (r) => { r(0, 0, len, wd, mix('roof', k)); for (let i = 1, n = 8; i < n; i++) r(i * len / n - 0.03, 0, 0.06, wd, mix('seam', k)); for (const u of [len * 0.25, len * 0.75]) { r(u - 0.62, wd * 0.34, 1.24, wd * 0.36, mix('trim', k)); r(u - 0.53, wd * 0.34 + 0.09, 1.06, wd * 0.36 - 0.18, mix('glass', k)); r(u - 0.04, wd * 0.34, 0.08, wd * 0.36, mix('trim', k)); } });
        poly(Rf, [[-xe, ye, ze * s], [xe, ye, ze * s], [xe, yr, 0], [-xe, yr, 0]], mat({ map: t }), [[0, 0], [1, 0], [1, 1], [0, 1]]); poly(Rf, [[-xe, ye - f, ze * s], [xe, ye - f, ze * s], [xe, ye, ze * s], [-xe, ye, ze * s]], mat({ color: mix('seam', lk(0, 0, s)) }));
        E.push([[-xe, ye, ze * s], [xe, ye, ze * s]], [[-xe, ye - f, ze * s], [xe, ye - f, ze * s]]);
        for (const x of [-xe, xe]) { poly(Rf, [[x, ye - f, ze * s], [x, ye, ze * s], [x, yr, 0], [x, yr - f, 0]], mat({ color: mix('seam', lk(Math.sign(x), 0, 0)) })); E.push([[x, ye, ze * s], [x, yr, 0]], [[x, ye - f, ze * s], [x, yr - f, 0]], [[x, ye - f, ze * s], [x, ye, ze * s]]); } }
      for (const s of [1, -1]) { const x = s * (hl + T), w = hw + T, k = lk(s, 0, 0), t = tex(2 * w, H.rise, (r) => { r(0, 0, 2 * w, H.rise, mix('wall', k)); crate(r, w - 0.29, 0.14, 0.58, k); }); poly(Rf, [[x, H.h, -w], [x, H.h, w], [x, H.h + H.rise, 0]], mat({ map: t }), [[s > 0 ? 1 : 0, 0], [s > 0 ? 0 : 1, 0], [0.5, 1]]); }
      ink(Rf, E);
      const pts = []; for (const x of [-xe, xe]) for (const [z, y] of [[ze, 0], [ze, ye], [0, yr], [-ze, ye], [-ze, 0]]) { const [a, b] = W2(y ? x : Math.sign(x) * (hl + T), y ? z : Math.sign(z) * (hw + T)); pts.push([a - LV.x / LV.y * y, b - LV.z / LV.y * y]); }   // 그림자 — 빛 방향으로 바닥에 내린 둘레 (차와 같은 식)
      pts.sort((p, q) => p[0] - q[0] || p[1] - q[1]); const hf = (A) => { const Q = []; for (const p of A) { while (Q.length > 1 && (Q[Q.length - 1][0] - Q[Q.length - 2][0]) * (p[1] - Q[Q.length - 2][1]) - (Q[Q.length - 1][1] - Q[Q.length - 2][1]) * (p[0] - Q[Q.length - 2][0]) <= 0) Q.pop(); Q.push(p); } Q.pop(); return Q; }, Hh = hf(pts).concat(hf(pts.slice().reverse())), sg = new THREE.BufferGeometry(); sg.setAttribute('position', new THREE.Float32BufferAttribute(Hh.flatMap((p) => [p[0], 0.003, p[1]]), 3)); sg.setIndex(Hh.slice(2).flatMap((_, i) => [0, i + 1, i + 2]));
      const sh = new THREE.Mesh(sg, Object.assign(carMat(0x000000), { opacity: 0.28, side: THREE.DoubleSide })); sh.frustumCulled = false; sh.renderOrder = -0.905; scene.add(sh); }
    Object.assign(B, { ctG: g, ctS: sides, ctW2: W2, ctC: [X, Z], ctRo: null }); buildings.push(B); walls.push(...B.walls); chBG = null; chWcGrid = null; chCtSight(B); visDirty = true; return B;
  }
  function chCtSight(B) {   // c1739: 비스듬한 건물의 시야 — 벽 두께의 겉 · 안 두 줄, 뚫린 자리는 비우고 문설주를 막는다 (rebuildSight0과 같은 생각)
    const W = [], C = [], T = WALL / 2;
    for (const S of B.ctS) { const at = (u, v) => B.ctW2(S.nx * (S.d + v) + S.tx * u, S.nz * (S.d + v) + S.tz * u), op = [...S.P.filter((P) => P.dead).map((P) => [P.a, P.b]), ...(S.door && S.door.dead ? [[S.lin.a, S.lin.b]] : [])].sort((p, q) => p[0] - q[0]);
      for (const v of [T, -T]) { const e = S.len / 2 + v; let cur = -e; const mk = (p, q) => { if (q - p > 1e-6) { const a = at(p, v), b = at(q, v); W.push([...a, ...b]); C.push(a, b); } }; for (const [p, q] of op) { mk(cur, p <= -S.len / 2 + 1e-6 ? -e : p); cur = q >= S.len / 2 - 1e-6 ? e : q; } mk(cur, e); }
      for (const [p, q] of op) for (const u of [p, q]) if (!op.some(([a, b]) => (a === u || b === u) && !(a === p && b === q))) W.push([...at(u, -T), ...at(u, T)]); }
    B.sightW = W; B.sightC = C;
  }
  function chCtBreak(o) {   // c1739: 문 · 벽 토막이 부서진다 — 먼지 · 조각 · 뚫린 자리가 드나드는 문이 되는 것까지 본편과 같다
    const B = o.B, i = walls.indexOf(o.seg), j = B.walls.indexOf(o.seg), s = o.seg, x = (s[0] + s[2]) / 2, z = (s[1] + s[3]) / 2; if (i >= 0) walls.splice(i, 1); if (j >= 0) B.walls.splice(j, 1);
    o.ct.dead = true; o.ct.G.visible = false;
    if (o.type === 'door') { if (!B.doors.includes(o.L)) B.doors.push(o.L); dust(x, z, 18, 1.4); debris(x, z, 18, DOOR_BITS, 0.4, 6.5); debris(x, z, 7, DOOR_BITS, 0.85, 5); }
    else { const S = o.ct.S; B.doors.push({ side: S.id, cx: x, cz: z, nx: S.fw[0], nz: S.fw[1], tx: -S.fw[1], tz: S.fw[0], w: o.ct.b - o.ct.a, hole: true }); B.tkCut = true; dust(x, z, 26, 2.4); debris(x, z, 30, [0xf3e7d0, 0xb7a08a, 0x4c5874], 0.225, 7); }
    chCtSight(B); B.navDirty = true; visDirty = true; chCtHouseTick(B);
  }
  function chCtTint(o, c) { for (const m of o.ct.mats) m.color.set(c); }
  function chCtHouseTick(B) {
    const inn = bodies.some((b) => b.space === B && (b === me || isZombie(b))) || (me && me.space === B), x = Math.max(B.x0 + 0.01, Math.min(B.x1 - 0.01, me.foot.x));   // 나나 내 좀비가 하나라도 안에 있으면 앞쪽 벽을 끈다
    const vis = (P) => P && !P.dead && !(inn && P.S.front);
    for (const S of B.ctS) for (const P of S.P) { P.G.visible = vis(P); if (P.base) P.base.visible = !P.dead; for (const e of P.ends) { const n = typeof e.nb === 'function' ? e.nb() : e.nb; e.cap.visible = n === 'door' || (!!n && !vis(n)); }
      const o = P.o; if (o && !o.dead) { const st = o.hp <= o.maxHp * 0.4 ? 2 : o.hp <= o.maxHp * 0.7 ? 1 : 0; if (o.wS === undefined) o.wS = Math.random() < 0.5 ? -1 : 1; P.G.rotation.y = [0, 0.02, 0.05][st] * o.wS; if (o.flT !== undefined && (clock >= o.flT || clock < o.flT - 1)) { o.flT = undefined; chCtTint(o, 0xffffff); } } }   // 본편처럼 맞을수록 뒤틀리고, 맞는 순간 빨갛게
    let z0 = Infinity, z1 = -Infinity; const K = [[-1, -1], [1, -1], [1, 1], [-1, 1]].map(([a, b]) => B.ctW2(a * CH_CT_H.L / 2, b * CH_CT_H.W / 2)); for (let i = 0; i < 4; i++) { const p = K[i], q = K[(i + 1) % 4]; if ((p[0] - x) * (q[0] - x) > 0 || p[0] === q[0]) continue; const z = p[1] + (q[1] - p[1]) * (x - p[0]) / (q[0] - p[0]); z0 = Math.min(z0, z); z1 = Math.max(z1, z); }
    const ro = !inn && me.foot.z < (z0 + z1) / 2 ? UI - 2 : -0.3; if (B.ctRo !== ro) { B.ctRo = ro; B.ctG.traverse((o) => { if (o.isMesh) o.renderOrder = ro + (o.ctO || 0); }); }   // 내가 건물 뒤(화면 위쪽)면 건물이 나를 가린다
  }
  function chCtInk(body, K, all) {""")
rep("const chIn = (B, x, z) => x > B.x0", "const chIn = (B, x, z) => B.ctIn ? B.ctIn(x, z) /* c1739 */ : x > B.x0")
rep("    rebuildSightA(B);\n    if (B.tkCut)", "    if (B.ct) { chCtSight(B); return; }   /* c1739 */\n    rebuildSightA(B);\n    if (B.tkCut)")
rep("    if (o.type === 'wall') { chWallObjBreak(o); return; }", "    if (o.ct) { chCtBreak(o); return; }   /* c1739 */\n    if (o.type === 'wall') { chWallObjBreak(o); return; }")
rep("    if (o.type === 'door') { o.mesh.material = on ? lockRedMat", "    if (o.ct) { chCtTint(o, on ? TARGET_RED : 0xffffff); return; }   /* c1739 */\n    if (o.type === 'door') { o.mesh.material = on ? lockRedMat")
rep("  function chWallFlash(o) { const m", "  function chWallFlash(o) { if (o.ct) { if (!o.dead) { chCtTint(o, 0xff5a4a); o.flT = clock + 0.12; } return; } /* c1739 */ const m")
rep("'2. 모든 면', true)] /* c1738: 눕힌 차만 */ };", "'2. 모든 면', true)] /* c1738: 눕힌 차만 */, H: CH_CT_HAT.map(chCtHouse) /* c1739 */ };")
rep("    for (const T of chCt.L) chCtCar(T, chCt.a + T.a0);\n", "    for (const T of chCt.L) chCtCar(T, chCt.a + T.a0);\n    for (const B of chCt.H) chCtHouseTick(B);   /* c1739 */\n")
io.open('c1739_patch.py', 'w', encoding='utf-8').write('C1739_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
