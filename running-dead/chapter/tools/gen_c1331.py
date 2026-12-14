import pathlib
s = pathlib.Path('c1330.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
import json as _j
def cut(a, b):
    i = s.index(a); j = s.index(b, i); assert s.count(a) == 1, a; return s[i:j]
# --- 맵 넓이 20% ↓ ---
_a = s.index('  const CH_MAP = CH_LIM ? ') + len('  const CH_MAP = CH_LIM ? '); _b = s.index(' /* c1326: 넓이 절반 · c1320', _a)
_old = s[_a:_b]; _m = _j.loads(_old)
Z = 100000   # c1331: 끝없는 맵 — 구역은 사실상 무한, 지도 창(mm ±60)이 나를 따라 움직인다 (chLimMove)
_m.update({"mm": {"x0": -60, "z0": -60, "x1": 60, "z1": 60}, "zones": [[-Z, -Z, Z, Z]], "roads": [], "net": [{"nodes": [], "edges": []}]})
rep(_old + ' /* c1326: 넓이 절반', _j.dumps(_m, separators=(',', ':'), ensure_ascii=False) + ' /* c1331: 끝없는 맵 (지도 창이 나를 따라온다) · c1326: 넓이 절반')
# --- 상수 · 웨이브 짜기 ---
rep(cut('  const CH_LIM_R = 25.7', '  function chLimSetup'), r'''  const CH_LIM_R = 23 /* c1331: 적이 나오는 거리 — 내 둘레 이 반지름의 원 위 (끝없는 맵) */, CH_LIM_TL = 60 /* 웨이브마다 제한 시간 */, CH_LIM_CIV = 30, CH_LIM_CIVT = 5, CH_LIM_OUT = 15, CH_LIM_WAIT = 20, CH_LIM_GRP = 4, CH_LIM_GAP = 5, CH_LIM_PT = 100;   // c1331: 4그룹 (0 · 5 · 10 · 15초) · 그룹마다 100점 언저리 · 그 뒤 20초 쉼
  let chLim = null, chLimRingM = null, chLimH = null, chLimB = null, chLimG = null, chLimDrT = {};
  const CH_LIM_RW = { gem: 3, genes: 50, enh: 10 };   // c1331: 웨이브 보상 — 셋 중 랜덤 (강화제는 무기 한 종류) · 20초 동안 3분의 1까지 준다
  const chLimRwMin = (k) => Math.round(CH_LIM_RW[k] / 3);
  const chLimRk = () => { const k = ['gem', 'genes', 'enh'][Math.floor(Math.random() * 3)]; return k === 'enh' ? { k, wp: CH_EU_TABS[Math.floor(Math.random() * CH_EU_TABS.length)] } : { k }; };
  const chLimRw = (min) => { const r = chLim.rk || chLimRk(), F = CH_LIM_RW[r.k], M = chLimRwMin(r.k); return { k: r.k, wp: r.wp, n: min || chLim.cd < 0 ? M : Math.max(M, F - Math.floor((CH_LIM_WAIT - chLim.cd) * (F - M) / CH_LIM_WAIT + 1e-6)) }; };
  const chLimKey = (r) => r.k === 'enh' ? 'enh:' + r.wp : r.k;
  const chLimKI = (key, px) => key === 'gem' ? CH_GEM_I(px) : key === 'genes' ? CH_GENE_I(px) : chEnhImg(key.slice(4), px);
  const CH_LIM_SC = { orange: 5, drone: 5, red: 10, police: 15, soldier: 25, sg: 30, robot: 30, sniper: 40 };   // c1331: 적 점수
  const CH_LIM_HUM = ['orange', 'red', 'police', 'soldier', 'sniper'], CH_LIM_MAC = ['sg', 'robot', 'drone'];
  const chLimDrone = (w) => { const b = Math.floor((w - 1) / 10); if (!chLimDrT[b]) { const a = Math.floor(Math.random() * 10); let c = Math.floor(Math.random() * 9); if (c >= a) c++; chLimDrT[b] = [a, c]; } return chLimDrT[b].includes((w - 1) % 10); };   // 드론은 웨이브 10개 중 2개에서만
  function chLimMakeG(T, must) {   // 그룹 하나 — 2 ~ 3종 · 100점 언저리
    const n = 2 + Math.floor(Math.random() * 2), ts = T.slice().sort(() => Math.random() - 0.5).slice(0, n);
    if (must && !ts.includes(must)) ts[0] = must;
    const u = ts.slice(), tg = CH_LIM_PT + rand(-10, 10); let sc = ts.reduce((a, k) => a + CH_LIM_SC[k], 0);
    for (let f = 0; f < 8;) { const k = ts[Math.floor(Math.random() * n)], c = CH_LIM_SC[k]; if (Math.abs(sc + c - tg) < Math.abs(sc - tg)) { u.push(k); sc += c; } else f++; }
    return { u: u.sort(() => Math.random() - 0.5), s: sc };
  }
  function chLimMake(w) {   // 웨이브 하나 — 4그룹 · 인간과 기계가 반드시 섞인다 · 드론은 정해진 웨이브에서만 (그땐 꼭 나온다)
    const dr = chLimDrone(w), T = CH_LIM_HUM.concat(dr ? CH_LIM_MAC : CH_LIM_MAC.filter((k) => k !== 'drone'));
    for (let t = 0; ; t++) { const di = dr ? Math.floor(Math.random() * CH_LIM_GRP) : -1, G = Array.from({ length: CH_LIM_GRP }, (_, i) => chLimMakeG(T, i === di ? 'drone' : null)), L = G.flatMap((g) => g.u);
      if (t < 300 && !(L.some((k) => CH_LIM_HUM.includes(k)) && L.some((k) => CH_LIM_MAC.includes(k)))) continue;
      const C = {}; for (const k of L) C[k] = (C[k] || 0) + 1;
      return { w, n: L.length, sc: G.reduce((a, g) => a + g.s, 0), g: G.map((g) => g.u), gs: G.map((g) => g.s), C, dr }; }
  }
''')
rep("got: 0, paid: 0, disp: CH_SV.gem || 0,", "got: {}, paid: {}, disp: { gem: CH_SV.gem || 0, genes: CH_SV.genes || 0 }, s0: {}, ls: {}, rk: null, dl: {}, tl: Infinity, to: false, ex: false,")
rep("    chLimRing(); chLimHudInit(); if (!window.__rdInfo) {", "    chLimDrT = {}; chLimHudInit(); if (!window.__rdInfo) {")
rep("chLimSpawn(LS.best + 1, chLimMin()); }", "chLimSpawn(LS.best + 1, chLimRw(true)); }")
# --- 부르기 · 그룹 · 틱 · 지급 ---
rep("    chLim.lock[w] = rw; chLim.n0[w] = P.n; chLim.left[w] = P.n; chLim.w = w; chLim.t = 0; chLim.cd = -1; chLim.got += rw;",
    "    const key = chLimKey(rw); chLim.lock[w] = rw; chLim.n0[w] = P.n; chLim.s0[w] = P.sc; chLim.left[w] = P.n; chLim.ls[w] = P.sc; chLim.w = w; chLim.t = 0; chLim.cd = -1; chLim.rk = null; chLim.dl[w] = chLim.T + CH_LIM_TL; chLim.got[key] = (chLim.got[key] || 0) + rw.n;")
rep("      if (t === 'drone') { const d = chDroneAdd(x, z); d.limW = e.w; return; }", "      if (t === 'drone') { const d = chDroneAdd(x, z); d.limW = e.w; d.limT = t; return; }")
rep("t === 'red' ? 'attacker' : t === 'sg' ? 'police' : t); if (t === 'red') chVig(c);", "t === 'red' || t === 'orange' ? 'attacker' : t === 'sg' ? 'police' : t); c.limT = t; if (t === 'red') chVig(c);")
rep(cut("  const chLimAlive = (w) =>", "  function chLimTick(dt)"),
    "  const chLimAlive = (w) => { let n = 0, sc = 0; const a = (t) => { n++; sc += CH_LIM_SC[t] || 0; }; for (const b of bodies) if (b.limW === w && b.kind === 'citizen' && b.hp > 0 && !isZombie(b)) a(b.limT); for (const d of chDrones) if (d.limW === w && !d.dead) a('drone'); for (const e of chLim.q) if (e.w === w) e.u.forEach(a); chLim.ls[w] = sc; return n; };   // 아직 안 나온 그룹도 남은 수 · c1331: 남은 점수도\n")
rep("    const w = chLim.w, half = (chLim.left[w] ?? 0) <= chLim.n0[w] / 2;", "    { let m = Infinity; for (const k in chLim.dl) { if (chLim.dl[k] <= chLim.T) { if (chLimAlive(+k) === 0) { chLimPay(+k); continue; } chLim.to = true; chLim.tl = 0; chLimHud(); killZombie(me); return; } m = Math.min(m, chLim.dl[k]); } chLim.tl = m - chLim.T; }   /* c1331: 웨이브마다 나온 뒤 60초 안에 다 잡아야 한다 — 못 잡으면 사망 */\n    const w = chLim.w, half = (chLim.ls[w] ?? 0) <= chLim.s0[w] / 2;   /* c1331: 절반 = 점수 절반 */")
rep("    if (chLim.cd < 0 && (chLim.t >= CH_LIM_WAIT || half)) { chLim.cd = CH_LIM_WAIT; chLim.nx = chLimMake(w + 1); }", "    if (chLim.cd < 0 && (chLim.t >= CH_LIM_OUT || half)) { chLim.cd = CH_LIM_WAIT; chLim.rk = chLimRk(); chLim.nx = chLimMake(w + 1); }")
rep("if (chLim.cd >= 0 && (chLim.cd -= dt) <= 0) { chLim.cd = 0; chLimSpawn(w + 1, chLimMin()); }", "if (chLim.cd >= 0 && (chLim.cd -= dt) <= 0) { chLim.cd = 0; chLimSpawn(w + 1, chLimRw(true)); }")
rep("chLimSpawn(chLim.w + 1, chLimShow());", "chLimSpawn(chLim.w + 1, chLimRw());")
rep("    const LS = CH_SV.lim; CH_SV.gem = (CH_SV.gem || 0) + r; chLim.paid += r;",
    "    delete chLim.dl[w]; const LS = CH_SV.lim, key = chLimKey(r); if (r.k === 'gem') CH_SV.gem = (CH_SV.gem || 0) + r.n; else if (r.k === 'genes') CH_SV.genes = (CH_SV.genes || 0) + r.n; else { CH_SV.enh = CH_SV.enh || {}; CH_SV.enh[r.wp] = (CH_SV.enh[r.wp] || 0) + r.n; } chLim.paid[key] = (chLim.paid[key] || 0) + r.n;")
# --- 날아가는 보상 ---
rep("  function chLimGot(n) {", "  function chLimGot(rw) { const key = chLimKey(rw), tot = rw.n, n = rw.k === 'gem' ? tot : Math.min(tot, 5); if (chLim.disp[key] === undefined) chLim.disp[key] = rw.k === 'enh' ? (CH_SV.enh && CH_SV.enh[rw.wp]) || 0 : 0; chLimGHud(); const row = () => chLimG.querySelector('[data-k=\"' + key + '\"]');")
rep("if (!chLimG) return; const f = document.createElement('div'); f.innerHTML = CH_GEM_I(30);", "if (!chLimG || !row()) return; const f = document.createElement('div'); f.innerHTML = chLimKI(key, 30);")
rep("const done = () => { f.remove(); chLim.disp++; chLimGHud(); const ic = chLimG.firstElementChild, b = ic.getBoundingClientRect(),", "const done = () => { f.remove(); chLim.disp[key] += Math.floor(tot * (i + 1) / n) - Math.floor(tot * i / n); chLimGHud(); const ic = row().firstElementChild, b = ic.getBoundingClientRect(),")
rep("if (chLimG.animate) chLimG.animate([{ transform: 'scale(1.45)' }, { transform: 'scale(1)' }], { duration: 260, easing: 'ease-out' });", "if (row().animate) row().animate([{ transform: 'scale(1.45)' }, { transform: 'scale(1)' }], { duration: 260, easing: 'ease-out' });")
rep("      const ic = chLimG.firstElementChild, b = ic.getBoundingClientRect(), dx =", "      const ic = row().firstElementChild, b = ic.getBoundingClientRect(), dx =")
# --- 왼쪽 위 칸 · 버튼 · 종료 화면 ---
rep("  function chLimGHud() { if (chLimG) chLimG.lastChild.textContent = chLim.disp; }",
    "  function chLimGHud() { if (!chLimG) return; const h = Object.keys(chLim.disp).map((k) => `<span data-k=\"${k}\" style=\"display:flex;align-items:center;gap:5px;transform-origin:20% 50%\"><span style=\"display:flex\">${chLimKI(k, 20)}</span><span>${chLim.disp[k]}</span></span>`).join(''); if (h !== chLimG._h) { chLimG._h = h; chLimG.innerHTML = h; } }   /* c1331: 보석 · 유전자 · 이번 판에 얻은 강화제 */")
rep("pointer-events:none;display:flex;align-items:center;gap:5px;padding:4px 10px 4px 6px;border-radius:14px;background:rgba(0,0,0,.45);font:900 17px/1 system-ui,sans-serif;color:#fff;text-shadow:0 1px 3px rgba(0,0,0,.85);transform-origin:20% 50%';",
    "pointer-events:none;display:flex;flex-direction:column;align-items:flex-start;gap:5px;padding:5px 10px 5px 6px;border-radius:14px;background:rgba(0,0,0,.45);font:900 17px/1 system-ui,sans-serif;color:#fff;text-shadow:0 1px 3px rgba(0,0,0,.85)';")
rep("      chLimG.innerHTML = `<span style=\"display:flex\">${CH_GEM_I(20)}</span><span>0</span>`; stage.appendChild(chLimG); }", "      stage.appendChild(chLimG); }\n    chLimG._h = '';")
rep("    const n = chLimShow(), sec = Math.max(1, Math.ceil(chLim.cd - 1e-6)), key = chLim.w + ':' + n + ':' + sec;", "    const rw = chLimRw(), n = rw.n, sec = Math.max(1, Math.ceil(chLim.cd - 1e-6)), key = chLim.w + ':' + chLimKey(rw) + ':' + n + ':' + sec;")
rep("${CH_GEM_I(15)}${n}</span></button>`;", "${chLimKI(chLimKey(rw), 15)}${n}</span></button>`;")
_e = cut("    const lost = chLim.got - chLim.paid;", "    o.addEventListener('click', (e) => { const b = e.target.closest('button'); if (!b) return; try { window.name = b.dataset.a === 'again'")
rep(_e, r'''    const keys = Object.keys(chLim.got), nm = (k) => k === 'gem' ? '보석' : k === 'genes' ? '유전자' : '강화제', anyLost = keys.some((k) => chLim.got[k] > (chLim.paid[k] || 0));
    const o = document.createElement('div'); o.style.cssText = 'position:fixed;inset:0;z-index:3000;background:rgba(0,0,0,.78);display:flex;align-items:center;justify-content:center;font-family:system-ui,sans-serif';
    const B = (a, t, bg, sh) => `<button data-a="${a}" style="display:block;width:100%;margin-top:10px;padding:14px 0;border:0;border-radius:15px;background:${bg};box-shadow:0 4px 0 ${sh};font:900 18px system-ui;color:#fff">${t}</button>`;
    const row = (k) => { const g = chLim.got[k], p = chLim.paid[k] || 0; return `<div style="display:flex;justify-content:space-between;align-items:center;padding:5px 4px"><span style="display:flex;align-items:center;gap:6px">${chLimKI(k, 20)}${nm(k)}</span><span style="display:flex;align-items:center;gap:8px">${g > p ? `<span style="font-size:13px;color:#ff6b6b">−${g - p}</span>` : ''}<b style="font-size:19px;color:#7fe3ff">${p}</b></span></div>`; };   /* c1331: 보상 종류마다 한 줄 — 받은 수 (빨강 = 못 깬 웨이브라 빠진 수) */
    o.innerHTML = `<div style="width:min(320px,86vw);max-height:92vh;overflow:auto;padding:22px 18px 18px;border-radius:20px;background:#151b25;color:#e8ecf2;text-align:center;font:800 15px system-ui"><div style="font:900 24px system-ui;margin-bottom:14px">${chLim.to ? '시간 초과' : '한계 도전 종료'}</div>` +
      `<div style="margin-bottom:6px">깬 웨이브 <b style="color:#ffd34d;font-size:22px">${chLim.clr}</b></div><div style="margin-bottom:12px;color:#c9d3e0">최고 기록 ${CH_SV.lim.best}</div>` +
      `<div style="padding:6px 8px;border-radius:12px;background:#0f141c;text-align:left"><div style="padding:3px 4px 5px;font-size:13px;color:#9aa6b8">받은 보상${anyLost ? ' <span style="color:#ff9a9a">(빨강: 못 깬 웨이브라 빠짐)</span>' : ''}</div>` + keys.map(row).join('') + `</div>` + B('again', '다시 도전', 'linear-gradient(#ff6b6b,#c62828)', '#6d1010') + B('out', '나가기', '#3a4250', '#20262f') + `</div>`;
''')
_t = cut("    if (lost > 0) { const pd = o.querySelector('.pd');", "  function chStartGear")
rep(_t, "  }\n")
# --- 끝없는 맵 ---
rep("r = Math.sqrt(Math.random()) * (CH_LIM_R - 1.5), x = Math.cos(a) * r, z = Math.sin(a) * r;\n      if (Math.hypot(x - me.foot.x, z - me.foot.z) < dMe || !freeSpot(x, z, null)) continue;", "r = Math.sqrt(Math.random()) * (CH_LIM_R - 1.5), x = me.foot.x + Math.cos(a) * r, z = me.foot.z + Math.sin(a) * r;   /* c1331: 내 둘레 */\n      if (r < dMe || !freeSpot(x, z, null)) continue;")
rep("    { const B = new Set(bodies); chLim.civ = chLim.civ.filter(", "    for (const c of chLim.civ) if (c.kind === 'citizen' && !isZombie(c) && Math.hypot(c.foot.x - me.foot.x, c.foot.z - me.foot.z) > 40) { chBTgone(c); chLimCiv(12); }   /* c1331: 너무 멀어진 사람은 지우고 내 둘레에 다시 */\n    { const B = new Set(bodies); chLim.civ = chLim.civ.filter(")
rep(cut("  function chLimRing() {", "  function chLimSpawn(w, rw)"), """  function chLimMove() {   // c1331: 끝없는 맵 — 지도 창(±60칸)이 나를 따라 4칸 단위로 옮겨 간다 (길 찾기 · 드론 격자는 다시 만든다 · 창 밖에 처진 몸은 창 가장자리로 끌려온다)
    if (!chLim.ex) { chLim.ex = true; explored.fill(1); mmDirty = true; }
    const ox = me.foot.x - (MM.x0 + MM.x1) / 2, oz = me.foot.z - (MM.z0 + MM.z1) / 2; if (Math.abs(ox) < 8 && Math.abs(oz) < 8) return;
    const dx = Math.round(ox / 4) * 4, dz = Math.round(oz / 4) * 4; MM.x0 += dx; MM.x1 += dx; MM.z0 += dz; MM.z1 += dz; cfAt = -1e9; cfKey = ''; chDG = null; mmDirty = true;
  }
""")
rep("    if (CH_LIM) chLimWall();   /* c1320: 원 밖으로 못 나간다 */", "    if (CH_LIM && chLim && me) chLimMove();   /* c1331: 끝없는 맵 */")
rep("    const quad = (w, h, x, z, m) => { const q = new THREE.Mesh(new THREE.PlaneGeometry(w, h).rotateX(-Math.PI / 2), m); q.position.set(x, 0.03, z);", "    const quad = (w, h, x, z, m) => { if (CH_LIM) return;   /* c1331: 끝없는 맵 — 경계 없음 */ const q = new THREE.Mesh(new THREE.PlaneGeometry(w, h).rotateX(-Math.PI / 2), m); q.position.set(x, 0.03, z);")
rep("      for (let j = 0; j < 14; j++) { const r = CH_LIM_R - 1.2 - Math.random() * 3.5, b = a + rand(-0.12, 0.12); x = Math.cos(b) * r; z = Math.sin(b) * r; if (t === 'drone' || freeSpot(x, z, null)) break; }",
    "      { const r = CH_LIM_R + rand(-0.6, 0.6), b = a + rand(-0.12, 0.12); x = me.foot.x + Math.cos(b) * r; z = me.foot.z + Math.sin(b) * r; }   /* c1331: 내 둘레 23칸 원 위 */")
rep("    const h = `웨이브 ${chLim.w}<div style=\"font:800 12px system-ui;margin-top:4px;color:#c9d3e0\">최고 ${CH_SV.lim.best}</div>`;\n    if (h !== chLimH._h) { chLimH._h = h; chLimH.innerHTML = h; }",
    "    const tl = chLim.tl, ts = Math.max(0, Math.ceil(tl - 1e-6)), hot = ts <= 10;   /* c1331: 제한 시간 게이지 — 가장 급한 웨이브 · 마지막 10초는 크게 */\n    const h = `웨이브 ${chLim.w}<div style=\"font:800 12px system-ui;margin-top:4px;color:#c9d3e0\">최고 ${CH_SV.lim.best}</div>` + (isFinite(tl) ? `<div style=\"margin:6px auto 0;width:130px;height:9px;border-radius:5px;background:rgba(0,0,0,.55);overflow:hidden;box-shadow:0 0 0 1px rgba(255,255,255,.3)\"><div style=\"width:${Math.max(0, Math.min(100, Math.round(tl / CH_LIM_TL * 100)))}%;height:100%;background:${hot ? '#ff4a3c' : '#ffd34d'}\"></div></div><div class=\"tn\" style=\"font:900 ${hot ? 44 : 14}px/1 system-ui;margin-top:${hot ? 6 : 3}px;color:${hot ? '#ff4a3c' : '#fff'}${hot ? ';text-shadow:0 0 12px rgba(255,60,40,.9),0 2px 6px rgba(0,0,0,.95)' : ''}\">${ts}</div>` : '');\n    if (h !== chLimH._h) { chLimH._h = h; chLimH.innerHTML = h; if (hot && ts !== chLimH._ts) { chLimH._ts = ts; const e = chLimH.querySelector('.tn'); if (e && e.animate) e.animate([{ transform: 'scale(1.7)' }, { transform: 'scale(1)' }], { duration: 320, easing: 'ease-out' }); } }")
import pathlib; pathlib.Path('c1331_patch.py').write_text('C1331_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
