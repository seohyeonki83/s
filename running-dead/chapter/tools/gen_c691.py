import pathlib
s = pathlib.Path('c690.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b) if n == 1 else (a, b, n))
def line(anchor):
    assert s.count(anchor) == 1, (anchor[:90], s.count(anchor)); i = s.index(anchor); a = s.rfind('\n', 0, i) + 1; b = s.find('\n', i); return s[a:b]
def sub(anchor, x, y):
    L = line(anchor); assert L.count(x) == 1, (x[:80], L.count(x)); rep(L, L.replace(x, y))

# 1. 서브 미션 표시 — 돋보기 없음 · 줄마다 앞에 작은 마름모 (달성하면 노랗게 채워지고 글자도 노랑) · 왼쪽 정렬 · 시간은 분:초:0.01초 · 칸을 누르면 자세히
sub("chMisEl = document.createElement('div'); chMisEl.id = 'chmis';", "chMisEl.innerHTML = '<div class=\"mg\">' + CH_MIS_MAG + '</div><div class=\"rs\"><div class=\"r\"></div><div class=\"r\"></div></div>';", "chMisEl.innerHTML = '<div class=\"rs\"><div class=\"r\"></div><div class=\"r\"></div></div>';   /* c691: 돋보기 없음 */")
rep("      chMisEl.firstChild.addEventListener('pointerdown', (e) => { e.stopPropagation(); e.preventDefault(); chMisInfo(); });",
    "      chMisEl.addEventListener('pointerdown', (e) => { e.stopPropagation(); e.preventDefault(); chMisInfo(); });   /* c691: 칸 어디를 눌러도 자세히 */")
L = line("st.textContent = '#lvbox{display:flex;align-items:center;gap:6px}#lvbox .bar{margin-top:0}#chmis{")
N = L.replace("#chmis{position:absolute;", "#chmis{pointer-events:auto!important;touch-action:manipulation;position:absolute;", 1).replace("#chmis .rs{display:flex;flex-direction:column;justify-content:center;gap:5px}", "#chmis .rs{display:flex;flex-direction:column;justify-content:center;align-items:flex-start;gap:5px}#chmis .r span{font-variant-numeric:tabular-nums}#chmis .dm{flex:none;display:flex}", 1)
assert N != L and N.count('align-items:flex-start;gap:5px') == 1; rep(L, N)
sub("r.innerHTML = chMisIcon(i) + '<span>' + t + '</span>';", "r.innerHTML = chMisIcon(i) + '<span>' + t + '</span>';", "r.innerHTML = '<span class=\"dm\">' + CH_DIA(on, 13) + '</span>' + chMisIcon(i) + '<span>' + t + '</span>';   /* c691: 앞에 마름모 */")
rep("    if (m.done) { if (m.prev) return '✓'; if (m.fz === undefined) m.fz = Math.ceil(chMisLeft(i)); return String(m.fz); }",
    "    const fmt = (v) => { const c = Math.floor(v * 100 + 1e-6); return String(Math.floor(c / 6000)).padStart(2, '0') + ':' + String(Math.floor(c / 100) % 60).padStart(2, '0') + ':' + String(c % 100).padStart(2, '0'); };   // c691: 분:초:0.01초\n"
    "    if (m.done) { if (m.prev) return '✓'; if (m.fz === undefined) m.fz = fmt(chMisLeft(i)); return m.fz; }")
rep("    return String(Math.ceil(chMisLeft(i)));\n  }", "    return fmt(chMisLeft(i));\n  }")

# 2. 강화제 조각 — 1.5배 · 깜빡이며 빛남 · 주우면 왼쪽 위 숫자로 날아가 박히고 거기서 터진다
sub("p.s = new THREE.Sprite(new THREE.SpriteMaterial({ map: chEnhTex(k), transparent: true, depthTest: false, depthWrite: false })); p.s.renderOrder = UI - 1; p.s.scale.set(0.74, 0.74, 1);", "p.s.scale.set(0.74, 0.74, 1);", "p.s.scale.set(1.11, 1.11, 1);   /* c691: 1.5배 */")
sub("p.s.position.set(p.x, 0, p.z).addScaledVector(UP, (p.kind === 'gene' || p.kind === 'enh' ? 0.7 : 1.0) + Math.sin(p.t * 3) * 0.12);", "+ Math.sin(p.t * 3) * 0.12);",
    "+ Math.sin(p.t * 3) * 0.12);\n      if (p.kind === 'enh') { if (!p.gl) { p.gl = new THREE.Sprite(new THREE.SpriteMaterial({ map: chWhiteOf(chEnhTex(p.ek)), transparent: true, opacity: 0, depthTest: false, depthWrite: false })); p.gl.renderOrder = UI - 0.99; scene.add(p.gl); } p.gl.position.copy(p.s.position); p.gl.scale.copy(p.s.scale); p.gl.material.opacity = 0.85 * chGlint(clock + p.x * 0.37); }   /* c691: 빛에 반사되듯 짧게 하얗게 깜빡 */")
rep("        scene.remove(p.s); if (p.kind !== 'enh') p.s.material.map.dispose();", "        scene.remove(p.s); if (p.gl) { scene.remove(p.gl); p.gl.material.dispose(); } if (p.kind !== 'enh') p.s.material.map.dispose();")
rep("    for (const p of pickups) scene.remove(p.s); pickups.length = 0;", "    for (const p of pickups) { scene.remove(p.s); if (p.gl) scene.remove(p.gl); } pickups.length = 0;")
L_HUD = line("chEnhEl.innerHTML = CH_ENH_K.filter((k) => chRunEnh[k]).map((k) => `<span data-k=\"${k}\"")
rep(L_HUD, "    chEnhEl.innerHTML = CH_ENH_K.filter((k) => chRunEnh[k]).map((k) => `<span data-k=\"${k}\" style=\"display:flex;align-items:center;gap:2px\">${chEnhImg(k, 15)}<b style=\"font-weight:800\">${chEnhShow[k]}</b></span>`).join('');   /* c691: 숫자 = 날아와 박힌 것까지 */")
rep("  function chEnhEat(p) {\n    if (chRunOver) return; const k = p.ek, E = CH_ENH[k];\n    CH_SV.enh[k] = (CH_SV.enh[k] || 0) + 1; chRunEnh[k]++; chSave(); chEnhHud();\n    { const el = chEnhEl.querySelector('[data-k=\"' + k + '\"]'); if (el && el.animate) el.animate([{ transform: 'scale(1.7)' }, { transform: 'scale(1)' }], { duration: 260, easing: 'ease-out' }); }\n",
    "  const chEnhShow = { awaken: 0, mutate: 0, taser: 0, cash: 0, bomb: 0 };   // c691: 왼쪽 위에 보이는 수 (날아가 박힌 것)\n"
    "  function chEnhEat(p) {\n    if (chRunOver) return; const k = p.ek, E = CH_ENH[k];\n    CH_SV.enh[k] = (CH_SV.enh[k] || 0) + 1; chRunEnh[k]++; chSave(); chEnhHud();   /* 저장은 바로 */\n"
    "    { const el = chEnhEl.querySelector('[data-k=\"' + k + '\"]'), [sx, sy] = toStage(new THREE.Vector3(p.x, 0, p.z).addScaledVector(UP, 0.7)), sr = stage.getBoundingClientRect();   // c691: 주운 자리에서 왼쪽 위 숫자로 날아가 박히고, 박힐 때 터진다\n"
    "      const f = document.createElement('div'); f.innerHTML = chEnhImg(k, 24); f.style.cssText = `position:absolute;left:${sx - 12}px;top:${sy - 12}px;z-index:30;pointer-events:none;filter:drop-shadow(0 0 6px ${E.col})`; stage.appendChild(f);\n"
    "      const done = () => { f.remove(); chEnhShow[k]++; chEnhHud(); const e2 = chEnhEl.querySelector('[data-k=\"' + k + '\"]'); if (!e2) return; if (e2.animate) e2.animate([{ transform: 'scale(1.8)' }, { transform: 'scale(1)' }], { duration: 300, easing: 'ease-out' });\n"
    "        const b = e2.getBoundingClientRect(), cx = b.left - sr.left + 8, cy = b.top - sr.top + b.height / 2; for (let i = 0; i < 10; i++) { const q = document.createElement('div'), a = i / 10 * 6.283, d = 14 + Math.random() * 12; q.style.cssText = `position:absolute;left:${cx - 3}px;top:${cy - 3}px;width:6px;height:6px;border-radius:50%;z-index:31;pointer-events:none;background:${i % 2 ? E.col : '#fff'};box-shadow:0 0 6px ${E.col}`; stage.appendChild(q); const an = q.animate([{ transform: 'translate(0,0) scale(1)', opacity: 1 }, { transform: `translate(${Math.cos(a) * d}px,${Math.sin(a) * d}px) scale(.3)`, opacity: 0 }], { duration: 420, easing: 'ease-out' }); an.onfinish = () => q.remove(); } };\n"
    "      if (!el || !f.animate) { done(); } else { const b = el.getBoundingClientRect(), dx = b.left - sr.left + 8 - sx, dy = b.top - sr.top + b.height / 2 - sy; const an = f.animate([{ transform: 'translate(0,0) scale(1)' }, { transform: `translate(${dx * 0.35}px,${dy * 0.35 - 40}px) scale(1.4)`, offset: 0.4 }, { transform: `translate(${dx}px,${dy}px) scale(.6)` }], { duration: 520, easing: 'cubic-bezier(.45,0,.55,1)', fill: 'forwards' }); an.onfinish = done; } }\n")
rep("    chEbStat = { n: 0, put: 0, sup: { awaken: 0, mutate: 0, taser: 0, cash: 0, bomb: 0 }, broke: 0 }; for (const k of CH_ENH_K) chRunEnh[k] = 0;",
    "    chEbStat = { n: 0, put: 0, sup: { awaken: 0, mutate: 0, taser: 0, cash: 0, bomb: 0 }, broke: 0 }; for (const k of CH_ENH_K) { chRunEnh[k] = 0; chEnhShow[k] = 0; }")

# 3. 강화제 박스도 깜빡이며 빛난다 (그 색)
rep("  function chChestBlink() {", "  const chWhiteC = new Map();\n  function chWhiteOf(tex) {                    // c691: 그림 모양 그대로의 흰 실루엣 (깜빡임용)\n    let w = chWhiteC.get(tex); if (w) return w; const src = tex.image, c = document.createElement('canvas'); c.width = src.width; c.height = src.height; const g = c.getContext('2d'); g.drawImage(src, 0, 0); g.globalCompositeOperation = 'source-in'; g.fillStyle = '#fff'; g.fillRect(0, 0, c.width, c.height);\n    w = new THREE.CanvasTexture(c); w.colorSpace = THREE.SRGBColorSpace; chWhiteC.set(tex, w); return w; }\n  const chGlint = (t) => { const u = ((t % 1.4) + 1.4) % 1.4; return u < 0.09 ? u / 0.09 : u < 0.22 ? 1 - (u - 0.09) / 0.13 : 0; };   // 1.4초마다 0.2초쯤 반짝\n  function chChestBlink() {")
rep("      if (b.kind !== 'safe' || b.dead || !b.mesh || b.mesh.material.map !== chestTex) continue;   // 보물상자 그림인 것만",
    "      if (b.box && !b.dead && b.mesh) { if (!b.glow) { const P = CH_PROP[b.prop]; b.glow = new THREE.Mesh(P.geo, new THREE.MeshBasicMaterial({ map: chWhiteOf(P.tex), transparent: true, opacity: 0, depthTest: false, depthWrite: false })); b.glow.renderOrder = (b.mesh.renderOrder || 0) + 0.01; b.glow.position.z = 0.001; b.mesh.add(b.glow); } b.glow.material.opacity = 0.8 * chGlint(clock + b.foot.x * 0.37); continue; }   /* c691: 강화제 박스 — 짧게 하얗게 깜빡 */\n"
    "      if (b.kind !== 'safe' || b.dead || !b.mesh || b.mesh.material.map !== chestTex) continue;   // 보물상자 그림인 것만")

# 4. 테이저 아이콘은 늘 노랑 (흰색은 날아가는 전류만)
rep(line("ITEM.taser.col = red ? O.col : '#e8eef5';"), "    ITEM.taser.col = O.col; ITEM.taser.icon = O.icon;   /* c691: 아이콘은 늘 노랑 — 기본 흰색은 전류 줄기만 */")
sub("const chWpnI = (k, px) => {", "if (k === 'taser' && !chEu('taser_dur')) b = b.split('#ffd23a').join('#f2f6fb');", "")

# 5. 변이 주사 — 처음 얻으면 1발만 차 있다 (최대 3)
rep("      const it = { kind, ammo: itemMax(kind), t: 0, el: makeItemButton(kind, items.length),", "      const it = { kind, ammo: CHAPTER && kind === 'mutate' ? 1 : itemMax(kind), t: 0, el: makeItemButton(kind, items.length),")
rep("      } else it = { kind, ammo: itemMax(kind), t: 0, el: makeItemButton(kind, items.length),", "      } else it = { kind, ammo: CHAPTER && kind === 'mutate' ? 1 : itemMax(kind), t: 0, el: makeItemButton(kind, items.length),")

# 6. 고정 인원 — 경찰서 경찰 +1 (소방서 +2 그대로) · 군부대 터렛 1 + 사각 로봇 1
rep("        if (B.type === 'fire' || B.type === 'police') { inPut(B, 'police'); inPut(B, 'police'); }   /* c671: 고정 경찰 2 */",
    "        if (B.type === 'fire') { inPut(B, 'police'); inPut(B, 'police'); }   /* c671: 소방서 고정 경찰 2 */ if (B.type === 'police') inPut(B, 'police');   /* c691: 경찰서 고정 경찰 1 */")
rep("        if (B.type === 'army') chInTurret(B);   /* c671: 고정 터렛 1 */", "        if (B.type === 'army') { chInTurret(B); inPut(B, 'robot'); }   /* c671: 고정 터렛 1 · c691: 고정 사각 로봇 1 */")

# 7. 현금 — 알아채는 거리 = 내 인지거리의 절반에서 21.6칸까지 10등분 · 유혹 시간 3초 → 8초 (강한 유혹)
L_CK = line("  const cashK = () => CHAPTER ? 1.2 * 1.15 * 1.25")
rep(L_CK, "  const chCashR = (n) => SIGHT * 0.5 + (21.63 - SIGHT * 0.5) * Math.max(0, Math.min(10, n)) / 10;   // c691: 현금 알아채는 거리 (칸) — 내 인지거리의 절반 (3.6칸)에서 21.6칸까지\n"
    "  const cashK = () => CHAPTER ? chCashR(lv('cash')) / SIGHT : 1.2 + lv('cash') * 1.56 / 7.2;")
rep("chEuLin('cash_str', 4, 10)", "chEuLin('cash_str', 3, 8)", 3)
sub("{ id: 'cash_str', nm: '강한 유혹'", "chEuF(4 + 0.6 * L)", "chEuF(3 + 0.5 * L)")
rep("8.64 * 1.15 * 1.25 * (1 + (1.1 * chCashStep(5) - 1) / 10 * n)", "chCashR(n)", 2)

# 8. 소개 카메라 — 끝 꼬리를 자르고 바로 멈춘다 (멈추는 순간 강조 · 닫기)
rep("    if (u >= 1) { camAnim = null; if (a.done) a.done(); }", "    if (u >= 1 || (a.q && u >= 0.9)) { if (u < 1) { camOff.set(a.tx, a.tz); place(); draw(0); renderer.render(scene, camera); } camAnim = null; if (a.done) a.done(); }   /* c691: 소개 카메라는 거의 다 오면 바로 멈춘다 */")
pathlib.Path('c691_patch.py').write_text('C691_R = ' + repr(R) + '\n'); print(len(R))
