import pathlib, re
s = pathlib.Path('c749.mjs').read_text()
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


# ══ c750: 장비 5종 (권총 · 책 · 글러브 · 운동화 · 프로틴) — 랜드마크 강화제 박스 하나에 하나씩 · 줍기 연출 = 강화제와 같음 · 왼쪽 위 강화제 옆 세로 줄 · 아웃게임 장비 탭 (보유 수만) ══
EQ = r'''
  const CH_EQ_K = ['pistol', 'book', 'glove', 'shoes', 'protein'];   /* c750: 장비 — 지금은 모으기만 (쓰는 곳은 나중에) */
  const CH_EQ = { pistol: { nm: '권총', col: '#8d99ab' }, book: { nm: '책', col: '#4f8fe8' }, glove: { nm: '글러브', col: '#e0533d' }, shoes: { nm: '운동화', col: '#2fb5c4' }, protein: { nm: '프로틴', col: '#f0a83a' } };
  function chEqDraw(g, k, S) {                 // 장비 한 개 — 동그라미 바탕(강화제 육각과 구분) + 아주 단순한 흰 그림
    const c = S / 2, u = S / 96; g.beginPath(); g.arc(c, c, S * 0.47, 0, Math.PI * 2); g.fillStyle = '#0b0e12'; g.fill(); g.beginPath(); g.arc(c, c, S * 0.41, 0, Math.PI * 2); g.fillStyle = CH_EQ[k].col; g.fill();
    g.fillStyle = '#fff'; g.strokeStyle = '#fff'; g.lineJoin = g.lineCap = 'round'; const R = (x, y, w, h, r) => { g.beginPath(); g.roundRect(x * u, y * u, w * u, h * u, r * u); g.fill(); };
    if (k === 'pistol') { R(26, 34, 46, 13, 3); R(30, 40, 14, 26, 4); }
    else if (k === 'book') { R(29, 26, 38, 44, 4); g.fillStyle = CH_EQ[k].col; R(36, 26, 4, 44, 1); g.fillRect(44 * u, 36 * u, 18 * u, 4 * u); }
    else if (k === 'glove') { R(32, 30, 30, 38, 12); R(24, 42, 12, 16, 6); }
    else if (k === 'shoes') { R(26, 32, 16, 30, 4); R(26, 50, 46, 14, 6); }
    else { R(34, 22, 28, 8, 3); R(30, 32, 36, 42, 7); g.fillStyle = CH_EQ[k].col; R(37, 44, 22, 8, 2); }
  }
  const chEqUrl = {};
  const chEqImg = (k, px) => { if (!chEqUrl[k]) { const c = document.createElement('canvas'); c.width = c.height = 96; chEqDraw(c.getContext('2d'), k, 96); chEqUrl[k] = c.toDataURL(); } return `<img src="${chEqUrl[k]}" width="${px}" height="${px}" style="display:block;flex:none">`; };
'''
L = line("  const chEnhImg = (k, px) => { if (!chEnhUrl[k])")
rep(L, L + EQ.rstrip('\n'))
# 박스 계획 — 랜드마크(창고 · 집 제외)마다 박스 하나에 장비 하나
rep("    for (let i = free.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [free[i], free[j]] = [free[j], free[i]]; }\n",
    "    for (const B of Bs) if (CH_LM.has(B.type) && B.bxPlan.length) B.bxPlan[Math.floor(Math.random() * B.bxPlan.length)].eq = chEqPick(B.type);   /* c750: 랜드마크 박스 하나에 장비 하나 */\n"
    "    for (let i = free.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [free[i], free[j]] = [free[j], free[i]]; }\n")
rep("  let chEbStat = { n: 0, put: 0, sup: {}, broke: 0 };\n",
    "  let chEbStat = { n: 0, put: 0, sup: {}, broke: 0 };\n"
    "  const chEqPick = (t) => t === 'army' || t === 'police' ? 'pistol' : t === 'library' ? 'book' : t === 'gym' ? 'protein' : ((r) => r < 0.15 ? 'book' : r < 0.3 ? 'protein' : r < 0.65 ? 'glove' : 'shoes')(Math.random());   /* c750: 군사시설 · 경찰서 = 권총 · 도서관 = 책 · 헬스장 = 프로틴 · 나머지 = 책 15 · 프로틴 15 · 글러브 35 · 운동화 35 */\n"
    "  const chRunEq = {}, chEqShow = {}; let chEqEl = null;\n")
