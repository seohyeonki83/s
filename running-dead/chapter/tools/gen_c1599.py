import pathlib
s = pathlib.Path('c1598.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("    for (const M of L) { if (M.tcW === undefined)", """    for (const M of L) chTcZapFx(M, dt);   /* c1599: 감전된 보스 — 덩치 전체에 감전 이펙트 */
    for (const M of L) { if (M.tcW === undefined)""")
rep("  function chSparks(x, z, n, y = 0.6, k = 1) {", """  function chTcZapFx(M, dt) {                  // c1599: 감전된 보스 몸 — 몸 전체가 하늘색으로 깜빡 + 몸 위 여기저기 스파크 (몸 그림이 따로라 몸통 색 깜빡임이 안 보였다)
    const B = M.body, on = !!(B && B.stunT > 0 && B.hp > 0);
    if (!M.zapG) { if (!on) return; const m = new THREE.Mesh(new THREE.PlaneGeometry(2, 2).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ color: 0x8fe3ff, transparent: true, opacity: 0.5, depthWrite: false, blending: THREE.AdditiveBlending })); m.position.y = 1.6; m.renderOrder = 5; M.g.add(m); M.zapG = m; M.zapT = 0; }
    const m = M.zapG; m.visible = on && Math.floor(clock * 14) % 2 === 0; if (!on) return;
    m.scale.set(M.hx + 0.15, 1, (M.hz || 1.2) + 0.15);
    if ((M.zapT -= dt) <= 0) { M.zapT = 0.07; const [x, z] = chTcW(M, rand(-M.hx, M.hx), rand(-(M.hz || 1.2), M.hz || 1.2)); chSparks(x, z, 3, rand(0.6, 1.4), 0.8); }
  }
  function chSparks(x, z, n, y = 0.6, k = 1) {""")
pathlib.Path('c1599_patch.py').write_text('C1599_R = ' + repr(R) + '\n')
print('GEN_OK', len(R))
