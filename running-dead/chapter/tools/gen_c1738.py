# c1738: 자동차 테스트 — 원근 없는 카메라 · 외곽선 두 가지(진짜 외곽만 / 모든 면에 선) · 안 눕힌 차 빼기
import io
S = io.open('c1737.mjs', encoding='utf-8').read(); R = []
def rep(o, n):
    global S
    assert S.count(o) == 1, (S.count(o), o[:110]); S = S.replace(o, n); R.append((o, n))
rep("  let chCt = null;\n", """  const CH_CT_FLAT = { fov: 0.5, pad: 0.1 };   // c1738: 원근 없애기 — 아주 멀리서 아주 좁게 본다 (크기는 그대로 · 앞뒤 크기 차이 없음)
  const CH_CT_INK = { col: '#44291f', w: CAR_L * 90 / 140 * 17.4 / 345, n: 24, out2: 0.56, in2: 0.46, lift: 0.04, thin: 0.05 };   // c1738: 외곽선 — 색 · 굵기(캐릭터 키 × 캐릭터 선 비율) · 미는 방향 수 · 2번의 바깥 / 안쪽 몫 · 앞으로 띄우기 · 옆면이 이보다 얇게 보이면 뺀다
  let chCt = null;
  function chCtCam() {   // c1738: 부대 크기로 거리가 바뀌어도 같은 크기로 보인다. 돌려주는 값 = 카메라 거리
    const D = camDist * Math.tan(FOV * Math.PI / 360) / Math.tan(CH_CT_FLAT.fov * Math.PI / 360), n = D * (1 - CH_CT_FLAT.pad), f = D * (1 + CH_CT_FLAT.pad);
    if (camera.near !== n || camera.fov !== CH_CT_FLAT.fov) { camera.fov = CH_CT_FLAT.fov; camera.near = n; camera.far = f; camera.updateProjectionMatrix(); }
    return D;
  }
  function chCtInk(body, K, all) {   // c1738: 외곽선 — 차 모양을 사방으로 굵기만큼 밀어서 뒤에 깐다. all이면 꺾이는 모서리마다 선도 긋는다
    const I = CH_CT_INK, col = new THREE.Color(I.col), M4 = new THREE.Matrix4(), W0 = I.w * (all ? I.out2 : 1);
    for (const f of body.children.slice()) { if (f.material.side !== THREE.FrontSide) continue;
      const m = new THREE.MeshBasicMaterial({ map: f.material.map, side: THREE.DoubleSide, alphaTest: 0.5, transparent: true, depthTest: false, depthWrite: false });
      m.onBeforeCompile = (q) => { q.uniforms.ctC = { value: col }; q.uniforms.ctW = { value: W0 };
        q.vertexShader = 'uniform float ctW;\\n' + q.vertexShader.replace('#include <project_vertex>', '#include <project_vertex>\\nfloat ctA = float(gl_InstanceID) * ' + (Math.PI * 2 / I.n).toFixed(6) + '; mvPosition.xy += vec2(cos(ctA), sin(ctA)) * ctW; gl_Position = projectionMatrix * mvPosition;');
        q.fragmentShader = 'uniform vec3 ctC;\\n' + q.fragmentShader.replace('#include <alphatest_fragment>', '#include <alphatest_fragment>\\ndiffuseColor = vec4(ctC, 1.0);'); }; m.customProgramCacheKey = () => 'ctink';
      const im = new THREE.InstancedMesh(f.geometry, m, I.n); for (let i = 0; i < I.n; i++) im.setMatrixAt(i, M4); im.frustumCulled = false; im.ctO = -0.2; im.ctSide = Math.abs(f.ctN.z) > 0.5; body.add(im); }
    if (!all) return;
    const P = K.p.map((q) => [q[0], Math.max(q[1], CH_CT_GAP)]), E = [], v = (i, s) => [P[i][0], P[i][1], K.w[i] * s], a = [], b = [], c = [], ix = [];
    for (const s of [1, -1]) { for (let i = 0; i < 7; i++) E.push([v(i, s), v(i + 1, s)]); E.push([v(2, s), v(5, s)]); } for (let i = 0; i < 8; i++) E.push([v(i, 1), v(i, -1)]);
    E.forEach(([p, q], n) => { for (const k of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) { a.push(...p); b.push(...q); c.push(...k); } const o = n * 4; ix.push(o, o + 1, o + 2, o, o + 2, o + 3); });
    const G = new THREE.BufferGeometry(); G.setAttribute('position', new THREE.Float32BufferAttribute(a, 3)); G.setAttribute('pb', new THREE.Float32BufferAttribute(b, 3)); G.setAttribute('co', new THREE.Float32BufferAttribute(c, 2)); G.setIndex(ix);
    const L = new THREE.Mesh(G, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, uniforms: { w: { value: I.w * I.in2 }, lift: { value: I.lift }, col: { value: col } },
      vertexShader: 'attribute vec3 pb; attribute vec2 co; uniform float w, lift; varying vec2 q; varying float len; void main() { vec4 A = modelViewMatrix * vec4(position, 1.0), B = modelViewMatrix * vec4(pb, 1.0); vec2 d = B.xy - A.xy; len = length(d); d = len > 1e-4 ? d / len : vec2(1.0, 0.0); vec2 n = vec2(-d.y, d.x); float r = w * 1.3; vec4 C = co.x < 0.0 ? A : B; q = vec2(co.x < 0.0 ? -r : len + r, co.y * r); C.xy += d * co.x * r + n * co.y * r; C.z += lift; gl_Position = projectionMatrix * C; }',
      fragmentShader: 'uniform float w; uniform vec3 col; varying vec2 q; varying float len; void main() { float d = length(vec2(q.x - clamp(q.x, 0.0, len), q.y)); float k = clamp((w - d) / fwidth(q.y) + 0.5, 0.0, 1.0); if (k < 0.01) discard; gl_FragColor = vec4(col, k); #include <colorspace_fragment>\\n}'.replace(' #include', '\\n#include') }));
    L.frustumCulled = false; L.ctO = 0.1; body.add(L);
  }
""")
rep("const mk = (a0, up, name) => {", "const mk = (a0, up, name, all) => {")
rep("o.ctN.normalize(); } g.add(body);", "o.ctN.normalize(); } chCtInk(body, K, all); g.add(body);")
rep("L: [mk(0, UP, '눕힘'), mk(Math.PI, new THREE.Vector3(0, 1, 0), '안 눕힘')] }", "L: [mk(0, UP, '1. 외곽만', false), mk(Math.PI, UP, '2. 모든 면', true)] /* c1738: 눕힌 차만 */ }")
rep("k = (n.x * ct + n.z * sn) * L.x + n.y * L.y + (n.z * ct - n.x * sn) * L.z; o.material.ctK.value = Math.max(0, Math.min(1, k / L.y)); }", "k = (n.x * ct + n.z * sn) * L.x + n.y * L.y + (n.z * ct - n.x * sn) * L.z; o.material.ctK.value = Math.max(0, Math.min(1, k / L.y)); } else if (o.ctSide) o.visible = Math.abs(ct) > CH_CT_INK.thin;   /* c1738: 정확히 앞 · 뒤에서 볼 때 옆면 바퀴 선의 잔점 없애기 */")
rep("o.renderOrder = ro - (o.material.depthWrite ? 0 : 0.1); }", "o.renderOrder = ro + (o.ctO || (o.material.depthWrite ? 0 : -0.1)); }")
rep("addScaledVector(BACK, camDist);   // 카메라는 나를 정면으로", "addScaledVector(BACK, CH_CT ? chCtCam() /* c1738 */ : camDist);   // 카메라는 나를 정면으로")
io.open('c1738_patch.py', 'w', encoding='utf-8').write('C1738_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