sub("    chEbStat = { n: 0, put: 0, sup: { awaken: 0, mutate: 0, taser: 0, cash: 0, bomb: 0 }, broke: 0 };", "for (const k of CH_ENH_K) { chRunEnh[k] = 0; chEnhShow[k] = 0; }", "for (const k of CH_ENH_K) { chRunEnh[k] = 0; chEnhShow[k] = 0; } for (const k of CH_EQ_K) { chRunEq[k] = 0; chEqShow[k] = 0; } if (chEqEl) chEqEl.innerHTML = '';")
rep("    chEbStat.broke++; chEnhDrop(q.k, n, b.foot.x, b.foot.z, b.space, 0.7, 1.5);\n",
    "    chEbStat.broke++; chEnhDrop(q.k, n, b.foot.x, b.foot.z, b.space, 0.7, 1.5);\n    if (q.eq) chEqDrop(q.eq, b.foot.x, b.foot.z, b.space);   /* c750: 장비도 같이 튀어나온다 */\n")
# 떨어뜨리기 · 줍기 · 왼쪽 위 표시
rep("  function chEnhHud() {\n",
    "  const chEqTexC = {}, chEqTex = (k) => chEqTexC[k] || (chEqTexC[k] = chTexOf(96, 96, (g) => chEqDraw(g, k, 96)));\n"
    "  function chEqDrop(k, x, z, space) {          // c750: 장비 한 개 — 강화제처럼 튀어나와 땅에 떨어진다\n"
    "    const a = Math.random() * 6.283, r = rand(0.9, 1.5); let tx = x + Math.cos(a) * r, tz = z + Math.sin(a) * r;\n"
    "    if (spaceOf(tx, tz) !== (space || null) || blocked(x, z, tx, tz)) { tx = x + Math.cos(a) * 0.25; tz = z + Math.sin(a) * 0.25; }\n"
    "    const p = { kind: 'eq', qk: k, x: tx, z: tz, x0: x, z0: z, space, t: -0.08 };\n"
    "    p.s = new THREE.Sprite(new THREE.SpriteMaterial({ map: chEqTex(k), transparent: true, depthTest: false, depthWrite: false })); p.s.renderOrder = UI - 1; p.s.scale.set(1.25, 1.25, 1); p.s.position.set(x, 0.7, z); scene.add(p.s);\n"
    "    pickups.push(p);\n"
    "  }\n"
    "  function chEqHud() {\n"
    "    if (!chEqEl) { chEqEl = document.createElement('div'); chEqEl.id = 'eqh'; chEqEl.style.cssText = 'position:absolute;z-index:4;pointer-events:none;display:flex;flex-direction:column;align-items:flex-start;gap:3px;font:800 11px/1 system-ui,sans-serif;color:#fff;text-shadow:0 1px 3px rgba(0,0,0,0.85)'; stage.appendChild(chEqEl); }\n"
    "    chEqEl.style.top = 'calc(' + (chMisEl ? 88 : 52) + 'px + env(safe-area-inset-top, 0px))'; chEqEl.style.left = 'calc(max(16px, env(safe-area-inset-left, 0px)) + ' + (CH_ENH_K.some((k) => chRunEnh[k]) ? 44 : 0) + 'px)';   // 강화제 세로 줄 바로 옆\n"
    "    chEqEl.innerHTML = CH_EQ_K.filter((k) => chRunEq[k]).map((k) => `<span data-k=\"${k}\" style=\"display:flex;align-items:center;gap:3px\">${chEqImg(k, 13)}<b style=\"font-weight:800\">${chEqShow[k]}</b></span>`).join('');\n"
    "  }\n"
    "  function chEqEat(p) {                        // c750: 장비를 주웠다 — 바로 저장 · 강화제와 같은 연출로 왼쪽 위 장비 줄에 박힌다\n"
    "    if (chRunOver) return; const k = p.qk, col = CH_EQ[k].col;\n"
    "    CH_SV.eq = CH_SV.eq || {}; CH_SV.eq[k] = (CH_SV.eq[k] || 0) + 1; chRunEq[k] = (chRunEq[k] || 0) + 1; chSave(); chEqHud(); chEnhHud();\n"
    "    const el = chEqEl.querySelector('[data-k=\"' + k + '\"]'), [sx, sy] = toStage(new THREE.Vector3(p.x, 0, p.z).addScaledVector(UP, 0.7)), sr = stage.getBoundingClientRect();\n"
    "    const f = document.createElement('div'); f.innerHTML = chEqImg(k, 20); f.style.cssText = `position:absolute;left:${sx - 10}px;top:${sy - 10}px;z-index:30;pointer-events:none;filter:drop-shadow(0 0 6px ${col})`; stage.appendChild(f);\n"
    "    const done = () => { f.remove(); chEqShow[k] = (chEqShow[k] || 0) + 1; chEqHud(); const e2 = chEqEl.querySelector('[data-k=\"' + k + '\"]'); if (!e2) return; if (e2.animate) e2.animate([{ transform: 'scale(1.8)' }, { transform: 'scale(1)' }], { duration: 300, easing: 'ease-out' });\n"
    "      const b = e2.getBoundingClientRect(), cx = b.left - sr.left + 8, cy = b.top - sr.top + b.height / 2; for (let i = 0; i < 10; i++) { const q = document.createElement('div'), a = i / 10 * 6.283, d = 14 + Math.random() * 12; q.style.cssText = `position:absolute;left:${cx - 3}px;top:${cy - 3}px;width:6px;height:6px;border-radius:50%;z-index:31;pointer-events:none;background:${i % 2 ? col : '#fff'};box-shadow:0 0 6px ${col}`; stage.appendChild(q); const an = q.animate([{ transform: 'translate(0,0) scale(1)', opacity: 1 }, { transform: `translate(${Math.cos(a) * d}px,${Math.sin(a) * d}px) scale(.3)`, opacity: 0 }], { duration: 420, easing: 'ease-out' }); an.onfinish = () => q.remove(); } };\n"
    "    if (!el || !f.animate) done(); else { const b = el.getBoundingClientRect(), dx = b.left - sr.left + 8 - sx, dy = b.top - sr.top + b.height / 2 - sy; const an = f.animate([{ transform: 'translate(0,0) scale(1)' }, { transform: `translate(${dx * 0.35}px,${dy * 0.35 - 40}px) scale(1.4)`, offset: 0.4 }, { transform: `translate(${dx}px,${dy}px) scale(.6)` }], { duration: 520, easing: 'cubic-bezier(.45,0,.55,1)', fill: 'forwards' }); an.onfinish = done; }\n"
    "    for (let i = 0; i < 6; i++) { const a = i / 6 * Math.PI * 2; puff(p.x, 0.7, p.z, 0xffffff, 0.3, 0.9, 0.4, Math.cos(a) * 1.4, 1.0, Math.sin(a) * 1.4, 0.8); }\n"
    "  }\n"
    "  function chEnhHud() {\n")
