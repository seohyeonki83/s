import pathlib
s = pathlib.Path('c1505.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))

# ── 1. 행운 이펙트 — 클로버 1.2배 · 번쩍임 · 튀는 빛 더 많이 + 퍼지는 고리
rep("const f = puff(x, 1.1, z, 0xffffff, 0.5, 2.1, 2.4 /* c837: 2배 */, 0, 0.65, 0, 1);",
    "const f = puff(x, 1.1, z, 0xffffff, 0.5, 2.1 * 1.2, 2.4 * 1.2 /* c1506: 1.2배 · c837: 2배 */, 0, 0.65, 0, 1);")
rep("    const fl = puff(x, 0.9, z, 0xc8ffb0, 0.8, 4.2, 0.25, 0, 0, 0, 1); fl.s.material.map = flashTex; fl.peak = true;\n"
    "    for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2, sp = rand(2.5, 4);",
    "    const fl = puff(x, 0.9, z, 0xc8ffb0, 0.9, 5.6 /* c1506: 4.2 → 5.6 */, 0.3, 0, 0, 0, 1); fl.s.material.map = flashTex; fl.peak = true;\n"
    "    { const f2 = puff(x, 0.95, z, 0xffef7a, 0.7, 7.5, 0.45, 0, 0, 0, 1); f2.s.material.map = flashTex; f2.peak = true; }   /* c1506: 금빛 고리처럼 넓게 한 번 더 */\n"
    "    for (let i = 0; i < 22; i++) { const a = i / 22 * Math.PI * 2, sp = rand(3, 5.5);   /* c1506: 12 → 22개 · 더 멀리 */")

# ── 2. 행운 보상 — 다섯 중 하나 (유전자 · 보석 1 · 강화제 2~5 · 특성 포인트 3 · 세팅 포인트 1) · 보석 · 특성 · 세팅은 바닥에 안 떨어지고 바로 위로 날아가 박힌다
rep("    if (Math.random() < 0.5) { const n = 3 + Math.floor(Math.random() * 5); for (let i = 0; i < n; i++) chEnhDrop(CH_ENH_K[Math.floor(Math.random() * CH_ENH_K.length)], 1, x, z, space, 0.9, 2.0); }   // 랜덤 강화제 3~7\n"
    "    else chGeneDrop(x, z, space, 5 + Math.floor(Math.random() * 6));   // 유전자 5~10\n",
    "    const r = Math.floor(Math.random() * 5);   /* c1506: 다섯 중 하나 (같은 확률) — 전: 강화제 3~7 · 유전자 5~10 반반 */\n"
    "    if (r === 0) chGeneDrop(x, z, space, 5 + Math.floor(Math.random() * 6));   // 유전자 5~10 (그대로)\n"
    "    else if (r === 1) { const n = 2 + Math.floor(Math.random() * 4); for (let i = 0; i < n; i++) chEnhDrop(CH_ENH_K[Math.floor(Math.random() * CH_ENH_K.length)], 1, x, z, space, 0.9, 2.0); }   // 강화제 2~5 (종류 섞임)\n"
    "    else if (r === 2) chGemEat({ x, z });   // 보석 1 — 바로 위 보석 칸으로\n"
    "    else if (r === 3) { CH_SV.tpB = (CH_SV.tpB || 0) + 3; chSave(); chLuckFly(x, z, CH_TP_I(18), 3, '#d7b8ff'); }   // 특성 포인트 3\n"
    "    else { CH_SV.limB = (CH_SV.limB || 0) + 1; chSave(); chLuckFly(x, z, CH_SP_I(18), 1, '#4fe0c0'); }   // 한계 도전 세팅 포인트 1\n")
rep("  function chLuck(x, z, space) {   /* c835: 행운 — 확률로 추가 보상 + 네잎클로버 */",
    "  function chLuckFly(x, z, ic, n, col) {   /* c1506: 행운 보상이 바로 위로 날아가 유전자 줄 옆에 박힌다 (+N이 떴다 사라진다) */\n"
    "    const [sx, sy] = toStage(new THREE.Vector3(x, 0, z).addScaledVector(UP, 0.9)), sr = stage.getBoundingClientRect(), b = chGeneEl.getBoundingClientRect(), tx = b.right - sr.left + 14 + (chGemEl && chGemEl.style.display !== 'none' ? chGemEl.offsetWidth + 10 : 0), ty = b.top - sr.top + b.height / 2;\n"
    "    const f = document.createElement('div'); f.innerHTML = ic; f.style.cssText = `position:absolute;left:${sx - 9}px;top:${sy - 9}px;z-index:30;pointer-events:none;filter:drop-shadow(0 0 6px ${col})`; stage.appendChild(f);\n"
    "    const done = () => { f.remove(); const t = document.createElement('div'); t.innerHTML = ic.replace(/width=\"18\" height=\"18\"/, 'width=\"15\" height=\"15\"') + '<b>+' + n + '</b>'; t.style.cssText = `position:absolute;left:${tx - 4}px;top:${ty - 9}px;z-index:31;pointer-events:none;display:flex;align-items:center;gap:3px;font:900 13px/1 system-ui,sans-serif;color:${col};text-shadow:0 1px 3px rgba(0,0,0,.9)`; stage.appendChild(t);\n"
    "      if (t.animate) t.animate([{ transform: 'scale(1.8)', opacity: 1 }, { transform: 'scale(1)', opacity: 1, offset: 0.2 }, { transform: 'scale(1)', opacity: 1, offset: 0.75 }, { transform: 'translateY(-10px)', opacity: 0 }], { duration: 1600, easing: 'ease-out' }).onfinish = () => t.remove(); else setTimeout(() => t.remove(), 1600);\n"
    "      for (let i = 0; i < 10; i++) { const q = document.createElement('div'), a = i / 10 * 6.283, d = 14 + Math.random() * 12; q.style.cssText = `position:absolute;left:${tx + 5}px;top:${ty - 3}px;width:6px;height:6px;border-radius:50%;z-index:31;pointer-events:none;background:${i % 2 ? col : '#fff'};box-shadow:0 0 6px ${col}`; stage.appendChild(q); if (!q.animate) { q.remove(); continue; } q.animate([{ transform: 'translate(0,0) scale(1)', opacity: 1 }, { transform: `translate(${Math.cos(a) * d}px,${Math.sin(a) * d}px) scale(.3)`, opacity: 0 }], { duration: 420, easing: 'ease-out' }).onfinish = () => q.remove(); } };\n"
    "    if (!f.animate) { done(); return; } const dx = tx - sx, dy = ty - sy; f.animate([{ transform: 'translate(0,0) scale(1)' }, { transform: `translate(${dx * 0.35}px,${dy * 0.35 - 40}px) scale(1.5)`, offset: 0.4 }, { transform: `translate(${dx}px,${dy}px) scale(.7)` }], { duration: 560, easing: 'cubic-bezier(.45,0,.55,1)', fill: 'forwards' }).onfinish = done; }\n"
    "  function chLuck(x, z, space) {   /* c835: 행운 — 확률로 추가 보상 + 네잎클로버 */")

# ── 3. 세팅 포인트 = 처음 10 + 레벨 보상 3씩 + 행운으로 받은 것
rep("  const chLimPts = () => 10 + 3 * Math.floor((CH_SV.lvR || 0) / CH_LV_RW);",
    "  const chLimPts = () => 10 + 3 * Math.floor((CH_SV.lvR || 0) / CH_LV_RW) + (CH_SV.limB || 0) /* c1506: 행운으로 받은 세팅 포인트 */;")
pathlib.Path('c1506_patch.py').write_text('C1506_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
