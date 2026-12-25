# c1733: 자동차 테스트 맵 — 둥근 순환도로를 도는 세단 한 대 (점 16개 입체 · 캐릭터와 같은 각으로 눕힘 · 조명 없음)
import io
S = io.open('c1732.mjs', encoding='utf-8').read(); R = []
def rep(o, n):
    global S
    assert S.count(o) == 1, (S.count(o), o[:110]); S = S.replace(o, n); R.append((o, n))
rep("  let CH_TE = false /* c1642", "  let CH_CT = false;   /* c1733: 자동차 테스트 맵 (한계 도전의 빈 맵 위) */\n  let CH_TE = false /* c1642")
# 들어가는 버튼 (지도 왼쪽 위 테스트 칩들 옆 · 에너지 안 씀)
rep('<div class="nd tbn" data-tb="1" style="left:40px;top:6px;', '<button data-ct="1" style="position:absolute;left:122px;top:6px;z-index:4;height:44px;padding:0 14px;border-radius:12px;border:1px solid rgba(255,255,255,0.25);background:rgba(0,0,0,0.72);color:#ffd34d;font:900 14px system-ui,sans-serif;white-space:nowrap;cursor:pointer;touch-action:manipulation">자동차 테스트</button><div class="nd tbn" data-tb="1" style="left:40px;top:6px;')
rep("      if (b) { if (b.dataset.sb) {", "      if (b && b.dataset.ct) { CH_LIM = true; CH_CT = true; ov.remove(); go(1, 'e'); return; }   /* c1733 */\n      if (b) { if (b.dataset.sb) {")
rep("d.innerHTML = (CH_LIM ? '<div class=\"gl\">", "d.innerHTML = (CH_CT ? '<div class=\"gl\"><div class=\"v\">자동차 테스트</div></div>' /* c1733 */ : CH_LIM ? '<div class=\"gl\">")
rep("  function chLimSetup() {\n", r"""  // ── c1733: 자동차 테스트 — 점 16개 입체 차를 캐릭터와 같은 각으로 눕힌다 ──
  //   바닥 자리(앞뒤 · 좌우)는 그대로 두고 높이만 UP(캐릭터가 누운 방향 = 화면 위쪽)으로 보낸다. 차는 그 안에서 돈다 → 어느 쪽으로 돌아도 눕는 방향은 늘 화면 기준
  const CH_CT_K = { r: 4.4, road: 2.5, kerb: 0.14, sp: 2.6 };   // 순환도로 반지름 (길 가운데) · 길 폭 · 경계석 폭 · 차 속도 (칸/초)
  // 세단: p = 옆모습 점 8개 [앞뒤(앞이 −), 높이] · w = 점마다 반폭 → 양쪽 합쳐 16개
  const CH_CT_SEDAN = { p: [[-1.21, 0], [-1.21, 0.8], [-0.587, 0.96], [-0.356, 1.66], [0.534, 1.66], [0.783, 0.98], [1.21, 0.92], [1.21, 0]], w: [0.82, 0.82, 0.82, 0.64, 0.64, 0.82, 0.82, 0.82], tri: [[7, 0, 1], [7, 1, 2], [7, 2, 5], [7, 5, 6], [2, 3, 4], [2, 4, 5]], wh: [-0.704, 0.704], c: '#c9402f' };
  const CH_CT_COL = { side: '#34434b', front: '#8fa6ab', trim: '#3a3b3f', lamp: '#f7dc92', tail: '#a92f22', tire: '#26272b', rim: '#d9d5cb', hub: '#8b8d90', under: 0x1c1b1d }, CH_CT_GAP = 0.27, CH_CT_WR = 0.41;
  let chCt = null;
  function chCtBody(K) {   // 차 한 대 — 면마다 그림 한 장 (색만 칠한다 · 조명 없음)
    const g0 = new THREE.Group(), P = K.p, W = K.w, x0 = P[0][0], x1 = P[7][0], C = CH_CT_COL, GAP = CH_CT_GAP;
    const rc = (g, x, y, w, h, c) => { g.fillStyle = c; g.fillRect(x, y, w, h); }, pol = (g, A, c) => { g.fillStyle = c; g.beginPath(); A.forEach((q, i) => g[i ? 'lineTo' : 'moveTo'](q[0], q[1])); g.closePath(); g.fill(); }, ci = (g, x, y, r, c) => { g.fillStyle = c; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); };
    const tex = (w, h, ox, f) => { const c = document.createElement('canvas'); c.width = c.height = 256; const g = c.getContext('2d'); g.setTransform(256 / w, 0, 0, -256 / h, -ox * 256 / w, 256); f(g); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = renderer.capabilities.getMaxAnisotropy(); return { t, uv: (x, y) => [(x - ox) / w, y / h] }; };
    const cx = (x0 + x1) / 2, add = (T, tris) => {   // 세모들 [[점, 그림 자리] × 3] — 바깥을 보게 뒤집어서 한 덩어리로
      const v = [], uv = [], n = new THREE.Vector3(), a = new THREE.Vector3(), b = new THREE.Vector3();
      for (const t of tris) { a.set(...t[1][0]).sub(b.set(...t[0][0])); b.set(...t[2][0]).sub(n.set(...t[0][0])); n.crossVectors(a, b).normalize(); const m = [0, 1, 2].map((k) => (t[0][0][k] + t[1][0][k] + t[2][0][k]) / 3), out = Math.abs(n.z) > 0.5 ? n.z * m[2] : Math.abs(n.y) > 0.2 ? n.y : n.x * (m[0] - cx);
        for (const q of out < 0 ? [t[0], t[2], t[1]] : t) { v.push(...q[0]); uv.push(...q[1]); } }
      const G = new THREE.BufferGeometry(); G.setAttribute('position', new THREE.Float32BufferAttribute(v, 3)); G.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
      for (const s of [THREE.FrontSide, THREE.BackSide]) g0.add(new THREE.Mesh(G, new THREE.MeshBasicMaterial({ map: T.t, color: s === THREE.BackSide ? C.under : 0xffffff, side: s, alphaTest: 0.5, transparent: true, depthWrite: s === THREE.FrontSide }))); };   // 안쪽 = 차 밑 어두운 색
    const lx = (a, b, y) => P[a][0] + (P[b][0] - P[a][0]) * (y - P[a][1]) / (P[b][1] - P[a][1]);
    const S = tex(x1 - x0, P[3][1], x0, (g) => {   // 옆면 — 창 둘 · 밑단 · 바퀴 (차 밑은 투명)
      rc(g, x0, 0, 9, 9, K.c); const y0 = 1.04, y1 = P[3][1] - 0.13, wl = (y) => lx(2, 3, y) + 0.15, wr = (y) => lx(4, 5, y) - 0.15;
      pol(g, [[wl(y0), y0], [wl(y1), y1], [0.1, y1], [0.1, y0]], C.side); pol(g, [[0.22, y0], [0.22, y1], [wr(y1), y1], [wr(y0), y0]], C.side);
      rc(g, x0, GAP, 9, 0.13, C.trim); rc(g, x0, 0.56, 0.13, 0.17, C.lamp); rc(g, x1 - 0.1, 0.56, 0.2, 0.17, C.tail);
      g.clearRect(x0 - 1, -1, 12, 1 + GAP); for (const x of K.wh) { ci(g, x, CH_CT_WR, CH_CT_WR, C.tire); ci(g, x, CH_CT_WR, CH_CT_WR * 0.6, C.rim); ci(g, x, CH_CT_WR, CH_CT_WR * 0.36, C.hub); } });
    add(S, [1, -1].flatMap((s) => K.tri.map((t) => t.map((i) => [[P[i][0], P[i][1], W[i] * s], S.uv(P[i][0], P[i][1])]))));
    for (let i = 0; i < 7; i++) {   // 앞 · 보닛 · 앞 유리 · 지붕 · 뒤 유리 · 트렁크 · 뒤
      const a = P[i], b = P[i + 1], L = Math.hypot(b[0] - a[0], b[1] - a[1]), wa = W[i], wb = W[i + 1];
      const T = tex(1.72, L, -0.86, (g) => { rc(g, -1, -1, 3, 9, K.c);
        if (i === 2 || i === 4) { const q = (v) => wa + (wb - wa) * v / L - 0.13; pol(g, [[-q(0.09), 0.09], [q(0.09), 0.09], [q(L - 0.1), L - 0.1], [-q(L - 0.1), L - 0.1]], C.front); }
        if (i === 0) { rc(g, -0.8, 0.54, 0.32, 0.2, C.lamp); rc(g, 0.48, 0.54, 0.32, 0.2, C.lamp); rc(g, -0.36, 0.56, 0.72, 0.14, C.trim); rc(g, -1, GAP, 3, 0.17, C.trim); g.clearRect(-1, -1, 3, 1 + GAP); }
        if (i === 6) { rc(g, -0.86, L - 0.74, 0.2, 0.2, C.tail); rc(g, 0.66, L - 0.74, 0.2, 0.2, C.tail); rc(g, -1, L - GAP - 0.17, 3, 0.17, C.trim); g.clearRect(-1, L - GAP, 3, 2); } });
      const v = [[[a[0], a[1], wa], T.uv(wa, 0)], [[b[0], b[1], wb], T.uv(wb, L)], [[b[0], b[1], -wb], T.uv(-wb, L)], [[a[0], a[1], -wa], T.uv(-wa, 0)]]; add(T, [[v[0], v[1], v[2]], [v[0], v[2], v[3]]]); }
    return g0;
  }
  function chCtSetup() {
    const Q = CH_CT_K, ring = (r0, r1, col, ro) => { const m = new THREE.Mesh(new THREE.RingGeometry(r0, r1, 96).rotateX(-Math.PI / 2), carMat(col)); m.position.y = 0.002; m.renderOrder = ro; scene.add(m); };
    me.foot.set(0, 0, 0); me.px = 0; me.pz = 0; me.space = null; explored.fill(1);
    const st = document.createElement('style'); st.textContent = '#stars,#chmis,#lvbox,#gene,#minimap{display:none!important}'; document.head.appendChild(st); { const v = document.getElementById('ver'); if (v) v.textContent = '자동차 테스트'; }
    ring(Q.r - Q.road / 2 - Q.kerb, Q.r + Q.road / 2 + Q.kerb, 0xd6d9dc, -0.92); ring(Q.r - Q.road / 2, Q.r + Q.road / 2, 0x858585, -0.91);
    for (let i = 0; i < 22; i++) { const a = i / 22 * Math.PI * 2, m = new THREE.Mesh(new THREE.PlaneGeometry(0.09, 0.62).rotateX(-Math.PI / 2), carMat(0xf1f1ec)); m.position.set(Math.cos(a) * Q.r, 0.002, Math.sin(a) * Q.r); m.rotation.y = -a; m.renderOrder = -0.9; scene.add(m); }   // 가운데 점선
    const K = CH_CT_SEDAN, s = CAR_L / (K.p[7][0] - K.p[0][0]), g = new THREE.Group(), body = chCtBody(K); g.matrixAutoUpdate = false; body.scale.setScalar(s); g.add(body); scene.add(g);
    const sh = new THREE.Mesh(new THREE.PlaneGeometry(CAR_L, K.w[0] * 2 * s).rotateX(-Math.PI / 2), Object.assign(carMat(0x000000), { opacity: 0.28 })); sh.renderOrder = -0.45; scene.add(sh);
    chCt = { a: 0, g, body, sh, hl: CAR_L / 2, hw: K.w[0] * s }; chCtTick(0);
  }
  function chCtTick(dt) {
    if (!chCt) return; const T = chCt, Q = CH_CT_K; T.a = (T.a + Q.sp / Q.r * dt) % (Math.PI * 2);
    const c = Math.cos(T.a), s = Math.sin(T.a), x = c * Q.r, z = s * Q.r, dx = -s, dz = c;   // 자리 · 앞 방향
    T.body.rotation.y = Math.atan2(dz, -dx); T.g.matrix.set(1, UP.x, 0, x, 0, UP.y, 0, 0.01, 0, UP.z, 1, z, 0, 0, 0, 1); T.g.matrixWorldNeedsUpdate = true;   // 돌린 다음 눕힌다
    T.sh.position.set(x + 0.05, 0.003, z + 0.07); T.sh.rotation.y = T.body.rotation.y;
    const ox = me.foot.x - x, oz = me.foot.z - z, u = ox * dx + oz * dz, v = -ox * dz + oz * dx, r = me.r || BODY, eu = Math.abs(u) - T.hl, ev = Math.abs(v) - T.hw, su = Math.sign(u) || 1, sv = Math.sign(v) || 1;   // 차 기준 내 자리 (앞뒤 · 좌우)
    if (eu < r && ev < r) { const pu = r - eu, pv = r - ev; if (pu < pv) { me.foot.x += dx * su * pu; me.foot.z += dz * su * pu; } else { me.foot.x -= dz * sv * pv; me.foot.z += dx * sv * pv; } }   // 차는 못 뚫는다 — 가까운 쪽으로 밀려난다
    const back = (eu > ev ? dz * su : dx * sv) < 0, ro = back ? UI - 2 : 4; if (T.ro !== ro) { T.ro = ro; for (const o of T.body.children) o.renderOrder = ro - (o.material.depthWrite ? 0 : 0.1);   /* 안쪽 먼저 — 겉면 이음새로 안 비치게 */ }   // 내가 차 뒤(화면 위쪽)면 차가 나를 가린다
  }
  function chLimSetup() {
    if (CH_CT) { chCtSetup(); return; }   /* c1733 */
""")
rep("    if (CH_LIM && chLim && me) chLimMove();", "    if (CH_CT) chCtTick(dt);   /* c1733 */\n    if (CH_LIM && chLim && me) chLimMove();")
io.open('c1733_patch.py', 'w', encoding='utf-8').write('C1733_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
