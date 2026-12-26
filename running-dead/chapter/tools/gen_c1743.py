# c1743: 자동차 테스트 창고 — 뒤쪽 문은 지붕에 가려지는 동안 반투명으로 비친다 · 지붕 위 창문과 굵은 선 없애기 (바깥 테두리와 얇은 줄무늬만)
import io
S = io.open('c1742.mjs', encoding='utf-8').read(); R = []
def rep(o, n):
    global S
    assert S.count(o) == 1, (S.count(o), o[:110]); S = S.replace(o, n); R.append((o, n))
rep("lift: { value: I.lift }, col: { value: col } },", "lift: { value: I.lift }, col: { value: col }, al: { value: 1 } },")
rep("fragmentShader: 'uniform float w; uniform vec3 col; varying vec2 q;", "fragmentShader: 'uniform float w, al; uniform vec3 col; varying vec2 q;")
rep("gl_FragColor = vec4(col, k); #include", "gl_FragColor = vec4(col, k * al); #include")
rep("  function chCtHouse(", "  const CH_CT_GH = { door: 0.42, ink: 0.5, sill: 0.45 };   // c1743: 가려진 문이 비치는 정도 — 문 · 문 테두리 · 문턱 줄무늬\n  function chCtHouse(")
a = S.index(" for (const u of [len * 0.25, len * 0.75])"); b = S.index("\n", a); o = S[a:b]; assert o.endswith("});"), o[-20:]
rep(o, " });")
rep("E = [[[-xe, yr, 0], [xe, yr, 0]]];", "E = [], up = (nx, nz) => nx * sn + nz * ct > H.front ? f : 0;   // c1743: 용마루 선 없음 · 테두리는 한 줄만 (우리 쪽을 보는 변 = 아래 모서리, 뒤쪽 = 위 모서리)")
rep("E.push([[-xe, ye, ze * s], [xe, ye, ze * s]], [[-xe, ye - f, ze * s], [xe, ye - f, ze * s]]);", "{ const y = ye - up(0, s); E.push([[-xe, y, ze * s], [xe, y, ze * s]]); }")
rep("E.push([[x, ye, ze * s], [x, yr, 0]], [[x, ye - f, ze * s], [x, yr - f, 0]], [[x, ye - f, ze * s], [x, ye, ze * s]]);", "{ const d = up(Math.sign(x), 0); E.push([[x, ye - d, ze * s], [x, yr - d, 0]], [[x, ye - f, ze * s], [x, ye, ze * s]]); }")
rep("      ink(Rf, E);", "      ink(Rf, E).material.uniforms.lift.value = I.lift * 3;   // 용마루 끝에서 테두리가 지붕에 파묻히지 않게")
rep("q.rotation.y -= Math.atan2(S.nz, S.nx); }", "q.rotation.y -= Math.atan2(S.nz, S.nx); S.sill = q; }")
rep("o.renderOrder = ro + (o.ctO || 0); }); }", """o.renderOrder = ro + (o.ctO || 0); }); }
    for (const S of B.ctS) { if (!S.door || S.front) continue; const on = B.roof.visible, K = on ? CH_CT_GH : { door: 1, ink: 1, sill: 1 }, k = on ? ro : null; if (S.gh === k) continue; S.gh = k;   // c1743: 뒤쪽 문 — 지붕에 가려진 동안 건물 위에 반투명으로
      const G = S.door.ct.G, F = G.children.filter((o) => o.isMesh); F[0].visible = !on; for (const m of S.door.ct.mats) { m.opacity = K.door; m.depthTest = !on; }
      for (const o of F) { o.renderOrder = ro + (on ? 0.05 : 0) + (o.ctO || 0); if (o.material.uniforms) { o.material.uniforms.al.value = K.ink; o.material.depthTest = !on; } }
      S.sill.material.opacity = K.sill; S.sill.renderOrder = on ? ro + 0.04 : -0.49; }""")
io.open('c1743_patch.py', 'w', encoding='utf-8').write('C1743_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
