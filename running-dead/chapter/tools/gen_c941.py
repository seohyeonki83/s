import pathlib, re
s = pathlib.Path('c940.mjs').read_text()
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

# 1) 저격수 총은 레이저와 같은 대상을, 화면에 보이는 방향 그대로 겨눈다
A = s.index("  function chGunAim(b) {"); Z = s.index("\n  }\n", A) + 5
rep(s[A:Z], """  const chGunP0 = new THREE.Vector3(), chGunP1 = new THREE.Vector3();
  const chLzOn = (b) => b.sniper && b.lzZ && clock - b.lzT < 0.4 && isZombie(b.lzZ) && b.lzZ.hp > 0 && !(b.stunT > 0) && !b.sleep;   /* c941: 레이저 켜짐 조건 (총도 같은 걸 본다) */
  const chMid = (b, v) => v.copy(b.foot).addScaledVector(UP, b.halfH || RADIUS);   /* 몸 그림 가운데 (메시 위치와 같은 식) */
  function chGunAim(b) {                       // c436: 샷건 · 로봇 총이 늘 앞(노리는 쪽, 없으면 가는 쪽)을 향한다 (화면에서)
    const t = chLzOn(b) ? b.lzZ : b.foe || b.shotAt;
    if (t && t.foot) {   /* c941: 화면에 찍힌 두 몸 가운데를 잇는 방향 그대로 (원근 포함) — 레이저와 정확히 한 줄 */
      chMid(b, chGunP0).project(camera); chMid(t, chGunP1).project(camera);
      const sx = (chGunP1.x - chGunP0.x) * camera.aspect, sy = chGunP1.y - chGunP0.y;
      if (Math.abs(sx) + Math.abs(sy) > 1e-6) { b.aimGun.rotation.z = Math.atan2(sy, sx); return; }
    }
    const dx = b.vel.x, dz = b.vel.y;
    if (Math.abs(dx) + Math.abs(dz) < 1e-4) return;
    chGunQ.copy(camera.quaternion).invert(); chGunV.set(dx, 0, dz).applyQuaternion(chGunQ); b.aimGun.rotation.z = Math.atan2(chGunV.y, chGunV.x);
  }
""")
# 2) 레이저: 총구 끝(총 그림 끝점)에서 대상 몸 가운데까지, 카메라를 보는 띠
A = s.index("  const chLzGeo = new THREE.PlaneGeometry(1, 1).rotateX(-Math.PI / 2), chLz = [];"); Z = s.index("  function draw(dt) {", A)
rep(s[A:Z], """  const chLz = [], chLzA = new THREE.Vector3(), chLzB = new THREE.Vector3(), chLzS = new THREE.Vector3(), chLzF = new THREE.Vector3();   /* c941 · c939: 저격수 레이저 (몸에 안 붙이고 매 프레임 따로) */
  const chLzMat = (op) => new THREE.MeshBasicMaterial({ color: 0xff2a2a, transparent: true, opacity: op, blending: THREE.AdditiveBlending, depthTest: false, depthWrite: false, side: THREE.DoubleSide });
  const chLzMesh = (op, ro) => { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(new Float32Array(12), 3)); g.setIndex([0, 1, 2, 2, 1, 3]); const m = new THREE.Mesh(g, chLzMat(op)); m.renderOrder = ro; m.frustumCulled = false; scene.add(m); return m; };
  const CH_MUZ = { sniper: 1.23 };   /* 총 그림 끝 (CH_GUN_SHAPE 마지막 조각 끝 1.21 + 그림 밀림 0.02) */
  function chLzTick() {
    let n = 0; chLzF.set(0, 0, -1).applyQuaternion(camera.quaternion);
    for (const b of bodies) {
      if (b.kind !== 'citizen' || !b.mark || !b.mark.visible || !b.mark.parent || b.hp <= 0 || !b.aimGun || !chLzOn(b)) continue;
      const z = b.lzZ;
      chGunAim(b); b.mesh.updateMatrixWorld(true); chLzA.set(CH_MUZ.sniper, 0, 0); b.aimGun.localToWorld(chLzA);   /* 총구 끝 (총과 같은 판 위) */
      chMid(z, chLzB);
      chLzS.subVectors(chLzB, chLzA).cross(chLzF); if (chLzS.lengthSq() < 1e-8) continue; chLzS.normalize();
      if (!chLz[n]) chLz[n] = { core: chLzMesh(1, 1001), glow: chLzMesh(0.35, 1000) };
      const L = chLz[n++];
      for (const [m, w] of [[L.core, 0.05], [L.glow, 0.2]]) {
        const p = m.geometry.attributes.position, h = w / 2;
        p.setXYZ(0, chLzA.x + chLzS.x * h, chLzA.y + chLzS.y * h, chLzA.z + chLzS.z * h); p.setXYZ(1, chLzA.x - chLzS.x * h, chLzA.y - chLzS.y * h, chLzA.z - chLzS.z * h);
        p.setXYZ(2, chLzB.x + chLzS.x * h, chLzB.y + chLzS.y * h, chLzB.z + chLzS.z * h); p.setXYZ(3, chLzB.x - chLzS.x * h, chLzB.y - chLzS.y * h, chLzB.z - chLzS.z * h);
        p.needsUpdate = true; m.visible = true;
      }
    }
    for (let i = n; i < chLz.length; i++) chLz[i].core.visible = chLz[i].glow.visible = false;
  }
""")
pathlib.Path('c941_patch.py').write_text('C941_R = ' + repr(R) + '\n')
print(len(R))
