import pathlib, re
s = pathlib.Path('c828.mjs').read_text()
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

# ══ c829: ① 흔들림 — 차량 폭발 0.3 · 내가 차에 치일 때 0.3 (숫자로 직접)
#         ② 부서진 전자기기 · 고정 터렛 = 잔해(바닥 그림, 콜라이더 없음)가 남고 그 위에서 정전기 줄이 지지직 (번쩍임 대신) · 사각 로봇 같은 유닛은 잔해 없이 터질 때 스파크만 ══
rep("const a = (k === 's' ? 0.09 : k === 'b' ? 0.5 : 0.22) * 3 /* c828: c827 되돌림 · c825 */; if (a > chShA) { chShA = a; chShD = k === 's' ? 7 : k === 'b' ? 3.2 : 5; } }",
    "const a = typeof k === 'number' ? k /* c829: 숫자면 그 크기 */ : (k === 's' ? 0.09 : k === 'b' ? 0.5 : 0.22) * 3 /* c828: c827 되돌림 · c825 */; if (a > chShA) { chShA = a; chShD = typeof k === 'number' ? (k <= 0.35 ? 7 : k <= 0.8 ? 5 : 3.2) : k === 's' ? 7 : k === 'b' ? 3.2 : 5; } }")
rep("chShake(c.tank ? 'b' : 's', c.x, c.z)", "chShake(c.tank ? 'b' : 0.3 /* c829 */, c.x, c.z)")
rep("    if (b === me) chShake('n');   /* c822: 차 · 보스에 치이면 */", "    if (b === me) chShake(car.tank ? 'n' : 0.3);   /* c829: 차에 치이면 0.3 (보스 차는 보통) · c822 */")
ARC = r'''
  const chWreckTex = (() => { const cv = document.createElement('canvas'); cv.width = cv.height = 128; const g = cv.getContext('2d');   /* c829: 부서진 기계 잔해 (바닥) */
    g.fillStyle = 'rgba(20, 20, 22, 0.55)'; g.beginPath(); for (let i = 0; i < 14; i++) { const a = i / 14 * Math.PI * 2, r = 40 + Math.random() * 18; g.lineTo(64 + Math.cos(a) * r, 64 + Math.sin(a) * r); } g.closePath(); g.fill();
    for (let i = 0; i < 16; i++) { const x = 30 + Math.random() * 68, y = 30 + Math.random() * 68, w = 6 + Math.random() * 16, h = 4 + Math.random() * 9; g.save(); g.translate(x, y); g.rotate(Math.random() * 3); g.fillStyle = ['#2a2f35', '#4a4f5c', '#151515', '#6c7386'][i % 4]; g.fillRect(-w / 2, -h / 2, w, h); g.restore(); }
    for (let i = 0; i < 3; i++) { g.fillStyle = '#4cc3ff'; g.fillRect(40 + Math.random() * 48, 40 + Math.random() * 48, 4, 4); } return new THREE.CanvasTexture(cv); })();
  const chWrecks = [], chArcMat = new THREE.MeshBasicMaterial({ color: 0xcff4ff, transparent: true, depthTest: false, depthWrite: false }), chArcMat2 = new THREE.MeshBasicMaterial({ color: 0x3fb8ff, transparent: true, opacity: 0.55, depthTest: false, depthWrite: false });
  function chWreck(x, z, r) { const m = new THREE.Mesh(new THREE.PlaneGeometry(r * 2.4, r * 2.4).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ map: chWreckTex, transparent: true, depthWrite: false })); m.position.set(x, 0.03, z); m.rotation.y = Math.random() * 6.28; m.renderOrder = -0.46; scene.add(m); chWrecks.push(m); }   // 콜라이더 없음 — 그림만
  function chArcGeo(r) {   // 정전기 줄 — 지그재그 (화면을 보는 평면) · 굵은 띠 = 사각형 조각들
    const pos = [], add = (ax, ay, bx, by, w) => { const dx = bx - ax, dy = by - ay, l = Math.hypot(dx, dy) || 1, nx = -dy / l * w, ny = dx / l * w; pos.push(ax - nx, ay - ny, 0, bx - nx, by - ny, 0, bx + nx, by + ny, 0, ax - nx, ay - ny, 0, bx + nx, by + ny, 0, ax + nx, ay + ny, 0); };
    const zig = (ax, ay, bx, by, n, w) => { let px = ax, py = ay; for (let i = 1; i <= n; i++) { const t = i / n, j = i < n ? rand(-0.14, 0.14) * r : 0, qx = ax + (bx - ax) * t + j * (by - ay) / (Math.hypot(bx - ax, by - ay) || 1), qy = ay + (by - ay) * t - j * (bx - ax) / (Math.hypot(bx - ax, by - ay) || 1); add(px, py, qx, qy, w); px = qx; py = qy; } return [px, py]; };
    const a0 = Math.random() * 6.28, a1 = a0 + rand(2, 4.2); zig(Math.cos(a0) * r * 0.6, Math.sin(a0) * r * 0.45, Math.cos(a1) * r * 0.6, Math.sin(a1) * r * 0.45, 6, 0.022);
    if (Math.random() < 0.7) { const a2 = Math.random() * 6.28; zig(0, 0, Math.cos(a2) * r * 0.5, Math.sin(a2) * r * 0.4, 4, 0.016); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); return g; }
  function chArcFire(e) { if (e.m) { e.m.geometry.dispose(); e.m.geometry = chArcGeo(e.r); e.m2.geometry = e.m.geometry; } else { const g = chArcGeo(e.r); e.m = new THREE.Mesh(g, chArcMat); e.m2 = new THREE.Mesh(g, chArcMat2); e.m2.scale.setScalar(1.0); e.m.renderOrder = 6; e.m2.renderOrder = 5.9; scene.add(e.m); scene.add(e.m2); }
    for (const q of [e.m, e.m2]) { q.position.set(e.x, rand(0.35, 0.6), e.z); q.quaternion.copy(camera.quaternion); q.visible = true; } }
'''
rep("  function chCrackle(x, z) {", ARC + "  function chCrackle(x, z) {")
rep("function chCrackle(x, z) { if (chEmit.filter((e) => e.cr).length < 40) chEmit.push({ x, z, cr: true, nx: rand(0.3, 0.9) }); }", "function chCrackle(x, z, r = 0.6) { if (chEmit.filter((e) => e.cr).length < 40) chEmit.push({ x, z, r, cr: true, nx: rand(0.3, 0.9), fl: 0, on: 0, m: null, m2: null }); }")
rep("function chElecBreak(x, z) { chSparks(x, z, 14, 0.7); chCrackle(x, z); }", "function chElecBreak(x, z, r = 0.5) { chSparks(x, z, 14, 0.7); chWreck(x, z, r); chCrackle(x, z, Math.max(0.5, r)); }   /* c829: 잔해 + 정전기 줄 */")
rep("      if (e.cr) { if ((e.nx -= dt) <= 0) { e.nx = rand(0.35, 1.3); if (near) chSparks(e.x, e.z, 4, rand(0.4, 0.9), 0.6); } continue; }",
    "      if (e.cr) { if (e.on > 0 && (e.on -= dt) <= 0 && e.m) { e.m.visible = e.m2.visible = false; }   /* c829: 지지직 — 짧게 몇 번 번갈아 번쩍이는 정전기 줄 */\n        if ((e.nx -= dt) <= 0) { if (e.fl > 0) { e.fl--; e.nx = rand(0.05, 0.11); } else { e.fl = 1 + Math.floor(Math.random() * 3); e.nx = rand(0.35, 1.2); } if (near && chLitXZ(e.x, e.z)) { chArcFire(e); e.on = rand(0.04, 0.08); } } continue; }")
