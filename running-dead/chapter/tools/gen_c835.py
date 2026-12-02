import pathlib, re
s = pathlib.Path('c834.mjs').read_text()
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

# ══ c835: ① 특성 강화 제약 없앰 (특성 포인트 없이도 강화 · 최대 10단계는 그대로)
#         ② 새 특성 '행운' 🍀 — 강화제 박스 · 보물상자 · 수송차를 부수면 5~15% 확률로 추가 보상: 랜덤 강화제 3~7개 또는 유전자 5~10개 (바닥에 뿌려져 주워 먹음) · 터질 때 네잎클로버 연출 ══
rep("const CH_TR_ON = ['start', 'str', 'amp', 'wpn'];", "const CH_TR_ON = ['start', 'str', 'amp', 'wpn', 'luck'];   /* c835: 행운 */")
L = line("const chTpLeft = () => chTpAll() - CH_TR_ON.reduce("); i = L.index("}, 0);"); rep(L, L[:i].replace("chTpAll() - CH_TR_ON", "Math.max(0, chTpAll() - CH_TR_ON") + "}, 0));" + L[i + 6:])
rep("    { k: 'wpn', ic: '🔓', nm: '무기 해금', step: true,", "    { k: 'luck', ic: '🍀', nm: '행운', step: true, fx: (L) => `추가 보상 확률 ${chLuckP(L).toFixed(1)}%` },   /* c835 */\n    { k: 'wpn', ic: '🔓', nm: '무기 해금', step: true,")
rep("  const CH_TR_MAX = 30;", "  const chLuckP = (L = chTrait('luck')) => { const S = Math.floor(L / 3); return S > 0 ? 5 + 10 * (S - 1) / 9 : 0; };   /* c835: 행운 — 1단계 5% → 10단계 15% (게이지 3칸 = 한 단계) */\n  const CH_TR_MAX = 30;")
rep("      str: '내 미는 힘이 세집니다.", "      luck: '강화제 박스 · 보물상자 · 수송차를 부술 때 확률로 추가 보상을 얻습니다. 랜덤 강화제 3~7개 또는 유전자 5~10개가 그 자리에 뿌려집니다. 1단계 5%에서 단계마다 약 1.1%씩 올라 10단계면 15%입니다. 게이지 3칸을 채우면 한 단계가 오릅니다.',   /* c835 */\n      str: '내 미는 힘이 세집니다.")
rep("      wpn: { ds: '5종류의 무기를 한 단계 더 강화시킬 수 있습니다.',", "      luck: { ds: '보물을 열 때 추가 보상을 얻을 확률이 생깁니다.', v: (S) => `추가 보상 확률 ${chLuckP(S * 3).toFixed(1)}%` },   /* c835 */\n      wpn: { ds: '5종류의 무기를 한 단계 더 강화시킬 수 있습니다.',")
rep("const k = b.dataset.tr; if (!k) return; const l = chTrait(k); if (l >= CH_TR_MAX || chTpLeft() < chTrCost(l)) return;", "const k = b.dataset.tr; if (!k) return; const l = chTrait(k); if (l >= CH_TR_MAX) return;   /* c835: 포인트 제약 없음 */")
rep("<button class=\"up\" data-tr=\"${D.k}\" ${tp < c ? 'disabled' : ''}>", "<button class=\"up\" data-tr=\"${D.k}\">")
rep("  function chGeneDrop(x, z, space) {", "  function chGeneDrop(x, z, space, nn) {   /* c835: nn = 정한 개수 */")
rep("    const n = 1 + Math.floor(Math.random() * 4), a0 = Math.random() * 6.283;", "    const n = nn || 1 + Math.floor(Math.random() * 4), a0 = Math.random() * 6.283;")
rep("      const a = a0 + i / n * 6.283 + rand(-0.4, 0.4), r = rand(0.7, 1.3);", "      const a = a0 + i / n * 6.283 + rand(-0.4, 0.4), r = nn ? rand(0.8, 1.9) : rand(0.7, 1.3);")
LUCK = r'''  const chCloverTex = (() => { const cv = document.createElement('canvas'); cv.width = cv.height = 128; const g = cv.getContext('2d'); g.translate(64, 60);   /* c835: 네잎클로버 */
    g.strokeStyle = '#1d5a1a'; g.lineWidth = 9; g.lineCap = 'round'; g.beginPath(); g.moveTo(0, 6); g.quadraticCurveTo(10, 34, 4, 56); g.stroke();
    for (let i = 0; i < 4; i++) { g.save(); g.rotate(i * Math.PI / 2 + Math.PI / 4); for (const s of [-1, 1]) { g.beginPath(); g.arc(s * 11, -22, 15, 0, Math.PI * 2); g.fillStyle = '#123d10'; g.fill(); } g.beginPath(); g.moveTo(-24, -22); g.lineTo(0, 4); g.lineTo(24, -22); g.fill(); for (const s of [-1, 1]) { g.beginPath(); g.arc(s * 11, -22, 11, 0, Math.PI * 2); g.fillStyle = '#4fd34a'; g.fill(); } g.beginPath(); g.moveTo(-20, -20); g.lineTo(0, 0); g.lineTo(20, -20); g.fill(); g.restore(); }
    g.beginPath(); g.arc(0, 0, 6, 0, Math.PI * 2); g.fillStyle = '#9dff8a'; g.fill(); return new THREE.CanvasTexture(cv); })();
  function chLuck(x, z, space) {   /* c835: 행운 — 확률로 추가 보상 + 네잎클로버 */
    const p = chLuckP(); if (!(p > 0) || Math.random() * 100 >= p) return false;
    const f = puff(x, 1.1, z, 0xffffff, 0.5, 2.1, 1.2, 0, 1.3, 0, 1); f.s.material.map = chCloverTex; f.late = true; f.s.renderOrder = UI_ME + 60;   // 클로버가 톡 솟았다 사라진다
    const fl = puff(x, 0.9, z, 0xc8ffb0, 0.8, 4.2, 0.25, 0, 0, 0, 1); fl.s.material.map = flashTex; fl.peak = true;
    for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2, sp = rand(2.5, 4); const s = puff(x, 0.9, z, i % 2 ? 0x7dff6a : 0xffef7a, 0.22, 0.05, rand(0.5, 0.8), Math.cos(a) * sp, rand(1, 2.5), Math.sin(a) * sp, 1); s.s.material.map = flashTex; s.peak = true; }
    if (Math.random() < 0.5) { const n = 3 + Math.floor(Math.random() * 5); for (let i = 0; i < n; i++) chEnhDrop(CH_ENH_K[Math.floor(Math.random() * CH_ENH_K.length)], 1, x, z, space, 0.9, 2.0); }   // 랜덤 강화제 3~7
    else chGeneDrop(x, z, space, 5 + Math.floor(Math.random() * 6));   // 유전자 5~10
    return true;
  }
'''
rep("  function chEbBreak(b) {", LUCK + "  function chEbBreak(b) {")
rep("    if (q.eq) chEqDrop(q.eq, b.foot.x, b.foot.z, b.space);   /* c750: 장비도 같이 튀어나온다 */", "    if (q.eq) chEqDrop(q.eq, b.foot.x, b.foot.z, b.space);   /* c750: 장비도 같이 튀어나온다 */\n    if (CHAPTER) chLuck(b.foot.x, b.foot.z, b.space);   /* c835: 행운 */")
rep("    chChestN++;", "    chChestN++; if (CHAPTER) chLuck(b.foot.x, b.foot.z, b.space);   /* c835: 행운 */")
rep("    if (car.looted) return; car.looted = true; if (car.qm) car.qm.visible = false;", "    if (car.looted) return; car.looted = true; if (car.qm) car.qm.visible = false; if (CHAPTER) chLuck(car.x, car.z, null);   /* c835: 행운 */")
pathlib.Path('c835_patch.py').write_text('C835_R = ' + repr(R) + '\n')
print(len(R))
