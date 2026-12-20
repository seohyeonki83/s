import pathlib
s = pathlib.Path('c1564.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("c.sight *= 0.85 * 2 / 3 * 0.8 /*", "c.sight *= 0.85 * 2 / 3 * 0.8 * 2 / 3 /* c1565: 3분의 1 더 줄임 */ /*")
rep("Math.random() < 0.5 ? ['tr', 'tr'] : ['tr', 'robot'])", "Math.random() < 0.5 ? ['tr', 'tr'] : ['tr', 'trbot']) /* c1565: 0단계는 군사 로봇 대신 훈련 로봇 */")
rep("hunt(t === 'tr' ? chTcTrainee(x, z) : chTcGun(x, z, t))", "hunt(t === 'tr' ? chTcTrainee(x, z) : t === 'trbot' ? chTcTrBot(x, z) : chTcGun(x, z, t))")
rep("function chTcTrainee(x, z) {", """function chTcTrBot(x, z) {   /* c1565: 훈련 로봇 — 군사 로봇 몸 · 근접 충격 펀치 · 체력 = 경찰 · 공격력 = 주황 */
    const c = chTcGun(x, z, 'attacker'); c.tcU = 'trbot'; chRobotAny = true; c.robot = true; c.noLure = true; c.hp = c.maxHp = c.maxHp * 0.8478 /* 경찰 ÷ 주황 */; c.dmgK = 1 / 0.97 /* 로봇이라 빠지는 3%를 되돌린다 */;
    c.mesh.geometry = chRSqGeo; c.mesh.material.color.setHex(0x6f7780); c.baseCol = 0x6f7780;
    const g = new THREE.Group(), P = new THREE.Group(), pl = (w, h, x, col, o) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h).translate(x, 0, 0), new THREE.MeshBasicMaterial({ color: col, transparent: true, depthTest: false, depthWrite: false })); m.renderOrder = 1 + o; return m; };
    g.add(pl(0.2, 0.26, 0.32, 0x2a2f35, 0)); P.add(pl(0.3, 0.09, 0.5, 0x9aa1a8, 0.001)); P.add(pl(0.16, 0.34, 0.68, 0xd8a52b, 0.002)); P.add(pl(0.05, 0.34, 0.77, 0x2a2f35, 0.003)); g.add(P);
    g.position.z = 0.012; c.mesh.add(g); c.aimGun = g; c.tcFist = P; c.r = BODY * 1.35 * CH_UK * 1.2; c.halfH = RADIUS * 1.35; c.mesh.scale.setScalar(1.35) /* 몸 크기 = 군사 로봇 */; chRoboBody(c); return c;
  }
  function chTcTrainee(x, z) {""")
rep("b.mesh.position.x += b.lungeX * LUNGE * k * (b.jkR ? 2 : 1)", "if (b.tcFist) b.tcFist.position.x = 0.3 * k /* c1565: 훈련 로봇 — 몸은 거의 그대로, 주먹만 앞으로 툭 */; b.mesh.position.x += b.lungeX * LUNGE * k * (b.jkR ? 2 : b.tcFist ? 0.25 : 1)")
rep("b.mesh.position.z += b.lungeZ * LUNGE * k * (b.jkR ? 2 : 1);", "b.mesh.position.z += b.lungeZ * LUNGE * k * (b.jkR ? 2 : b.tcFist ? 0.25 : 1);")
pathlib.Path('c1565_patch.py').write_text('C1565_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