# 강화제 줄이 처음 생기면 장비 줄도 옆으로 비켜 선다
sub("    chEnhEl.innerHTML = CH_ENH_K.filter((k) => chRunEnh[k]).map(", "</span>`).join('');   /* c691: 숫자 = 날아와 박힌 것까지 */", "</span>`).join('');   /* c691: 숫자 = 날아와 박힌 것까지 */ if (chEqEl) chEqEl.style.left = 'calc(max(16px, env(safe-area-inset-left, 0px)) + ' + (CH_ENH_K.some((k) => chRunEnh[k]) ? 44 : 0) + 'px)';   /* c750 */")
# pickupTick — 튀어나오기 · 높이 · 자석 · 줍기
subs("      if ((p.kind === 'gene' || p.kind === 'enh') && p.t < 0.45)", [("(p.kind === 'gene' || p.kind === 'enh') && p.t < 0.45", "(p.kind === 'gene' || p.kind === 'enh' || p.kind === 'eq') && p.t < 0.45")])
subs("      p.s.position.set(p.x, 0, p.z).addScaledVector(UP, (p.kind === 'gene' || p.kind === 'enh' ? 0.7 : 1.0)", [("(p.kind === 'gene' || p.kind === 'enh' ? 0.7 : 1.0)", "(p.kind === 'gene' || p.kind === 'enh' || p.kind === 'eq' ? 0.7 : 1.0)")])
sub("if (!p.mag && d <= CH_MAG_R * (p.snip || p.kind === 'enh' ? 2 : 1)", "p.snip || p.kind === 'enh' ? 2 : 1", "p.snip || p.kind === 'enh' || p.kind === 'eq' ? 2 : 1")
sub("        scene.remove(p.s); if (p.gl) {", "if (p.kind !== 'enh') p.s.material.map.dispose();", "if (p.kind !== 'enh' && p.kind !== 'eq') p.s.material.map.dispose();")
sub("        if (p.kind === 'heart') chHeartEat(); else if (p.kind === 'gene') chGeneEat(p);", "else if (p.kind === 'enh') chEnhEat(p);", "else if (p.kind === 'enh') chEnhEat(p); else if (p.kind === 'eq') chEqEat(p);")
# 아웃게임 — 장비 탭 (보유 수만)
sub("      h += `</div></div><div class=\"pn\"></div><div class=\"gof\"></div></div><div class=\"bt\">", "무기 강화${chEuCan() > 0 ? `<span class=\"bd2 dot\"></span>` : ''}</button></div>`;", "무기 강화${chEuCan() > 0 ? `<span class=\"bd2 dot\"></span>` : ''}</button><button class=\"ugb eqb${mode === 'eqs' ? ' on' : ''}\" data-eqs=\"1\"><span class=\"i\">${chEqImg('glove', 20)}</span>장비</button></div>`;   /* c750: 장비 탭 */")
rep("      const full = mode === 'trs' || mode === 'ehs';", "      const full = mode === 'trs' || mode === 'ehs' || mode === 'eqs';")
sub("    const tabOn = () => { for (const b of ov.querySelectorAll('.bt .ugb'))", "(b.dataset.ehs && mode === 'ehs')", "(b.dataset.ehs && mode === 'ehs') || (b.dataset.eqs && mode === 'eqs')")
rep("      if (mode === 'ug') upSheet(); else if (mode === 'trs') trSheet(); else if (mode === 'ehs') ehSheet(); else if (mode === 'set') setSheet(); else stagePanel(); fitMap(); };",
    "      if (mode === 'ug') upSheet(); else if (mode === 'trs') trSheet(); else if (mode === 'ehs') ehSheet(); else if (mode === 'eqs') eqSheet(); else if (mode === 'set') setSheet(); else stagePanel(); fitMap(); };\n"
    "    const eqSheet = () => { const have = (k) => (CH_SV.eq || {})[k] || 0;   /* c750: 장비 — 모은 수만 (쓰는 곳은 나중에) */\n"
    "      openSheet(`<div class=\"eq2\">${CH_EQ_K.map((k) => `<div class=\"eqr\">${chEqImg(k, 44)}<div class=\"n\">${CH_EQ[k].nm}</div><div class=\"c\">${have(k)}<span>개</span></div></div>`).join('')}</div>`, () => {}); };")
sub("      if (b) { if (b.dataset.ug) setMode('ug');", "else if (b.dataset.ehs) setMode('ehs');", "else if (b.dataset.ehs) setMode('ehs'); else if (b.dataset.eqs) setMode('eqs');")
L = line("#outg .ehw{display:flex;gap:5px;margin:8px 0}")
rep(L, L + "#outg .bt .ugb{width:min(96px,23.5vw)!important;font-size:15px!important}#outg .eq2{display:flex;flex-direction:column;gap:10px;padding:calc(64px + env(safe-area-inset-top,0px)) 4px 12px}#outg .eqr{display:flex;align-items:center;gap:14px;padding:12px 14px;border-radius:14px;background:#1d2430;border:1px solid #2a3442}#outg .eqr .n{flex:1;font:900 18px system-ui;color:#fff}#outg .eqr .c{font:900 22px system-ui;color:#fff}#outg .eqr .c span{font-size:13px;color:#8fa0b8;margin-left:2px}")
pathlib.Path('c750_patch.py').write_text('C750_R = ' + repr(R) + '\n')
print(len(R))
