# c1735: 자동차 테스트 — 유리 색 하나로 · 포크레인 참고 그림의 톤 (밝은 면 = 연하고 환하게 · 그늘 = 검정이 아니라 진하고 선명한 색)
import io
S = io.open('c1734.mjs', encoding='utf-8').read(); R = []
def rep(o, n):
    global S
    assert S.count(o) == 1, (S.count(o), o[:110]); S = S.replace(o, n); R.append((o, n))
a = S.index("  const CH_CT_COL = {"); b = S.index(", under: 0x1c1b1d }", a)
rep(S[a:b], "  const CH_CT_COL = { body: ['#f0654f', '#c2302f'], glass: ['#8fc0ea', '#2e70a1'] /* 앞 · 뒤 · 옆 모두 */, trim: ['#565e70', '#33232d'], lamp: ['#fff0a8', '#f0b94a'], tail: ['#b3202c', '#861626'], tire: ['#4a4f63', '#2a232d'], rim: ['#f3eef0', '#b9b4c4'], hub: ['#8d93a6', '#5d6178'] /* c1735: [빛 받을 때, 그늘] */")
rep("wh: [-0.704, 0.704], c: '#c9402f' };", "wh: [-0.704, 0.704] };")
rep("el: 55, az: 35, amb: 0.62, dif: 0.48 };", "el: 55, az: 35 };")
rep(" · 그늘 밝기 · 빛 받은 만큼 더하는 밝기\n", "\n")
rep("x1 = P[7][0], C = CH_CT_COL, GAP = CH_CT_GAP;", "x1 = P[7][0], GAP = CH_CT_GAP; let J = 0; const C = {}; for (const k in CH_CT_COL) Object.defineProperty(C, k, { get: () => k === 'under' ? CH_CT_COL[k] : CH_CT_COL[k][J] });   /* c1735: J = 0 밝은 그림 · 1 그늘 그림 */")
a = S.index("    const tex = (w, h, ox, f) => {"); b = S.index("return { t, uv:", a)
rep(S[a:b], "    const tex = (w, h, ox, f) => { const [t, t2] = [0, 1].map((j) => { J = j; const c = document.createElement('canvas'); c.width = c.height = 256; const g = c.getContext('2d'); g.setTransform(256 / w, 0, 0, -256 / h, -ox * 256 / w, 256); f(g); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = renderer.capabilities.getMaxAnisotropy(); return t; }); ")
rep("return { t, uv: (x, y) => [(x - ox) / w, y / h] }; };", """return { t, t2, uv: (x, y) => [(x - ox) / w, y / h] }; };
    const lit = (T, s) => { const m = new THREE.MeshBasicMaterial({ map: T.t, color: s === THREE.BackSide ? CH_CT_COL.under : 0xffffff, side: s, alphaTest: 0.5, transparent: true, depthWrite: s === THREE.FrontSide }); m.ctK = { value: 1 };   // c1735: 빛 받은 만큼 그늘 그림 → 밝은 그림
      m.onBeforeCompile = (q) => { q.uniforms.ctS = { value: T.t2 }; q.uniforms.ctK = m.ctK; q.fragmentShader = 'uniform sampler2D ctS; uniform float ctK;\\n' + q.fragmentShader.replace('#include <map_fragment>', 'diffuseColor *= mix(texture2D(ctS, vMapUv), texture2D(map, vMapUv), ctK);'); }; m.customProgramCacheKey = () => 'ct'; return m; };""")
