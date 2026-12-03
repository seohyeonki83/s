import pathlib, re
s = pathlib.Path('c938.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b) if n == 1 else (a, b, n))
def line(anchor):                              # 그 글이 든 줄 전체 (한 줄뿐이어야 한다)
    assert s.count(anchor) == 1, (anchor[:90], s.count(anchor))
    i = s.index(anchor); a = s.rfind('\n', 0, i) + 1; b = s.find('\n', i); return s[a:b]
def subs(anchor, pairs):
    L = line(anchor); N = L
    for x, y in pairs:
        assert N.count(x) == 1, (anchor[:60], x[:80], N.count(x)); N = N.replace(x, y)
    rep(L, N)
def sub(anchor, x, y): subs(anchor, [(x, y)])
def cut(a, z):
    assert s.count(a) == 1 and s.count(z) == 1, (a[:60], s.count(a), z[:60], s.count(z))
    i = s.index(a); j = s.index(z); assert i < j; return s[i:j]

# 저격수 레이저 — 빨간 점에서 노리는 좀비까지 (가산 · 맨 위)
rep("  function draw(dt) {", """  const chLzGeo = new THREE.PlaneGeometry(1, 1).rotateX(-Math.PI / 2), chLz = [];   /* c939: 저격수 레이저 (몸에 안 붙이고 매 프레임 따로 그린다) */
  const chLzMat = (w, op) => new THREE.MeshBasicMaterial({ color: 0xff2a2a, transparent: true, opacity: op, blending: THREE.AdditiveBlending, depthTest: false, depthWrite: false });
  function chLzTick() {
    let n = 0;
    for (const b of bodies) {
      if (!b.sniper || b.kind !== 'citizen' || !b.mark || !b.mark.visible || !b.mark.parent || b.hp <= 0 || b.sleep || b.stunT > 0) continue;
      const z = nearestZombie(b, b.boostT > 0 ? b.boostSight : b.fb ? b.sight0 : b.sight, true); if (!z) continue;
      if (!chLz[n]) { const core = new THREE.Mesh(chLzGeo, chLzMat(0, 1)), glow = new THREE.Mesh(chLzGeo, chLzMat(0, 0.35)); core.renderOrder = 1001; glow.renderOrder = 1000; scene.add(core, glow); chLz[n] = { core, glow }; }
      const L = chLz[n++], x0 = b.foot.x, z0 = b.foot.z, x1 = z.foot.x, z1 = z.foot.z, d = Math.hypot(x1 - x0, z1 - z0), a = Math.atan2(z1 - z0, x1 - x0);
      for (const [m, w] of [[L.core, 0.05], [L.glow, 0.2]]) { m.visible = true; m.position.set((x0 + x1) / 2, RADIUS, (z0 + z1) / 2); m.rotation.set(0, -a, 0); m.scale.set(d, 1, w); }
    }
    for (let i = n; i < chLz.length; i++) chLz[i].core.visible = chLz[i].glow.visible = false;
  }
  function draw(dt) {""")
rep("    draw(dt);\n", "    draw(dt); if (CHAPTER) chLzTick();   /* c939 */\n")
pathlib.Path('c939_patch.py').write_text('C939_R = ' + repr(R) + '\n')
print(len(R))
