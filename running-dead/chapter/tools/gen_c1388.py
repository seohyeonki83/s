import pathlib
s = pathlib.Path('c1387.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
# ── c1388: 타입 B 4단계 — 핵 게이지 (20초) · 기술 4가지 (테이저건 · 고기 던지기 · 회복가스 · 충격파) — 모두 10단계 세기 ──
rep(r"""    if (CHAPTER && z.bombing) { chBombStep(z, dt); return; }   // c272: 자폭 돌진 중""",
    r"""    if (CHAPTER && z.tbStun > 0) { chTbStunStep(z, dt); return; }   /* c1388: 핵 테이저건 — 감전 */
    if (CHAPTER && z.bombing) { chBombStep(z, dt); return; }   // c272: 자폭 돌진 중
    if (CHAPTER && z.tbLure && z !== me && chTbLureStep(z, dt)) return;   /* c1388: 고기에 홀린 동료 */""")
rep(r"""const [ax, ay] = toScreen(me.foot.x, me.foot.z, W, H);""",
    r"""const [ax, ay] = toScreen(zp.from ? zp.from.x : me.foot.x, zp.from ? zp.from.z : me.foot.z, W, H);   /* c1388: 핵이 쏜 번개 */""")
rep(r"""    chTbMkTick(dt); chTbShSync();
  }""",
    r"""    chTbMkTick(dt); chTbShSync(); chTbSkTick(dt);
  }
  // ── c1388: 핵 게이지 · 기술 (10단계 세기) ──
  const CH_TB_SK_T = 20, CH_TB_SK = ['taser', 'meat', 'heal', 'wave'];
  const CH_TB_TZ_N = 6, CH_TB_TZ_T = 2;   // 테이저건 10단계 — 6명 · 2초
  const CH_TB_MEAT_T = 6;   // 고기 = 현금 10단계 — 유혹 6초 · 알아채는 거리 = 내 인지거리의 150%
  const CH_TB_HEAL = 0.02;   // 회복가스 — 초당 최대 체력의 2%
  const chTbSense = () => (me && me.sense) || SIGHT;
  let chTbRingGeo = null, chTbMeatTex = null;
  function chTbGauge(c) {                       // 핵 위 둥근 게이지 — 24칸이 시계 방향으로 찬다
    if (!chTbRingGeo) chTbRingGeo = Array.from({ length: 24 }, (_, i) => new THREE.RingGeometry(0.27, 0.4, 3, 1, Math.PI / 2 - (i + 1) * Math.PI / 12, Math.PI / 12 * 0.86));
    const g = new THREE.Group(), mk = (geo, col, ro, op) => { const m = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ color: col, transparent: true, opacity: op, depthTest: false, depthWrite: false })); m.renderOrder = ro; g.add(m); return m; };
    mk(new THREE.CircleGeometry(0.46, 24), 0x0b0610, UI + 2, 0.78); g.seg = chTbRingGeo.map((geo) => mk(geo, 0xff3df0, UI + 3, 1)); g.dot = mk(new THREE.CircleGeometry(0.13, 12), 0xffffff, UI + 3, 1);
    g.quaternion.copy(camera.quaternion); g.visible = false; scene.add(g); return g;
  }
  function chTbSkInit() { const n = chB.cores.length; chB.cores.forEach((c, i) => { c.skT = -i * CH_TB_SK_T / n; c.skG = chTbGauge(c); }); chB.fx = []; chB.gas = []; chB.meat = []; chB.skLog = []; }
  function chTbSkTick(dt) {
    if (!chB.fx) chTbSkInit();
    for (const c of chB.cores) { const G = c.skG; if (!G) continue;
      if (!chTbAlive(c)) { scene.remove(G); c.skG = null; continue; }
      if (chB.act && !chSf.won && !chRunOver) { c.skT += dt; if (c.skT >= CH_TB_SK_T) { c.skT -= CH_TB_SK_T; chTbSkill(c, window.__tbSk || CH_TB_SK[Math.floor(Math.random() * CH_TB_SK.length)]); } }
      const p = Math.max(0, c.skT) / CH_TB_SK_T, n = Math.floor(p * 24 + 1e-6), hot = p > 0.85 && Math.sin(clock * 18) > 0;
      G.visible = c.mesh.visible && chB.act; if (!G.visible) continue;
      G.position.copy(c.foot).addScaledVector(UP, (c.halfH || RADIUS) * 2 + 0.95);
      for (let i = 0; i < 24; i++) { G.seg[i].visible = i < n; G.seg[i].material.color.setHex(hot ? 0xffffff : 0xff3df0); } G.dot.material.color.setHex(hot ? 0xff3df0 : c.skT < 0 ? 0x5a5a5a : 0xffffff); }
    chTbFxTick(dt); chTbGasTick(dt); chTbMeatTick(dt);
  }
  function chTbSkill(c, k) {
    chB.skLog.push([chB.cores.indexOf(c), k, +chB.actT.toFixed(1)]);
    const x = c.foot.x, z = c.foot.z; { const f = puffA(x, 1.0, z, 0xff3df0, 0.8, 3.4, 0.3, 0, 0, 0, 1); f.s.material.map = flashTex; f.peak = true; }
    if (k === 'taser') chTbTaser(c); else if (k === 'meat') chTbMeat(c); else if (k === 'heal') chTbHealGas(c); else chTbWave(c);
  }
  function chTbTaser(c) {                       // 테이저건 10단계 — 내 인지거리 안의 나 · 동료 6명 (가까운 순) 2초 감전
    const R = chTbSense(), L = [];
    for (const z of zombies) { if (z.mad || !(z.hp > 0) || z.tbStun > 0) continue; const d = Math.hypot(z.foot.x - c.foot.x, z.foot.z - c.foot.z); if (d <= R) L.push([d, z]); }
    L.sort((a, b) => a[0] - b[0]);
    for (const [, z] of L.slice(0, CH_TB_TZ_N)) { z.tbStun = CH_TB_TZ_T; z.tbStunFx = 0; z.vel.set(0, 0); if (z.mode === 'pounce') stopPounce(z); zaps.push({ to: z, t: 0.45, from: { x: c.foot.x, z: c.foot.z } }); chSparks(z.foot.x, z.foot.z, 8, 0.7, 0.7); }
    if (!L.length) chSparks(c.foot.x, c.foot.z, 10, 1.0, 1);
    chB.tzN = Math.min(L.length, CH_TB_TZ_N);
  }
  function chTbStunStep(z, dt) {                // 감전된 좀비 — 꼼짝 못 한다 (공격 쿨타임도 멈춘다)
    z.tbStun -= dt; z.vel.set(0, 0); z.pick = null;
    if ((z.tbStunFx -= dt) <= 0) { z.tbStunFx = 0.3; const f = puff(z.foot.x + rand(-0.25, 0.25), 0.7 + rand(-0.2, 0.3), z.foot.z + rand(-0.25, 0.25), 0xfff07a, 0.25, 0.9, 0.18, 0, 0, 0, 1); f.s.material.map = flashTex; f.peak = true; }
  }
  function chTbMeat(c) {                        // 고기 던지기 = 현금 10단계 — 남쪽 90도 부채꼴 · 내 인지거리의 2/3 ~ 1배 자리에 뼈 달린 썩은 고기 하나. 동료만 홀린다 (나는 안 홀린다)
    if (!chTbMeatTex) { const cv = document.createElement('canvas'); cv.width = cv.height = 128; const g = cv.getContext('2d');
      g.lineCap = 'round'; g.strokeStyle = '#1a120c'; g.lineWidth = 22; g.beginPath(); g.moveTo(70, 62); g.lineTo(108, 26); g.stroke(); g.strokeStyle = '#f3ead6'; g.lineWidth = 13; g.beginPath(); g.moveTo(70, 62); g.lineTo(108, 26); g.stroke();
      for (const [bx, by] of [[104, 17], [117, 30]]) { g.fillStyle = '#1a120c'; g.beginPath(); g.arc(bx, by, 12, 0, 6.3); g.fill(); g.fillStyle = '#f3ead6'; g.beginPath(); g.arc(bx, by, 8, 0, 6.3); g.fill(); }
      g.fillStyle = '#1a120c'; g.beginPath(); g.ellipse(50, 78, 44, 36, -0.6, 0, 6.3); g.fill(); g.fillStyle = '#7a3b2a'; g.beginPath(); g.ellipse(50, 78, 38, 30, -0.6, 0, 6.3); g.fill();
      g.fillStyle = '#5f7a2c'; g.beginPath(); g.ellipse(38, 88, 20, 14, -0.4, 0, 6.3); g.fill(); g.fillStyle = '#8fae3a'; for (const [px, py, pr] of [[30, 84, 5], [48, 94, 4], [60, 66, 5], [40, 64, 3]]) { g.beginPath(); g.arc(px, py, pr, 0, 6.3); g.fill(); }
      g.fillStyle = 'rgba(255,255,255,0.28)'; g.beginPath(); g.ellipse(62, 60, 12, 6, -0.6, 0, 6.3); g.fill();
      chTbMeatTex = new THREE.CanvasTexture(cv); chTbMeatTex.colorSpace = THREE.SRGBColorSpace; }
    const S = chTbSense(), a = Math.PI / 2 + rand(-Math.PI / 4, Math.PI / 4), r = S * rand(2 / 3, 1), x = c.foot.x + Math.cos(a) * r, z = c.foot.z + Math.sin(a) * r;
    const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: chTbMeatTex, transparent: true, depthTest: false, depthWrite: false })); s.renderOrder = UI - 1; s.scale.set(1.9, 1.9, 1); s.position.set(c.foot.x, 1.2, c.foot.z); scene.add(s);
    const zone = chTbFlat(new THREE.RingGeometry(0.985, 1, 64).rotateX(-Math.PI / 2), 0x9bd34a, -0.44, 0.55), R = S * 1.5; zone.scale.setScalar(R); zone.position.set(x, 0.04, z); scene.add(zone);
    const M = { x, z, x0: c.foot.x, z0: c.foot.z, s, zone, R, t: CH_TB_MEAT_T, fly: 0, T: 0.7, fx: 0, n: 0 };
    for (const q of zombies) { if (q === me || q.mad || !(q.hp > 0) || q.bombing) continue; if (Math.hypot(q.foot.x - x, q.foot.z - z) <= R) { q.tbLure = M; M.n++; } }   // 뿌리는 순간 딱 한 번 — 그때 거리 안에 있던 동료만 (현금과 같다)
    chB.meat.push(M); chB.meatN = M.n;
  }
  function chTbLureStep(z, dt) {                // 홀린 동료 — 다른 건 안 보고 고기로 달려가 그 둘레에 붙어 있는다
    const M = z.tbLure; if (!M || M.t <= 0 || M.gone) { z.tbLure = null; return false; }
    if (z.mode === 'pounce' || z.mode === 'bite') return false;   // 덮치는 중 · 무는 중이면 그것부터 끝낸다
    z.pick = null; z.aim = null; z.engaging = null;
    const d = Math.hypot(M.x - z.foot.x, M.z - z.foot.z);
    if (d > 0.75) steer(z.vel, toward(z, M.x, M.z, z.speed), ACCEL * dt); else steer(z.vel, wantV.set(0, 0), ACCEL * dt);
    return true;
  }
  function chTbMeatTick(dt) {
    for (let i = chB.meat.length - 1; i >= 0; i--) { const M = chB.meat[i];
      if (M.fly < M.T) { M.fly += dt; const u = Math.min(1, M.fly / M.T); M.s.position.set(M.x0 + (M.x - M.x0) * u, 0.5 + 4 * u * (1 - u) * 2.2, M.z0 + (M.z - M.z0) * u); M.s.material.rotation = u * 9; if (u >= 1) { M.s.material.rotation = 0; dust(M.x, M.z, 8, 1); } continue; }
      M.t -= dt; M.s.position.set(M.x, 0.5 + 0.06 * Math.sin(clock * 5), M.z); M.s.scale.setScalar(1.9 * (M.t < 0.25 ? Math.max(0.01, M.t / 0.25) : 1)); M.zone.material.opacity = 0.55 * Math.min(1, M.t / 0.6);
      if ((M.fx -= dt) <= 0) { M.fx = 0.25; puff(M.x + rand(-0.4, 0.4), 0.9, M.z + rand(-0.3, 0.3), 0x8fae3a, 0.2, 0.7, 0.9, rand(-0.2, 0.2), rand(0.6, 1.1), rand(-0.2, 0.2), 0.45); }   // 썩은 냄새
      if (M.t <= 0) { M.gone = true; scene.remove(M.s); M.s.material.dispose(); scene.remove(M.zone); M.zone.material.dispose(); chB.meat.splice(i, 1); } }
  }
  function chTbHealGas(c) {                     // 회복가스 — 내 재생가스 10단계와 같은 모양 (핵 자리에 · 같은 범위 · 같은 시간). 안에 있는 적은 초당 2% 회복 (기계 · 방패 로봇 포함 · 바리케이드 제외)
    const R = chGasR(10), T = chGasDur(0, 10), x = c.foot.x, z = c.foot.z;
    const mk = (tex, ro, k) => { const m = new THREE.Mesh(chGasGeo, new THREE.MeshBasicMaterial({ map: tex, color: 0x7dffb0, transparent: true, opacity: 0, depthTest: false, depthWrite: false })); m.renderOrder = ro; m.scale.setScalar(k); return m; };
    const grp = new THREE.Group(), parts = [mk(chGasTex, -0.455, 1), mk(chGasFogTex, -0.454, 1), mk(chGasFogTex, -0.453, 0.82)]; parts[2].rotation.y = 2.1;
    grp.add(...parts); grp.position.set(x, 0.03, z); grp.scale.setScalar(R * 0.15); scene.add(grp);
    chB.gas.push({ x, z, R, T, t: 0, hl: 0, pf: 0, grp, parts });
    for (let i = 0; i < 22; i++) { const a = i / 22 * 6.2832 + rand(-0.1, 0.1), v = R * 2.2 * rand(0.45, 1), f = puff(x, 0.4, z, i % 2 ? 0x57e08f : 0xb6ffd2, 0.9, rand(2.2, 3.0), rand(0.8, 1.1), Math.cos(a) * v, 0.3, Math.sin(a) * v, 0.5, rand(0, 0.05)); f.s.renderOrder = 4.5; }
  }
  function chTbGasTick(dt) {
    for (let i = chB.gas.length - 1; i >= 0; i--) { const g = chB.gas[i]; g.t += dt;
      if (g.t >= g.T + 0.05) { scene.remove(g.grp); for (const m of g.parts) m.material.dispose(); chB.gas.splice(i, 1); continue; }
      const k = Math.min(1, g.t / 0.35), e = 1 - (1 - k) * (1 - k), out = Math.max(0, Math.min(1, (g.T - g.t) / 0.6));
      g.grp.scale.setScalar(g.R * (0.15 + 0.85 * e)); for (const m of g.parts) m.material.opacity = out * k; g.parts[1].rotation.y += dt * 0.17; g.parts[2].rotation.y -= dt * 0.12;
      if ((g.pf -= dt) <= 0 && out >= 1) { g.pf = 0.12; const n = Math.max(1, Math.round(g.R * g.R / 26)); for (let j = 0; j < n; j++) { const a = Math.random() * 6.2832, r = g.R * 0.95 * Math.pow(Math.random(), 0.7); const f = puff(g.x + Math.cos(a) * r, 0.25, g.z + Math.sin(a) * r, Math.random() < 0.5 ? 0x57e08f : 0xb6ffd2, rand(0.8, 1.2), rand(2.0, 2.9), rand(1.3, 1.9), rand(-0.3, 0.3), rand(0.12, 0.35), rand(-0.3, 0.3), rand(0.22, 0.34)); f.s.renderOrder = -0.43; } }
      if ((g.hl += dt) >= CH_DOT_T) { g.hl -= CH_DOT_T;   // 1초마다 한 번 (내 재생가스와 같은 박자)
        for (const b of bodies) { if (b.kind !== 'citizen' || isZombie(b) || b.mad || b.shP || !(b.hp > 0) || !(b.maxHp > 0) || b.hp >= b.maxHp) continue; if (Math.hypot(b.foot.x - g.x, b.foot.z - g.z) >= g.R) continue;
          b.hp = Math.min(b.maxHp, b.hp + b.maxHp * CH_TB_HEAL * CH_DOT_T); chB.healN = (chB.healN || 0) + 1; if (b.mesh && b.mesh.visible) chHealPop(b.foot.x + 0.6, b.foot.z, 2); } } }
  }
  const chTbFall = (u) => u <= 1 / 3 ? 1 : u >= 1 ? 0 : 1 - (u - 1 / 3) / (2 / 3);   // 넉백 세기 — 범위의 1/3까지 100% · 그 뒤로 끝에서 0
  function chTbWave(c) {                        // 충격파 — 피해 없이 넉백만 (핵에서 멀어지는 쪽). 남쪽 90도 부채꼴 (반지름 = 내 인지거리 · 저격수 넉백) + 360도 원 (그 1/3 · 저격수 넉백의 절반)
    const R = chTbSense(), R2 = R / 3, x = c.foot.x, z = c.foot.z; let n = 0;
    for (const q of zombies) { if (q.mad || !(q.hp > 0)) continue; const dx = q.foot.x - x, dz = q.foot.z - z, d = Math.hypot(dx, dz); let k = 0;
      if (d <= R && d > 1e-3 && dz / d >= Math.SQRT1_2) k = 10 * chTbFall(d / R);
      if (d <= R2) k = Math.max(k, 5 * chTbFall(d / R2));
      if (k > 0.01 && chKnock(q, x, z, k)) n++; }
    chB.waveN = n; chShake('s', x, z);
    const fan = chTbFlat(new THREE.RingGeometry(0.9, 1, 40, 1, -Math.PI * 3 / 4, Math.PI / 2).rotateX(-Math.PI / 2), 0xbfe9ff, 4, 0.85), fill = chTbFlat(new THREE.CircleGeometry(1, 40, -Math.PI * 3 / 4, Math.PI / 2).rotateX(-Math.PI / 2), 0x8fd0ff, 3.9, 0.22), ring = chTbFlat(new THREE.RingGeometry(0.86, 1, 40).rotateX(-Math.PI / 2), 0xbfe9ff, 4, 0.85);
    for (const [m, r] of [[fan, R], [fill, R], [ring, R2]]) { m.position.set(x, 0.06, z); m.scale.setScalar(0.05); scene.add(m); chB.fx.push({ m, r, t: 0, T: m === ring ? 0.25 : 0.4, op: m.material.opacity }); }
  }
  function chTbFxTick(dt) { for (let i = chB.fx.length - 1; i >= 0; i--) { const f = chB.fx[i]; f.t += dt; const u = Math.min(1, f.t / f.T); f.m.scale.setScalar(f.r * (0.05 + 0.95 * (1 - (1 - u) * (1 - u)))); f.m.material.opacity = f.op * (1 - u * u); if (u >= 1) { scene.remove(f.m); f.m.geometry.dispose(); f.m.material.dispose(); chB.fx.splice(i, 1); } } }""")
import pathlib; pathlib.Path('c1388_patch.py').write_text('C1388_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