rep("new THREE.Mesh(G, new THREE.MeshBasicMaterial({ map: T.t, color: s === THREE.BackSide ? C.under : 0xffffff, side: s, alphaTest: 0.5, transparent: true, depthWrite: s === THREE.FrontSide }))", "new THREE.Mesh(G, lit(T, s))")
rep("rc(g, x0, 0, 9, 9, K.c);", "rc(g, x0, 0, 9, 9, C.body);")
rep("rc(g, -1, -1, 3, 9, K.c);", "rc(g, -1, -1, 3, 9, C.body);")
rep("[0.1, y1], [0.1, y0]], C.side); pol(g, [[0.22, y0], [0.22, y1], [wr(y1), y1], [wr(y0), y0]], C.side);", "[0.1, y1], [0.1, y0]], C.glass); pol(g, [[0.22, y0], [0.22, y1], [wr(y1), y1], [wr(y0), y0]], C.glass);")
rep("[-q(L - 0.1), L - 0.1]], C.front); }", "[-q(L - 0.1), L - 0.1]], C.glass); }")
a = S.index("k = CH_CT_L.amb + CH_CT_L.dif * Math.max(0, "); b = S.index("THREE.SRGBColorSpace); }", a) + len("THREE.SRGBColorSpace); }")
rep(S[a:b], "k = (n.x * ct + n.z * sn) * L.x + n.y * L.y + (n.z * ct - n.x * sn) * L.z; o.material.ctK.value = Math.max(0, Math.min(1, k / L.y)); }   /* c1735: 지붕 = 가장 밝은 그림 */")
# 안 눕힌 차 한 대 더 (같은 길 반대편)
a = S.index("    const K = CH_CT_SEDAN, s = CAR_L"); b = S.index("  function chLimSetup() {\n", a)
rep(S[a:b], """    const K = CH_CT_SEDAN, s = CAR_L / (K.p[7][0] - K.p[0][0]);
    const mk = (a0, up, name) => {   // c1735: up = 높이를 보내는 쪽 — UP이면 캐릭터처럼 눕힌 차, 세상 위쪽이면 안 눕힌 차 (나머지는 똑같다)
      const g = new THREE.Group(), body = chCtBody(K); g.matrixAutoUpdate = false; body.scale.setScalar(s); g.add(body); scene.add(g);
      const pts = K.p.flatMap((q, i) => [1, -1].map((d) => [q[0] * s, q[1] * s, K.w[i] * d * s])), sg = new THREE.BufferGeometry(); sg.setAttribute('position', new THREE.BufferAttribute(new Float32Array(pts.length * 3), 3)); sg.setIndex(Array.from({ length: pts.length - 2 }, (_, i) => [0, i + 1, i + 2]).flat());   // c1734: 그림자 = 점 16개를 빛 방향으로 바닥에 내린 둘레
      const sh = new THREE.Mesh(sg, Object.assign(carMat(0x000000), { opacity: 0.28, side: THREE.DoubleSide })); sh.position.y = 0.003; sh.frustumCulled = false; sh.renderOrder = -0.45; scene.add(sh);
      const c = document.createElement('canvas'); c.width = 256; c.height = 64; const x = c.getContext('2d'); x.font = '900 44px system-ui,sans-serif'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.lineJoin = 'round'; x.lineWidth = 9; x.strokeStyle = '#1b1c20'; x.strokeText(name, 128, 34); x.fillStyle = '#fff'; x.fillText(name, 128, 34);
      const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; const tag = new THREE.Sprite(new THREE.SpriteMaterial({ map: t, transparent: true, depthTest: false, depthWrite: false })); tag.scale.set(2.2, 0.55, 1); tag.renderOrder = UI; scene.add(tag);
      return { a0, up, g, body, sh, pts, tag }; };
    chCt = { a: 0, hl: CAR_L / 2, hw: K.w[0] * s, L: [mk(0, UP, '눕힘'), mk(Math.PI, new THREE.Vector3(0, 1, 0), '안 눕힘')] }; chCtTick(0);
  }
  function chCtTick(dt) {
    if (!chCt) return; const Q = CH_CT_K; chCt.a = (chCt.a + Q.sp / Q.r * dt) % (Math.PI * 2);
    for (const T of chCt.L) chCtCar(T, chCt.a + T.a0);
  }
  function chCtCar(T, a) {
    const Q = CH_CT_K, c = Math.cos(a), s = Math.sin(a), x = c * Q.r, z = s * Q.r, dx = -s, dz = c, U = T.up;   // 자리 · 앞 방향
    T.body.rotation.y = Math.atan2(dz, -dx); T.g.matrix.set(1, U.x, 0, x, 0, U.y, 0, 0.01, 0, U.z, 1, z, 0, 0, 0, 1); T.g.matrixWorldNeedsUpdate = true;   // 돌린 다음 눕힌다
    T.tag.position.set(x, 0.01, z).addScaledVector(UP, 2.2);
    const L = CH_CT_LV, ct = Math.cos(T.body.rotation.y), sn = Math.sin(T.body.rotation.y);   // c1734
    for (const o of T.body.children) if (o.ctN) { const n = o.ctN, k = (n.x * ct + n.z * sn) * L.x + n.y * L.y + (n.z * ct - n.x * sn) * L.z; o.material.ctK.value = Math.max(0, Math.min(1, k / L.y)); }   /* c1735: 지붕 = 가장 밝은 그림 */
    const A = T.pts.map(([px, py, pz]) => [x + px * ct + pz * sn - L.x / L.y * py, z + pz * ct - px * sn - L.z / L.y * py]).sort((p, q) => p[0] - q[0] || p[1] - q[1]), hf = (B) => { const H = []; for (const p of B) { while (H.length > 1 && (H[H.length - 1][0] - H[H.length - 2][0]) * (p[1] - H[H.length - 2][1]) - (H[H.length - 1][1] - H[H.length - 2][1]) * (p[0] - H[H.length - 2][0]) <= 0) H.pop(); H.push(p); } H.pop(); return H; };
    const H = hf(A).concat(hf(A.slice().reverse())), pa = T.sh.geometry.attributes.position; for (let i = 0; i < pa.count; i++) { const q = H[Math.min(i, H.length - 1)]; pa.setXYZ(i, q[0], 0, q[1]); } pa.needsUpdate = true;
    const ox = me.foot.x - x, oz = me.foot.z - z, u = ox * dx + oz * dz, v = -ox * dz + oz * dx, r = me.r || BODY, eu = Math.abs(u) - chCt.hl, ev = Math.abs(v) - chCt.hw, su = Math.sign(u) || 1, sv = Math.sign(v) || 1;   // 차 기준 내 자리 (앞뒤 · 좌우)
    if (eu < r && ev < r) { const pu = r - eu, pv = r - ev; if (pu < pv) { me.foot.x += dx * su * pu; me.foot.z += dz * su * pu; } else { me.foot.x -= dz * sv * pv; me.foot.z += dx * sv * pv; } }   // 차는 못 뚫는다 — 가까운 쪽으로 밀려난다
    const back = (eu > ev ? dz * su : dx * sv) < 0, ro = back ? UI - 2 : 4; if (T.ro !== ro) { T.ro = ro; for (const o of T.body.children) o.renderOrder = ro - (o.material.depthWrite ? 0 : 0.1); }   // 내가 차 뒤(화면 위쪽)면 차가 나를 가린다
  }
""")
io.open('c1735_patch.py', 'w', encoding='utf-8').write('C1735_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