rep("if (CH_ELEC.has(b.prop)) chElecBreak(b.foot.x, b.foot.z);", "if (CH_ELEC.has(b.prop)) chElecBreak(b.foot.x, b.foot.z, b.r || 0.5);")
rep("chSparks(c.foot.x, c.foot.z, 14, 0.7, c.turret ? 1.3 : 1); chShake('s', c.foot.x, c.foot.z);", "chSparks(c.foot.x, c.foot.z, 14, 0.7, c.turret ? 1.3 : 1); chShake('s', c.foot.x, c.foot.z); if (c.turret && !c.gtCar) { chWreck(c.foot.x, c.foot.z, (c.r || 0.6) * 0.8); chCrackle(c.foot.x, c.foot.z, 0.7); }   /* c829: 고정 터렛만 잔해 + 정전기 (사각 로봇은 스파크만) */")
rep("fx.length = 0; if (CHAPTER) { chEmit.length = 0; chAcidObjL.length = 0; }", "fx.length = 0; if (CHAPTER) { for (const e of chEmit) if (e.m) { scene.remove(e.m); scene.remove(e.m2); e.m.geometry.dispose(); } for (const m of chWrecks) { scene.remove(m); m.geometry.dispose(); m.material.dispose(); } chWrecks.length = 0; chEmit.length = 0; chAcidObjL.length = 0; }   /* c829 */")
pathlib.Path('c829_patch.py').write_text('C829_R = ' + repr(R) + '\n')
print(len(R))
