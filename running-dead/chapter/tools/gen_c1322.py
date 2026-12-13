import pathlib
s = pathlib.Path('c1321.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
# ── c1322: 한계 도전 웨이브 — 인간 · 기계 섞기 (경찰 50마리 분량 · 6그룹 5초마다), 버튼 (출동 목록 · 남은 초 · 보상), 누르면 바로 획득 (왼쪽 위로 날아가 박힘), 못 깨면 결과창에서 차감 ──
_i = s.index('  const CH_LIM_R = 36.4'); _j = s.index('  function chStartGear() {', _i); OLD = s[_i:_j]
_a = OLD.index('  function chLimSetup() {'); _b = OLD.index('  function chLimSpawn(w, rw) {')
KEEP = OLD[_a:_b]
KEEP = KEEP.replace("chLim = { w: LS.best, t: 0, cd: -1, lock: {}, n0: {}, left: {}, done: new Set(), clr: LS.best, w0: LS.best + 1, got: 0, ck: 0 };",
  "chLim = { w: LS.best, t: 0, T: 0, cd: -1, lock: {}, n0: {}, left: {}, done: new Set(), clr: LS.best, w0: LS.best + 1, got: 0, paid: 0, disp: CH_SV.gem || 0, ck: 0, q: [], nx: null, src: null };")
KEEP = KEEP.replace("chLimRing(); chLimHudInit(); chLimSpawn(LS.best + 1, chLimMin());", "chLimRing(); chLimHudInit(); if (!window.__rdInfo) chLimSpawn(LS.best + 1, chLimMin());   // 첫 웨이브는 버튼이 없으니 최저 보상")
assert KEEP.count('paid: 0') == 1 and KEEP.count('__rdInfo) chLimSpawn') == 1
NEW = r'''  const CH_LIM_R = 36.4, CH_LIM_GEM = 5, CH_LIM_WAIT = 15, CH_LIM_BUD = 50, CH_LIM_GRP = 6, CH_LIM_GAP = 5;   // 원 반지름 · 웨이브 보상 보석 · 기다림 · 웨이브 분량 (경찰 50마리) · 6그룹 · 5초마다
  let chLim = null, chLimRingM = null, chLimH = null, chLimB = null, chLimG = null;
  const chLimMin = () => Math.round(CH_LIM_GEM * 2 / 5);   // 끝까지 기다리면 5분의 2
  const chLimShow = () => { if (!chLim || chLim.cd < 0) return CH_LIM_GEM; const st = CH_LIM_GEM - chLimMin(); return Math.max(chLimMin(), CH_LIM_GEM - Math.floor((CH_LIM_WAIT - chLim.cd) * st / CH_LIM_WAIT + 1e-6)); };   // 5 → 4 → 3 → 2 (5초마다 1)
  const CH_LIM_U = { police: 1, red: 1.2, soldier: 2, sniper: 2, sg: 2.8, robot: 3, drone: 1.5 };   // 경찰 몇 마리 분량 (체력 기준 — 경찰 233 · 빨강 283 · 군인 409 · 저격수 413 · 진압 로봇 664 · 군사 로봇 684, 드론은 어림)
  const CH_LIM_PH = [['police', 45], ['red', 25], ['soldier', 20], ['sniper', 10]], CH_LIM_PM = [['sg', 40], ['robot', 35], ['drone', 25]];   // 인간 · 기계 안에서 뽑히는 비율
  const CH_LIM_ORD = ['police', 'red', 'soldier', 'sniper', 'sg', 'robot', 'drone'];
  const chLimPick = (P) => { let r = Math.random() * P.reduce((a, q) => a + q[1], 0); for (const [k, p] of P) if ((r -= p) < 0) return k; return P[0][0]; };
  function chLimMake(w) {   // 웨이브 하나 — 인간 : 기계 = 2:8 ~ 8:2 랜덤 · 경찰 50마리 분량 · 6그룹으로 나눔 (그룹마다 분량이 비슷하게 — 무거운 것부터 가벼운 그룹에)
    const hs = (2 + Math.floor(Math.random() * 7)) / 10, L = [];
    for (const [P, bud] of [[CH_LIM_PH, CH_LIM_BUD * hs], [CH_LIM_PM, CH_LIM_BUD * (1 - hs)]]) { let s = 0; while (s < bud - 0.5) { const k = chLimPick(P); L.push(k); s += CH_LIM_U[k]; } }
    L.sort((a, b) => CH_LIM_U[b] - CH_LIM_U[a] || Math.random() - 0.5);
    const G = Array.from({ length: CH_LIM_GRP }, () => ({ u: [], s: 0 }));
    for (const k of L) { const m = Math.min(...G.map((g) => g.s)), c = G.filter((g) => g.s === m), g = c[Math.floor(Math.random() * c.length)]; g.u.push(k); g.s += CH_LIM_U[k]; }
    const C = {}; for (const k of L) C[k] = (C[k] || 0) + 1;
    return { w, n: L.length, g: G.map((g) => g.u.sort(() => Math.random() - 0.5)), C, hs };
  }
''' + KEEP + r'''  function chLimSpawn(w, rw) {   // 웨이브 w 부르기 — 6그룹이 5초마다 나온다 · 보상은 부르는 순간 획득 (실제로는 그 웨이브를 다 잡아야 들어온다)
    const P = chLim.nx && chLim.nx.w === w ? chLim.nx : chLimMake(w); chLim.nx = null;
    const K = CH_SK0 * (1 + (w - 1) * 0.01 / 1.02); CH_SK = K;   // 웨이브마다 +1 (1스테이지 쉬움 = 102 기준 점수)
    P.g.forEach((u, i) => { if (u.length) chLim.q.push({ at: chLim.T + i * CH_LIM_GAP, w, u, K }); });
    chLim.lock[w] = rw; chLim.n0[w] = P.n; chLim.left[w] = P.n; chLim.w = w; chLim.t = 0; chLim.cd = -1; chLim.got += rw;
    chLimBanner('웨이브 ' + w); chLimGot(rw); chLimQ();
  }
  function chLimGroup(e) {   // 한 그룹 — 가장자리 한쪽 (가끔 두 쪽)에서 나와 나에게로 (차 없이)
    const sk = CH_SK; CH_SK = e.K;
    const two = Math.random() < 0.3, a0 = Math.random() * Math.PI * 2, a1 = a0 + rand(1.6, 4.7);
    e.u.forEach((t, i) => { const a = (two && i % 2 ? a1 : a0) + rand(-0.3, 0.3); let x = 0, z = 0;
      for (let j = 0; j < 14; j++) { const r = CH_LIM_R - 1.2 - Math.random() * 3.5, b = a + rand(-0.12, 0.12); x = Math.cos(b) * r; z = Math.sin(b) * r; if (t === 'drone' || freeSpot(x, z, null)) break; }
      if (t === 'drone') { const d = chDroneAdd(x, z); d.limW = e.w; return; }
      const c = addCitizen(x, z, square(x, z), t === 'red' ? 'attacker' : t === 'sg' ? 'police' : t); if (t === 'red') chVig(c); else if (t === 'sg') chMakeSg(c);
      c.met = true; c.sleep = false; c.mopHunt = true; c.noMaster = true; c.master = null; c.limW = e.w; c.limK = e.K; });
    CH_SK = sk;
  }
  function chLimQ() { for (let i = 0; i < chLim.q.length; i++) { const e = chLim.q[i]; if (e.at > chLim.T + 1e-6) continue; chLim.q.splice(i--, 1); chLimGroup(e); } }
  const chLimAlive = (w) => { let n = 0; for (const b of bodies) if (b.limW === w && b.kind === 'citizen' && b.hp > 0 && !isZombie(b)) n++; for (const d of chDrones) if (d.limW === w && !d.dead) n++; for (const e of chLim.q) if (e.w === w) n += e.u.length; return n; };   // 아직 안 나온 그룹도 남은 수
  function chLimTick(dt) {
    if (!chLim || chRunOver || !me || me.mode === 'dead') return;
    chLim.T += dt; chLim.t += dt; chLimQ();
    if ((chLim.ck -= dt) <= 0) { chLim.ck = 0.2; for (const w of Object.keys(chLim.lock).map(Number)) { const a = chLimAlive(w); chLim.left[w] = a; if (a === 0) chLimPay(w); } }
    const w = chLim.w, half = (chLim.left[w] ?? 0) <= chLim.n0[w] / 2;
    if (chLim.cd < 0 && (chLim.t >= CH_LIM_WAIT || half)) { chLim.cd = CH_LIM_WAIT; chLim.nx = chLimMake(w + 1); }   // 15초가 지났거나 절반을 잡았다 → 버튼 · 15초 뒤엔 저절로 (최저 보상)
    if (chLim.cd >= 0 && (chLim.cd -= dt) <= 0) { chLim.cd = 0; chLimSpawn(w + 1, chLimMin()); }
    chLimHud();
  }
  function chLimCall() {   // 버튼 — 지금 보이는 보상으로 바로 부른다
    if (!chLim || chLim.cd < 0 || chRunOver || paused || !me || me.mode === 'dead') return;
    const r = chLimB.querySelector('.rw'); chLim.src = r ? r.getBoundingClientRect() : null; chLimSpawn(chLim.w + 1, chLimShow());
  }
  function chLimPay(w) {   // 그 웨이브를 다 잡았다 — 획득해 둔 보상이 실제로 들어온다
    const r = chLim.lock[w]; delete chLim.lock[w]; chLim.done.add(w); while (chLim.done.has(chLim.clr + 1)) chLim.clr++;
    const LS = CH_SV.lim; CH_SV.gem = (CH_SV.gem || 0) + r; chLim.paid += r; if (chLim.clr > (LS.best || 0)) LS.best = chLim.clr; chSave();
    chLimFx(`<span style="font:900 24px system-ui;color:#7fe3ff">웨이브 ${w} 돌파</span>`, '36%', -30, '#7fe3ff');
  }
  function chLimGot(n) {   // 획득 — 보석이 하나씩 왼쪽 위 보석 칸으로 날아가 박힌다 (박힐 때마다 +1 · 터짐)
    const sr = stage.getBoundingClientRect(), R = chLim.src; chLim.src = null;
    const sx = R ? R.left - sr.left + R.width / 2 : sr.width / 2, sy = R ? R.top - sr.top + R.height / 2 : sr.height * 0.6;
    if (R) { const fl = document.createElement('div'); fl.style.cssText = `position:absolute;left:${sx - 40}px;top:${sy - 40}px;width:80px;height:80px;border-radius:50%;z-index:29;pointer-events:none;background:radial-gradient(circle,rgba(160,240,255,.95),rgba(80,200,255,.35) 45%,rgba(80,200,255,0) 70%)`; stage.appendChild(fl);
      if (fl.animate) fl.animate([{ transform: 'scale(.3)', opacity: 1 }, { transform: 'scale(1.8)', opacity: 0 }], { duration: 450, easing: 'ease-out', fill: 'forwards' }); setTimeout(() => fl.remove(), 500); }
    for (let i = 0; i < n; i++) setTimeout(() => {
      if (!chLimG) return; const f = document.createElement('div'); f.innerHTML = CH_GEM_I(30); f.style.cssText = `position:absolute;left:${sx - 15}px;top:${sy - 15}px;z-index:30;pointer-events:none;display:flex;filter:drop-shadow(0 0 8px #7fe3ff) drop-shadow(0 0 3px #fff)`; stage.appendChild(f);
      const done = () => { f.remove(); chLim.disp++; chLimGHud(); const ic = chLimG.firstElementChild, b = ic.getBoundingClientRect(), cx = b.left - sr.left + b.width / 2, cy = b.top - sr.top + b.height / 2;
        if (chLimG.animate) chLimG.animate([{ transform: 'scale(1.45)' }, { transform: 'scale(1)' }], { duration: 260, easing: 'ease-out' });
        const ring = document.createElement('div'); ring.style.cssText = `position:absolute;left:${cx - 16}px;top:${cy - 16}px;width:32px;height:32px;border-radius:50%;border:3px solid #bff3ff;box-sizing:border-box;z-index:31;pointer-events:none;box-shadow:0 0 12px #7fe3ff`; stage.appendChild(ring);
        if (ring.animate) ring.animate([{ transform: 'scale(.4)', opacity: 1 }, { transform: 'scale(1.9)', opacity: 0 }], { duration: 380, easing: 'ease-out', fill: 'forwards' }); setTimeout(() => ring.remove(), 420);
        for (let k = 0; k < 12; k++) { const q = document.createElement('div'), a = k / 12 * 6.283, d = 16 + Math.random() * 16; q.style.cssText = `position:absolute;left:${cx - 3}px;top:${cy - 3}px;width:6px;height:6px;border-radius:50%;z-index:31;pointer-events:none;background:${k % 2 ? '#7fe3ff' : '#fff'};box-shadow:0 0 6px #7fe3ff`; stage.appendChild(q);
          if (!q.animate) { q.remove(); continue; } const an = q.animate([{ transform: 'translate(0,0) scale(1)', opacity: 1 }, { transform: `translate(${Math.cos(a) * d}px,${Math.sin(a) * d}px) scale(.3)`, opacity: 0 }], { duration: 440, easing: 'ease-out' }); an.onfinish = () => q.remove(); } };
      const ic = chLimG.firstElementChild, b = ic.getBoundingClientRect(), dx = b.left - sr.left + b.width / 2 - sx, dy = b.top - sr.top + b.height / 2 - sy, sd = (i % 2 ? 1 : -1) * (30 + 12 * i);
      if (!f.animate) { done(); return; }
      const an = f.animate([{ transform: 'translate(0,0) scale(.5)', opacity: 0.4 }, { transform: `translate(${sd}px,-46px) scale(1.5)`, opacity: 1, offset: 0.22 }, { transform: `translate(${dx * 0.45 + sd * 0.6}px,${dy * 0.45 - 70}px) scale(1.25)`, offset: 0.55 }, { transform: `translate(${dx}px,${dy}px) scale(.55)` }], { duration: 780, easing: 'cubic-bezier(.45,0,.55,1)', fill: 'forwards' }); an.onfinish = done;
    }, i * 110);
  }
  function chLimFx(html, top, dy, col) {
    const e = document.createElement('div'); e.innerHTML = html; e.style.cssText = `position:absolute;left:50%;top:${top};z-index:8;pointer-events:none;display:flex;align-items:center;gap:5px;font:900 26px system-ui,sans-serif;color:${col};text-shadow:0 2px 6px rgba(0,0,0,.95);transform:translate(-50%,-50%);white-space:nowrap`; stage.appendChild(e);
    if (e.animate) e.animate([{ transform: 'translate(-50%,-50%) scale(.4)', opacity: 0 }, { transform: 'translate(-50%,-50%) scale(1.25)', opacity: 1, offset: 0.18 }, { transform: 'translate(-50%,-50%) scale(1)', opacity: 1, offset: 0.55 }, { transform: `translate(-50%,calc(-50% + ${dy}px)) scale(.7)`, opacity: 0 }], { duration: 1300, easing: 'ease-out', fill: 'forwards' });
    setTimeout(() => e.remove(), 1400);
  }
  function chLimBanner(t) { chLimFx(`<span style="font:900 34px system-ui;color:#ffd34d">${t}</span>`, '27%', -20, '#ffd34d'); }
  const chLimIco = (t, s = 16) => {   // 출동 목록 아이콘 — 판 안 모습 그대로 (색 · 모양)
    const W = (b) => `<svg viewBox="0 0 20 20" width="${s}" height="${s}" style="flex:none">${b}</svg>`;
    if (t === 'police') return W('<circle cx="10" cy="10" r="8" fill="#8e24aa" stroke="#1b0b22" stroke-width="1.6"/>');
    if (t === 'soldier') return W('<circle cx="10" cy="10" r="8" fill="#a17333" stroke="#241606" stroke-width="1.6"/>');
    if (t === 'sniper') return W('<circle cx="10" cy="10" r="8" fill="#885e2a" stroke="#e0242a" stroke-width="2.4"/>');
    if (t === 'red') return W('<circle cx="10" cy="10" r="8" fill="#c62828" stroke="#2a0808" stroke-width="1.6"/><path d="M14 3.5 17.5 1.5" stroke="#8a5a30" stroke-width="2.6" stroke-linecap="round"/>');
    if (t === 'sg') return W('<path d="M6.7 2h6.6L18 6.7v6.6L13.3 18H6.7L2 13.3V6.7z" fill="#8a2aa8" stroke="#1b0b22" stroke-width="1.5"/>');
    if (t === 'robot') return W('<rect x="2.2" y="3" width="15.6" height="14" rx="3" fill="#785c31" stroke="#442e10" stroke-width="1.8"/><circle cx="10" cy="10" r="2.2" fill="#4f5862"/>');
    return W('<circle cx="10" cy="10" r="4.2" fill="#7fe3ff" stroke="#0e3340" stroke-width="1.4"/><g fill="#cfeff7" stroke="#0e3340" stroke-width="1"><circle cx="4" cy="4" r="2.6"/><circle cx="16" cy="4" r="2.6"/><circle cx="4" cy="16" r="2.6"/><circle cx="16" cy="16" r="2.6"/></g>');   // 드론
  };
  function chLimGHud() { if (chLimG) chLimG.lastChild.textContent = chLim.disp; }
  function chLimHudInit() {
    if (!document.getElementById('limCss')) { const st = document.createElement('style'); st.id = 'limCss'; st.textContent = '#stars,#chmis,#lvbox,#gene{display:none!important}'; document.head.appendChild(st); }   // 경보 · 미션 · 레벨 · 유전자는 이 모드에 없다
    if (!chLimH) { chLimH = document.createElement('div'); chLimH.style.cssText = 'position:absolute;left:50%;top:calc(12px + env(safe-area-inset-top, 0px));transform:translateX(-50%);z-index:5;pointer-events:none;text-align:center;color:#fff;font:900 24px/1.1 system-ui,sans-serif;text-shadow:0 2px 6px rgba(0,0,0,.9);white-space:nowrap'; stage.appendChild(chLimH); }
    if (!chLimG) { chLimG = document.createElement('div'); chLimG.style.cssText = 'position:absolute;left:max(14px, env(safe-area-inset-left, 0px));top:calc(30px + env(safe-area-inset-top, 0px));z-index:5;pointer-events:none;display:flex;align-items:center;gap:5px;padding:4px 10px 4px 6px;border-radius:14px;background:rgba(0,0,0,.45);font:900 17px/1 system-ui,sans-serif;color:#fff;text-shadow:0 1px 3px rgba(0,0,0,.85);transform-origin:20% 50%';   // 내 보석 (실제 가진 것 + 이번 판에 획득한 것)
      chLimG.innerHTML = `<span style="display:flex">${CH_GEM_I(20)}</span><span>0</span>`; stage.appendChild(chLimG); }
    chLimGHud();
    if (!chLimB) { chLimB = document.createElement('div'); chLimB.style.cssText = 'position:absolute;left:50%;bottom:calc(256px + env(safe-area-inset-bottom, 0px));transform:translateX(-50%);z-index:6;display:none;pointer-events:auto;touch-action:manipulation';   // 조작 버튼(조이스틱 둘레 무기 칸) 바로 위
      chLimB.addEventListener('pointerdown', (e) => { e.stopPropagation(); if (!e.target.closest('button')) return; e.preventDefault(); chLimCall(); }); stage.appendChild(chLimB); }
    chLimH._h = chLimB._k = '';
  }
  function chLimHud() {
    if (!chLimH) return;
    const h = `웨이브 ${chLim.w}<div style="font:800 12px system-ui;margin-top:4px;color:#c9d3e0">최고 ${CH_SV.lim.best}</div>`;
    if (h !== chLimH._h) { chLimH._h = h; chLimH.innerHTML = h; }
    const on = chLim.cd >= 0 && chLim.nx; chLimB.style.display = on ? 'block' : 'none'; if (!on) return;
    const n = chLimShow(), sec = Math.max(1, Math.ceil(chLim.cd - 1e-6)), key = chLim.w + ':' + n + ':' + sec; if (key === chLimB._k) return; chLimB._k = key;
    const C = CH_LIM_ORD.filter((t) => chLim.nx.C[t]).map((t) => `<span style="display:inline-flex;align-items:center;gap:2px">${chLimIco(t, 17)}<b style="font:900 14px system-ui">×${chLim.nx.C[t]}</b></span>`).join('');
    chLimB.innerHTML = `<button style="display:flex;align-items:stretch;gap:0;padding:0;border:0;border-radius:16px;overflow:hidden;background:linear-gradient(#ffb547,#f07b12);box-shadow:0 4px 0 #8a4205,0 6px 14px rgba(0,0,0,.5);color:#2b1400;touch-action:manipulation;max-width:calc(100vw - 40px)">` +
      `<span style="display:flex;flex-direction:column;align-items:center;justify-content:center;gap:5px;padding:8px 12px"><span style="display:flex;flex-wrap:wrap;justify-content:center;gap:3px 9px">${C}</span><span style="font:900 15px/1 system-ui;color:#3a1a00">${sec}초</span></span>` +
      `<span class="rw" style="display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;padding:8px 12px;background:rgba(0,0,0,.28);color:#fff">${CH_GEM_I(24)}<b style="font:900 19px/1 system-ui">${n}</b></span></button>`;
  }
  function chLimEnd() {   // 내가 죽으면 끝 — 기록은 웨이브를 깰 때마다 이미 저장돼 있다 · 못 깬 웨이브의 획득 보석은 여기서 빠진다
    if (chRunOver) return; chRunOver = true; chSave(); if (chLimB) chLimB.style.display = 'none';
    const lost = chLim.got - chLim.paid;
    const o = document.createElement('div'); o.style.cssText = 'position:fixed;inset:0;z-index:3000;background:rgba(0,0,0,.78);display:flex;align-items:center;justify-content:center;font-family:system-ui,sans-serif';
    const B = (a, t, bg, sh) => `<button data-a="${a}" style="display:block;width:100%;margin-top:10px;padding:14px 0;border:0;border-radius:15px;background:${bg};box-shadow:0 4px 0 ${sh};font:900 18px system-ui;color:#fff">${t}</button>`;
    const row = (a, b, c = '#e8ecf2') => `<div style="display:flex;justify-content:space-between;align-items:center;padding:5px 4px;color:${c}"><span>${a}</span><span style="display:flex;align-items:center;gap:4px">${b}</span></div>`;
    o.innerHTML = `<div style="width:min(320px,86vw);padding:22px 18px 18px;border-radius:20px;background:#151b25;color:#e8ecf2;text-align:center;font:800 15px system-ui"><div style="font:900 24px system-ui;margin-bottom:14px">한계 도전 종료</div>` +
      `<div style="margin-bottom:6px">깬 웨이브 <b style="color:#ffd34d;font-size:22px">${chLim.clr}</b></div><div style="margin-bottom:12px;color:#c9d3e0">최고 기록 ${CH_SV.lim.best}</div>` +
      `<div style="padding:6px 8px;border-radius:12px;background:#0f141c;text-align:left">` + row('획득', `${CH_GEM_I(18)}<b>${chLim.got}</b>`) + (lost > 0 ? row('못 깬 웨이브', `<b style="color:#ff6b6b">−${lost}</b>`, '#ff9a9a') : '') +
      `<div style="border-top:1px solid #2a3140;margin:4px 0"></div>` + row('받은 보석', `${CH_GEM_I(20)}<b class="pd" style="font-size:20px;color:#7fe3ff">${chLim.got}</b>`) + `</div>` + B('again', '다시 도전', 'linear-gradient(#ff6b6b,#c62828)', '#6d1010') + B('out', '나가기', '#3a4250', '#20262f') + `</div>`;
    o.addEventListener('click', (e) => { const b = e.target.closest('button'); if (!b) return; try { window.name = b.dataset.a === 'again' ? 'rd-lim' : ''; } catch (er) {} location.reload(); });
    document.body.appendChild(o);
    if (lost > 0) { const pd = o.querySelector('.pd'); let v = chLim.got; setTimeout(() => { const id = setInterval(() => { v--; pd.textContent = v; if (pd.animate) pd.animate([{ transform: 'scale(1.3)' }, { transform: 'scale(1)' }], { duration: 120 }); if (v <= chLim.paid) clearInterval(id); }, Math.max(40, Math.min(160, 1200 / lost))); }, 700); }   // 획득에서 못 깬 만큼 깎여 내려간다
    else o.querySelector('.pd').textContent = chLim.paid;
  }
'''
rep(OLD, NEW)
rep("if (CHAPTER && !CH_TUT && !CH_ET && !CH_LIM) chDroneTick(dt);", "if (CHAPTER && !CH_TUT && !CH_ET) chDroneTick(dt);   /* c1322: 한계 도전도 드론이 움직인다 (저절로 출동은 안 함) */")
rep("if (!chDroneOn && deaths >=", "if (!chDroneOn && !CH_LIM && deaths >=")
import pathlib
pathlib.Path('c1322_patch.py').write_text('C1322_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
