import pathlib
s = pathlib.Path('c1104.mjs').read_text()
R = []
def rep(a, b):
    assert s.count(a) == 1, a
    R.append((a, b))
# 1. 뿌린 순간 — 바닥에 녹색 원
A = "      if (CH_SEC && !window.__secOff && fresh.length) { const Rw = SIGHT * cashK() + CASH_R[1];"
rep(A, "      if (CHAPTER && fresh.length) chCashZone(fresh);   /* c1105: 알아채는 거리 = 바닥의 녹색 반투명 원 */\n" + A)
# 2. 매 프레임
B = "    for (const k of cashes.slice()) { if ((k.t -= dt) <= 0) { removeCash(k); continue; } if (CHAPTER) chCashAnim(k, dt);"
rep(B, "    if (CHAPTER && chCashZs.length) chCashZoneTick(dt);   /* c1105 */\n" + B)
# 3. 새 판 — 원도 지운다
C = "    for (const k of cashes.slice()) removeCash(k);"
rep(C, C + " for (const Z of chCashZs) { scene.remove(Z.m); Z.m.material.dispose(); } chCashZs.length = 0;   /* c1105 */")
# 4. 원 만들기 · 돌리기
D = "  function removeCash(k) {"
rep(D, """  const chCashZs = [];   /* c1105: 현금 알아채는 거리 — 바닥에 녹색 반투명 원 (부패가스처럼 깔리고 · 돈이 다 사라지면 같이 사라진다) */
  let chCashZTex = null;
  function chCashZone(L) {
    if (!chCashZTex) { const cv = document.createElement('canvas'); cv.width = cv.height = 256; const g = cv.getContext('2d'), C = 128;
      const q = g.createRadialGradient(C, C, 0, C, C, 127); q.addColorStop(0, 'rgba(70, 205, 105, 0.16)'); q.addColorStop(0.86, 'rgba(70, 205, 105, 0.24)'); q.addColorStop(0.95, 'rgba(120, 240, 150, 0.42)'); q.addColorStop(1, 'rgba(120, 240, 150, 0)'); g.fillStyle = q; g.fillRect(0, 0, 256, 256);
      chCashZTex = new THREE.CanvasTexture(cv); chCashZTex.colorSpace = THREE.SRGBColorSpace; }
    let x = 0, z = 0; for (const k of L) { x += k.x; z += k.z; } x /= L.length; z /= L.length;
    let d = 0; for (const k of L) d = Math.max(d, Math.hypot(k.x - x, k.z - z));
    const R = SIGHT * cashK() + d, m = new THREE.Mesh(chGasGeo, new THREE.MeshBasicMaterial({ map: chCashZTex, transparent: true, opacity: 0, depthTest: false, depthWrite: false }));
    m.renderOrder = -0.457; m.position.set(x, 0.03, z); m.scale.setScalar(R * 0.15); scene.add(m);
    chCashZs.push({ m, L: L.slice(), R, t: 0 });
  }
  function chCashZoneTick(dt) {
    for (let i = chCashZs.length - 1; i >= 0; i--) {
      const Z = chCashZs[i]; Z.t += dt; let left = 0; for (const k of Z.L) if (cashes.includes(k)) left = Math.max(left, k.t);
      if (left <= 0) { Z.f = (Z.f ?? 0.4) - dt; if (Z.f <= 0) { scene.remove(Z.m); Z.m.material.dispose(); chCashZs.splice(i, 1); continue; } }   // 돈이 다 사라지면 0.4초에 걷힌다
      const k = Math.min(1, Z.t / 0.35), e = 1 - (1 - k) * (1 - k), out = left > 0 ? Math.min(1, left / 0.6) : Math.max(0, Z.f / 0.4);
      Z.m.scale.setScalar(Z.R * (0.15 + 0.85 * e)); Z.m.material.opacity = k * out;
    }
  }
""" + D)
pathlib.Path('c1105_patch.py').write_text('C1105_R = ' + repr(R) + '\n'); print('GEN_OK')
