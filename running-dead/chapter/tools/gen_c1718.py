# c1718: 군수공장 변신 — 마지막 부품이 자리 잡는 순간 카메라가 바로 나에게 돌아온다 (멈춰 있던 0.5초 · 남던 꼬리 · 느린 출발 제거)
import io
S = io.open('c1717.mjs', encoding='utf-8').read(); R = []
def rep(o, n):
    global S
    assert S.count(o) == 1, (S.count(o), o[:110]); S = S.replace(o, n); R.append((o, n))
rep("    const np = W1.ws.length >> 1; let smT = 0, spT = 0;\n", """    const np = W1.ws.length >> 1; let smT = 0, spT = 0;
    const uE = Math.min(1, Math.max(0.5, 0.54 + (np - 1) * 0.035, ...pops.map((p) => p.u0 + (p.arm ? 0.14 : 0.11))));   // c1718: 마지막 움직임이 끝나는 때
    const rings = () => { const tt = performance.now() / 1000; for (const h of hl) { const q = (tt - h.t0) / 0.42; if (q < 0) continue; if (!h.m) { h.m = chTbFlat(new THREE.RingGeometry(0.8, 1, 40).rotateX(-Math.PI / 2), 0xffd24a, -0.4, 0.95); h.m.position.set(h.x, 0.09, h.z); scene.add(h.m); } h.m.visible = q < 1; h.m.scale.setScalar(h.r * (0.35 + 1.1 * q)); h.m.material.opacity = 0.95 * Math.max(0, 1 - q); } };   /* c1547: 새 무기 자리 고리 · c1718: 카메라가 돌아오는 동안에도 마저 퍼진다 */
""")
i = S.index("        for (const h of hl) { const q = (tt - h.t0) / 0.42;"); j = S.index("/* c1547: 새 무기 자리 고리 */", i) + len("/* c1547: 새 무기 자리 고리 */")
rep(S[i:j], "        rings();")
rep("    return {\n      back,\n", "    return {\n      back, uE, rings, off() { for (const h of hl) if (h.m) scene.remove(h.m); hl.length = 0; },\n")
rep("if (u > 0.95) once('fin'", "if (u > uE - 0.05) once('fin'")
rep("scene.remove(ring); for (const h of hl) if (h.m) scene.remove(h.m); chTcLvLook(M, k);", "scene.remove(ring); chTcLvLook(M, k);")
rep("      if (u >= 1) { U.tr.end(); U.ph = 2; U.t0 = now; } }\n", "      if (u >= U.tr.uE) { U.tr.end(); U.ph = 3; U.t0 = now; U.d3 = camDist; U.fx = camOff.x; U.fz = camOff.y; } }   /* c1718: 끝나자마자 바로 돌아간다 */\n")
i = S.index("    else if (U.ph === 2) { if (now - U.t0 > 500)"); j = S.index("\n", i) + 1
rep(S[i:j], "")
rep("/ 0.6), e = ez(t); camDist = U.dz + (U.d0 - U.dz) * e;", "/ 0.6), e = 1 - Math.pow(1 - t, 3) /* c1718: 느린 출발 없이 */; U.tr.rings(); camDist = U.d3 + (U.d0 - U.d3) * e;")
rep("if (t >= 1) { camDist = U.d0; camOff.set(0, 0); chTcUpOn = false;", "if (t >= 1) { U.tr.off(); camDist = U.d0; camOff.set(0, 0); chTcUpOn = false;")
io.open('c1718_patch.py', 'w', encoding='utf-8').write('C1718_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
