import pathlib
s = pathlib.Path('c1535.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))

# ── 1. 공장 지붕 기관포 — 앞 기관포와 같은 납작한 디자인 (포좌 + 도는 포신)
rep("   // 건트럭 지붕 터렛과 같은 크기\n    const i = bodies.indexOf(t); if (i >= 0) bodies.splice(i, 1);",
    """   // 건트럭 지붕 터렛과 같은 크기
    { t.mesh.geometry = chREmpty; t.mesh.traverse((m) => { if (m !== t.mesh && m.isMesh) m.visible = false; });   /* c1536: 앞 기관포와 같은 납작한 그림 */
      const P = (w, h) => new THREE.PlaneGeometry(w, h).rotateX(-Math.PI / 2), C = (r, n) => new THREE.CircleGeometry(r, n).rotateX(-Math.PI / 2), add = (m, px, pz, par) => { m.position.set(px, 0, pz); par.add(m); return m; }, F = (w, h, col, ro) => chTbFlat(P(w, h), col, ro), D = (r, n, col, ro) => chTbFlat(C(r, n), col, ro);
      const G2 = new THREE.Group(), gun = new THREE.Group(); add(G2, CH_TC_RT_X, 0, M.g); add(F(0.98, 1.2, 0x1a1d21, -0.4375), 0, 0, G2); add(F(0.84, 1.06, 0x5d4a36, -0.437), 0, 0, G2); for (const q of [-0.43, 0.43]) add(F(0.84, 0.09, 0xb8893a, -0.4365), 0, q, G2); add(D(0.36, 18, 0x23272c, -0.436), 0, 0, G2); add(gun, 0, 0, G2); add(D(0.27, 18, 0x4a4f57, -0.4355), 0, 0, gun); for (const q of [-0.09, 0, 0.09]) add(F(0.62, 0.055, 0x0d0f12, -0.435), 0.42, q, gun); add(F(0.1, 0.3, 0x0d0f12, -0.4345), 0.7, 0, gun); add(D(0.12, 12, 0x6b7380, -0.434), 0, 0, gun); t.tcG = { gun }; }
    const i = bodies.indexOf(t); if (i >= 0) bodies.splice(i, 1);""")
rep("    t.mesh.visible = true; t.mesh.position.copy(t.foot).addScaledVector(UP, 0.06);   // 지붕 위에 납작하게",
    "    if (t.tcG) { const q = t.burstN > 0 && t.burstZ ? t.burstZ : t.foe; if (q && q.foot) t.tcG.gun.rotation.y = -Math.atan2(q.foot.z - t.foot.z, q.foot.x - t.foot.x) - M.g.rotation.y; }   /* c1536: 지붕 기관포 포신이 노리는 쪽으로 */\n    t.mesh.visible = true; t.mesh.position.copy(t.foot).addScaledVector(UP, 0.06);   // 지붕 위에 납작하게")

pathlib.Path('c1536_patch.py').write_text('C1536_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
