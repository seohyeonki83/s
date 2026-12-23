# c1722: 감전된 건트럭 · 탱크 · 장갑차가 그림째 깜빡인다 · 건트럭2 전기 줄기를 굵게 · 이미 쏜 포탄은 주인이 죽어도 끝까지 날아간다
import io
S = io.open('c1721.mjs', encoding='utf-8').read(); R = []
def rep(o, n):
    global S
    assert S.count(o) == 1, (S.count(o), o[:110]); S = S.replace(o, n); R.append((o, n))
# 깜빡임
rep("    const B = M.body, on = !!(B && B.stunT > 0 && B.hp > 0);\n    if (!on && !M.zapOn) return;\n", "    const B = M.body; chZapW(M, !!(B && B.stunT > 0 && B.hp > 0));\n  }\n  function chZapW(M, on) {                      // c1722: 붙은 그림 전부 하얗게 깜빡 — 공장 · 보스 차량 같이\n    if (!on && !M.zapOn) return;\n")
rep("M.zapL = []; M.g.traverse((m) => {", "M.zapL = []; for (const G of [M.g, M.tkB]) if (G) G.traverse((m) => {")
rep("      K0.material.color.setHex(car.stunT > 0 && Math.floor(clock * 14) % 2 ? 0xc8f0ff : car.dozer ?", "      chZapW(car, car.stunT > 0);   /* c1722: 옛 몸통만 깜빡여서 건트럭 · 탱크 · 장갑차는 안 보였다 */ if (!(car.stunT > 0)) K0.material.color.setHex(car.dozer ?")
rep("  function chTankDead(car) {\n", "  function chTankDead(car) {\n    chZapW(car, false);   /* c1722: 감전 중에 부서져도 원래 색에서 그을린다 */\n")
# 전기 줄기
rep("  function chTc2Bolt(x0, z0, x1, z1) {", """  function chTc2Rib(P, w, life) {               // c1722: 전기 줄기 — 옅은 하늘빛 띠 + 하얀 심 (실선은 1픽셀이라 안 보였다)
    const G = new THREE.Group();
    for (const [k, col, op, o] of [[1, 0x7cc4e6, 0.6, 6], [0.4, 0xf2fbff, 1, 6.01]]) { const v = [], ix = [];
      P.forEach((p, i) => { const a = P[Math.max(0, i - 1)], b = P[Math.min(P.length - 1, i + 1)], dx = b.x - a.x, dz = b.z - a.z, l = Math.hypot(dx, dz) || 1, h = w * k / 2 * (i && i < P.length - 1 ? 1 : 0.35); v.push(p.x - dz / l * h, p.y, p.z + dx / l * h, p.x + dz / l * h, p.y, p.z - dx / l * h); if (i) { const q = i * 2; ix.push(q - 2, q - 1, q, q - 1, q + 1, q); } });
      const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(v, 3)); g.setIndex(ix);
      const m = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ color: col, transparent: true, opacity: op, depthTest: false, depthWrite: false, side: THREE.DoubleSide })); m.renderOrder = o; m.userData.o = op; m.frustumCulled = false; G.add(m); }
    scene.add(G); chC.bolt.push({ m: G, t: 0, d: life });
  }
  function chTc2Bolt(x0, z0, x1, z1) {""")
rep("    const m = new THREE.Line(new THREE.BufferGeometry().setFromPoints(P), new THREE.LineBasicMaterial({ color: 0xbff4ff, transparent: true, opacity: 1, depthTest: false, depthWrite: false })); m.renderOrder = 6; scene.add(m); chC.bolt.push({ m, t: 0 });\n    chSparks(x1, z1, 10, 0.5, 1.2);", "    chTc2Rib(P, 0.22, 0.45);\n    chSparks(x1, z1, 14, 0.5, 1.4);")
rep("B.m.material.opacity = Math.max(0, 1 - B.t / 0.3); if (B.t >= 0.3) { scene.remove(B.m); B.m.geometry.dispose(); B.m.material.dispose(); C.bolt.splice(i, 1); }", "for (const q of B.m.children) q.material.opacity = q.userData.o * Math.min(1, 1.6 * Math.max(0, 1 - B.t / B.d)); if (B.t >= B.d) { scene.remove(B.m); for (const q of B.m.children) { q.geometry.dispose(); q.material.dispose(); } C.bolt.splice(i, 1); }")
rep("const f = k / n, j = k && k < n ? 0.12 : 0; P.push(new THREE.Vector3(w.x + Math.cos(a) * 0.7 * f + rand(-j, j), w.y + rand(-j, j), w.z + Math.sin(a) * 0.7 * f + rand(-j, j))); }", "const f = k / n, j = k && k < n ? 0.15 : 0; P.push(new THREE.Vector3(w.x + Math.cos(a) * 0.95 * f + rand(-j, j), w.y, w.z + Math.sin(a) * 0.95 * f + rand(-j, j))); }")
rep("          const m = new THREE.Line(new THREE.BufferGeometry().setFromPoints(P), new THREE.LineBasicMaterial({ color: 0xbff4ff, transparent: true, opacity: 1, depthTest: false, depthWrite: false })); m.renderOrder = 6; scene.add(m); C.bolt.push({ m, t: 0.15 }); }", "          chTc2Rib(P, 0.13, 0.22); }")
# 포탄
rep("if (!(o && o.kind === 'citizen' && o.hp > 0 && bodies.includes(o))) { scene.remove(S.ret); if (S.shell) scene.remove(S.shell); C.sh2.splice(i, 1); continue; } /* c1631: 박격포가 죽는 순간 조준점 · 날아가던 포탄 전부 사라진다 */", "if (!S.up && !(o && o.kind === 'citizen' && o.hp > 0 && bodies.includes(o))) { scene.remove(S.ret); C.sh2.splice(i, 1); continue; } /* c1722: 박격포가 죽으면 아직 안 쏜 조준점만 사라진다 — 이미 쏜 포탄은 끝까지 날아가 터진다 */")
rep("for (const S of car.bSh || []) if (S.shell) scene.remove(S.shell); car.bSh = []; if (car.tkG)", "car.bSh = (car.bSh || []).filter((S) => S.up); /* c1722: 이미 쏜 포탄은 끝까지 날아간다 */ if (car.tkG)")
rep("{ scene.remove(car.g); if (car.big) chBtkGone(car); }", "{ scene.remove(car.g); if (car.big) { for (const S of car.bSh || []) if (S.shell) scene.remove(S.shell); car.bSh = []; chBtkGone(car); } }")
io.open('c1722_patch.py', 'w', encoding='utf-8').write('C1722_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
