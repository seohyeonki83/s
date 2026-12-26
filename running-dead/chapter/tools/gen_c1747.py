# c1747: 자동차 테스트 — 건물 · 차에 가려진 나와 내 좀비를 똑같은 어두운 덩어리로, 나만 흰 테두리 (사용자 확정: 3번 + 나만 테두리)
import io
S = io.open('c1746.mjs', encoding='utf-8').read(); R = []
def rep(o, n):
    global S
    assert S.count(o) == 1, (S.count(o), o[:110]); S = S.replace(o, n); R.append((o, n))
rep("  function chCtTick(dt) {", """  const CH_CT_GO = { col: 0x1d3a2a, op: 0.6, rim: 0xffffff, w: [0.995, 1.16] };   // c1747: 가려졌을 때 덩어리 색 · 진하기 · 내 테두리 (평소 흰 테두리와 같은 굵기)
  let chCtGo = null;
  function chCtMask(o, ro) { Object.assign(o.material, { stencilWrite: ro > 1, stencilRef: ro > 5 ? 48 : 16, stencilWriteMask: 48, stencilFunc: THREE.AlwaysStencilFunc, stencilZPass: THREE.ReplaceStencilOp }); }   // 가리는 것이 표시를 남긴다 — 16 = 좀비를 가림 · 32 = 나도 가림 · 64 = 이미 칠함 (겹쳐도 한 덩어리). 1은 시야가 쓴다
  function chCtGhost() {
    const Q = CH_CT_GO, mk = (geo, col, op, ref, once, k, n) => { const m = new THREE.InstancedMesh(geo, new THREE.MeshBasicMaterial({ color: col, opacity: op, transparent: true, depthTest: false, depthWrite: false, stencilWrite: true, stencilRef: ref, stencilFuncMask: ref | (once ? 64 : 0), stencilWriteMask: once ? 64 : 0, stencilFunc: THREE.EqualStencilFunc, stencilZPass: once ? THREE.InvertStencilOp : THREE.KeepStencilOp }), n); m.frustumCulled = false; m.renderOrder = UI - 1.8 + k; scene.add(m); return m; };
    const all = bodies.filter((b) => b !== me && isZombie(b) && b.mesh && b.mesh.visible), cir = () => new THREE.CircleGeometry(RADIUS, 40);
    if (!chCtGo) chCtGo = { me: mk(cir(), Q.col, Q.op, 32, true, 0, 1), rim: mk(new THREE.RingGeometry(RADIUS * Q.w[0], RADIUS * Q.w[1], 48), Q.rim, 1, 32, false, 0.02, 1), all: null, M: new THREE.Matrix4() };
    const G = chCtGo; if (!G.all || G.all.instanceMatrix.count < all.length) { if (G.all) { scene.remove(G.all); G.all.geometry.dispose(); G.all.material.dispose(); G.all.dispose(); } G.all = mk(cir(), Q.col, Q.op, 16, true, 0.01, Math.max(32, all.length * 2)); }
    const put = (m, i, b) => { m.setMatrixAt(i, G.M.compose(b.mesh.position, b.mesh.quaternion, b.mesh.scale)); m.instanceMatrix.needsUpdate = true; };
    put(G.me, 0, me); put(G.rim, 0, me); G.me.visible = G.rim.visible = me.mesh.visible; G.all.count = all.length; all.forEach((b, i) => put(G.all, i, b));
  }
  function chCtTick(dt) {""")
rep("\n    place();\n", "\n    place(); if (CH_CT && chCt) chCtGhost();   /* c1747: 몸이 흔들린 자리까지 정해진 뒤에 */\n")
rep("B.ctG.traverse((o) => { if (o.isMesh) o.renderOrder = ro + (o.ctO || 0); }); }", "B.ctG.traverse((o) => { if (o.isMesh) { o.renderOrder = ro + (o.ctO || 0); chCtMask(o, ro); } }); }")
rep("T.ro = ro; for (const o of T.body.children) o.renderOrder = ro + (o.ctO || (o.material.depthWrite ? 0 : -0.1)); }", "T.ro = ro; for (const o of T.body.children) { o.renderOrder = ro + (o.ctO || (o.material.depthWrite ? 0 : -0.1)); chCtMask(o, ro); } }")
io.open('c1747_patch.py', 'w', encoding='utf-8').write('C1747_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
