# c1728: 박격포2 불길 — 피해 2배 · 불길에 데미지 받는 몸은 불에 휩싸인 그림
import io
S = io.open('c1727.mjs', encoding='utf-8').read(); R = []
def rep(o, n):
    global S
    assert S.count(o) == 1, (S.count(o), o[:110]); S = S.replace(o, n); R.append((o, n))
rep("CH_TC_FZ_DMG = 3 * HPK * CH_EK / CH_EMUL;", "CH_TC_FZ_DMG = 3 * 2 /* c1728: 2배 */ * HPK * CH_EK / CH_EMUL;")
rep("  function chTc2Tick(C, dt, live) {\n", r'''  /* c1728: 불에 휩싸인 몸 — 불꽃 그림 네 장을 돌려 가며 몸마다 하나 (차량은 덩치만큼 여러 개). 불길에서 나와도 0.6초 더 탄다 */
  const CH_BN_T = 0.6, CH_BN_H = 0.35, CH_BN_FR = 0.09;
  let chBnTex = null; const chBurns = new Map();
  function chBnFrames() {
    if (chBnTex) return chBnTex;
    return chBnTex = [0, 1, 2, 3].map((n) => { const t = chTexOf(160, 200, (g) => {
      const cx = 80, cy = 132, rs = chSeedR(71 + n * 13);
      const lay = (r, up, col, N) => {           // 몸 둘레에서 위로 치솟는 혀 — 가운데가 높고 옆은 낮다
        g.fillStyle = col; g.beginPath(); g.arc(cx, cy, r, 0, 6.283); g.fill();
        for (let i = 0; i < N; i++) { const u = (i + 0.5) / N * 2 - 1, x = cx + u * r * 0.94, h = up * (1 - 0.55 * u * u) * (0.68 + 0.5 * rs()), w = r * 1.5 / N + 5, b = cy - Math.sqrt(Math.max(0, 1 - u * u)) * r * 0.5, s = (rs() - 0.5) * 16 + u * 5;
          g.beginPath(); g.moveTo(x - w, b + 8); g.quadraticCurveTo(x - w * 0.9, b - h * 0.45, x + s, b - h); g.quadraticCurveTo(x + w * 0.9, b - h * 0.4, x + w, b + 8); g.closePath(); g.fill(); } };
      lay(58, 92, '#cf4a17', 5); lay(50, 68, '#ee8a26', 5); lay(41, 44, '#f7c552', 4);
      g.globalCompositeOperation = 'destination-out'; const q = g.createRadialGradient(cx, cy, 14, cx, cy, 44); q.addColorStop(0, 'rgba(0, 0, 0, 0.92)'); q.addColorStop(0.62, 'rgba(0, 0, 0, 0.8)'); q.addColorStop(1, 'rgba(0, 0, 0, 0)'); g.fillStyle = q; g.fillRect(0, 0, 160, 200); g.globalCompositeOperation = 'source-over';   // 가운데는 비쳐 보이게 — 누가 타는지 보인다
    }); return new THREE.SpriteMaterial({ map: t, transparent: true, opacity: 0.95, depthTest: false, depthWrite: false }); });
  }
  function chBurnTick(C, dt) {
    const on = (q, n) => { const B = chBurns.get(q); if (B) { B.t = CH_BN_T; return; } const M = chBnFrames(), s = []; for (let i = 0; i < n; i++) { const p = new THREE.Sprite(M[i % 4]); p.center.set(0.5, 0.34); p.renderOrder = 5.4; scene.add(p); s.push(p); } chBurns.set(q, { t: CH_BN_T, a: Math.random() * 4, s }); };
    for (const F of C.fz) { const inR = (x, z, w = 0) => Math.hypot(x - F.x, z - F.z) - w <= F.r;
      for (const b of bodies) { if (isZombie(b) ? !chTcZOk(b) || (b === me && !(me.hp > 0)) : b.kind !== 'citizen' || b.fixed || b.turret || b.tbFac || b.gtCar || !(b.hp > 0)) continue; if (inR(b.foot.x, b.foot.z)) on(b, 1); }
      for (const q of chDrones) if (!q.dead && !q.mad && inR(q.x, q.z)) on(q, 1);
      for (const c of cars) if (c.obj && !c.wreck && !c.obj.dead && chMach(c.obj) && inR(c.x, c.z, CAR_W * ck(c) / 2)) on(c, 4); }
    for (const [q, B] of chBurns) { const car = B.s.length > 1, gone = car ? q.wreck || !cars.includes(q) : q.foot ? !bodies.includes(q) || (q !== me && !(q.hp > 0)) : q.dead;
      if ((B.t -= dt) <= 0 || gone) { for (const p of B.s) scene.remove(p); chBurns.delete(q); continue; }
      B.a += dt / CH_BN_FR; const M = chBnFrames(), k = Math.min(1, B.t / 0.25), vis = car ? q.g.visible : q.foot ? q.mesh.visible || q === me : q.s.visible, W = car ? CAR_W * ck(q) : 0, r = q.mesh && q.mesh.scale ? Math.max(1, Math.min(2, q.mesh.scale.x)) : 1;
      B.s.forEach((p, i) => { const f = Math.floor(B.a + i * 1.7) % 4, w = 1.62 * (car ? 0.95 : r) * (0.55 + 0.45 * k) * (0.97 + 0.05 * Math.sin(B.a * 1.3 + i)); p.visible = vis; p.material = M[f]; p.scale.set(w, w * 1.25, 1); const ox = car ? (i % 2 ? 0.48 : -0.48) * W : 0, oz = car ? (i > 1 ? 0.5 : -0.4) * W : 0; p.position.set((q.foot ? q.foot.x : q.x) + ox, CH_BN_H, (q.foot ? q.foot.z : q.z) + oz); }); }
  }
  function chTc2Tick(C, dt, live) {
    if (C.fz.length || chBurns.size) chBurnTick(C, dt);   /* c1728 */
''')
io.open('c1728_patch.py', 'w', encoding='utf-8').write('C1728_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
