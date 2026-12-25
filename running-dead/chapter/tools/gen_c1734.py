# c1734: 자동차 테스트 — 조명 (화면 왼쪽 · 55도 위에서) · 면마다 밝기 · 빛에 맞는 그림자
import io
S = io.open('c1733.mjs', encoding='utf-8').read(); R = []
def rep(o, n):
    global S
    assert S.count(o) == 1, (S.count(o), o[:110]); S = S.replace(o, n); R.append((o, n))
rep("  let chCt = null;\n", """  const CH_CT_L = { el: 55, az: 35, amb: 0.62, dif: 0.48 };   // c1734: 빛 — 올려다보는 각 · 화면 왼쪽에서 내 쪽으로 튼 각 · 그늘 밝기 · 빛 받은 만큼 더하는 밝기
  const CH_CT_LV = ((e, a) => new THREE.Vector3(-Math.cos(e) * Math.cos(a), Math.sin(e), Math.cos(e) * Math.sin(a)))(CH_CT_L.el * Math.PI / 180, CH_CT_L.az * Math.PI / 180);   // 바닥에서 빛 쪽으로 (화면 기준 고정 — 차가 돌면 면의 밝기가 바뀐다)
  let chCt = null;
""")
rep("add = (T, tris) => {", "add = (T, tris) => { let N = null;")
rep("        for (const q of out < 0 ?", "        if (!N) N = n.clone().multiplyScalar(out < 0 ? -1 : 1);   /* c1734: 이 면이 보는 쪽 */\n        for (const q of out < 0 ?")
rep("      for (const s of [THREE.FrontSide, THREE.BackSide]) g0.add(new THREE.Mesh(", "      for (const s of [THREE.FrontSide, THREE.BackSide]) g0.add(Object.assign(new THREE.Mesh(")
rep("depthWrite: s === THREE.FrontSide }))); };", "depthWrite: s === THREE.FrontSide })), { ctN: s === THREE.FrontSide ? N : null })); };")
rep("    add(S, [1, -1].flatMap((s) => K.tri.map((t) => t.map((i) => [[P[i][0], P[i][1], W[i] * s], S.uv(P[i][0], P[i][1])]))));", "    for (const s of [1, -1]) add(S, K.tri.map((t) => t.map((i) => [[P[i][0], P[i][1], W[i] * s], S.uv(P[i][0], P[i][1])])));   /* c1734: 왼쪽 · 오른쪽 밝기가 따로 */")
rep("    const sh = new THREE.Mesh(new THREE.PlaneGeometry(CAR_L, K.w[0] * 2 * s).rotateX(-Math.PI / 2), Object.assign(carMat(0x000000), { opacity: 0.28 })); sh.renderOrder = -0.45; scene.add(sh);\n    chCt = { a: 0, g, body, sh,",
"""    const pts = K.p.flatMap((q, i) => [1, -1].map((d) => [q[0] * s, q[1] * s, K.w[i] * d * s])), sg = new THREE.BufferGeometry(); sg.setAttribute('position', new THREE.BufferAttribute(new Float32Array(pts.length * 3), 3)); sg.setIndex(Array.from({ length: pts.length - 2 }, (_, i) => [0, i + 1, i + 2]).flat());   // c1734: 그림자 = 점 16개를 빛 방향으로 바닥에 내린 둘레
    const sh = new THREE.Mesh(sg, Object.assign(carMat(0x000000), { opacity: 0.28, side: THREE.DoubleSide })); sh.position.y = 0.003; sh.frustumCulled = false; sh.renderOrder = -0.45; scene.add(sh);
    chCt = { a: 0, g, body, sh, pts,""")
rep("    T.sh.position.set(x + 0.05, 0.003, z + 0.07); T.sh.rotation.y = T.body.rotation.y;\n",
"""    const L = CH_CT_LV, ct = Math.cos(T.body.rotation.y), sn = Math.sin(T.body.rotation.y);   // c1734
    for (const o of T.body.children) if (o.ctN) { const n = o.ctN, k = CH_CT_L.amb + CH_CT_L.dif * Math.max(0, (n.x * ct + n.z * sn) * L.x + n.y * L.y + (n.z * ct - n.x * sn) * L.z); o.material.color.setRGB(k, k, k, THREE.SRGBColorSpace); }
    const A = T.pts.map(([px, py, pz]) => [x + px * ct + pz * sn - L.x / L.y * py, z + pz * ct - px * sn - L.z / L.y * py]).sort((p, q) => p[0] - q[0] || p[1] - q[1]), hf = (B) => { const H = []; for (const p of B) { while (H.length > 1 && (H[H.length - 1][0] - H[H.length - 2][0]) * (p[1] - H[H.length - 2][1]) - (H[H.length - 1][1] - H[H.length - 2][1]) * (p[0] - H[H.length - 2][0]) <= 0) H.pop(); H.push(p); } H.pop(); return H; };
    const H = hf(A).concat(hf(A.slice().reverse())), pa = T.sh.geometry.attributes.position; for (let i = 0; i < pa.count; i++) { const q = H[Math.min(i, H.length - 1)]; pa.setXYZ(i, q[0], 0, q[1]); } pa.needsUpdate = true;
""")
io.open('c1734_patch.py', 'w', encoding='utf-8').write('C1734_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
