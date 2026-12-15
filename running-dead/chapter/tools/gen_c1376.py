import pathlib
s = pathlib.Path('c1375.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
# ── c1376: 한계 도전 2 (웨이브 속도 ×1 · ×2 · ×3 · 보상 = 그 웨이브가 살아 있는 동안의 평균 속도) — 기존 한계 도전은 그대로 ──
rep(r'''CH_LIM = !!window.__lim;   /* c1320: 한계 도전 */''',
    r'''CH_LIM = !!window.__lim || !!window.__lim2, CH_LIM2 = !!window.__lim2 /* c1376: 한계 도전 2 — 웨이브 속도 방식 (세팅 · 기록 · 난이도는 한계 도전과 같이 쓴다) */;   /* c1320: 한계 도전 */''')
# 바깥 화면 — 버튼 하나 더 (보라) · 줄이 넘치지 않게 폭을 나눈다
rep(r'''<button class="lim" data-lim="1">한계<br>도전</button></div>`;''',
    r'''<button class="lim" data-lim="1">한계<br>도전</button><button class="lim l2" data-lim="2">한계<br>도전 2</button></div>`;   /* c1376 */''')
rep(r'''#outg .gor .lim{flex:0 0 19%;''', r'''#outg .gor .lim{flex:0 0 14.5%;''')
rep(r'''font:900 14px/1.15 system-ui}#outg .lmo{position:fixed''',
    r'''font:900 14px/1.15 system-ui}#outg .gor .lim.l2{background:linear-gradient(#b684ff,#6a35c9);box-shadow:0 4px 0 #3a1a78,0 8px 18px rgba(0,0,0,.55)}#outg .gor .go:not(:disabled){white-space:nowrap}@media (max-width:379px){#outg .gor .go:not(:disabled){font-size:17px}#outg .gor .go .gc{margin-left:4px;font-size:13px}#outg .gor .lim{font-size:13px}}#outg .lmo{position:fixed''')
rep(r'''#outg .gor .sw{flex:0 0 31%;''', r'''#outg .gor .sw{flex:0 0 26%;''')
rep(r'''left:calc(31% - 20px)''', r'''left:calc(26% - 20px)''')
rep(r'''const limOpen = () => {''', r'''const limOpen = (lm2 /* c1376: 한계 도전 2로 시작 */) => {''')
rep(r'''<div class="t">한계 도전 세팅</div>''', r'''<div class="t">한계 도전${lm2 ? ' 2' : ''} 세팅</div>''')
rep(r'''CH_LIM = true; chSave(); infoEnd(); ov.remove(); go(1, 'e'); }''', r'''CH_LIM = true; CH_LIM2 = !!lm2; chSave(); infoEnd(); ov.remove(); go(1, 'e'); }''')
rep(r'''if (b && b.dataset.lim) { limOpen(); return; }''', r'''if (b && b.dataset.lim) { limOpen(b.dataset.lim === '2'); return; }''')
rep(r'''(CH_LIM ? '<div class="gl"><div class="k">한계 도전</div><div class="v">웨이브 ' ''', r'''(CH_LIM ? '<div class="gl"><div class="k">한계 도전' + (CH_LIM2 ? ' 2' : '') + '</div><div class="v">웨이브 ' ''')
rep(r'''if (nm === 'rd-lim') { CH_LIM = true; CH_STG = 1; CH_DIF = 'e'; res('m'); return; }''',
    r'''if (nm === 'rd-lim' || nm === 'rd-lim2') { CH_LIM = true; CH_LIM2 = nm === 'rd-lim2'; CH_STG = 1; CH_DIF = 'e'; res('m'); return; }''')
# 판 안 — 상태 · 소환 · 틱 · 지급
rep(r'''q: [], nx: null, src: null };''', r'''q: [], nx: null, src: null, sp: 1 /* c1376: 웨이브 속도 (한계 도전 2 · 판마다 ×1부터) */, av: {} /* c1376: 웨이브마다 { t: 산 시간, a: 속도 적립 } */ };''')
rep(r'''if (v) v.textContent = '한계 도전';''', r'''if (v) v.textContent = '한계 도전' + (CH_LIM2 ? ' 2' : '');''')
rep(r'''chLim.gap = 2 /* c1359''', r'''chLim.gap = CH_LIM2 ? 0 : 2 /* c1359''')
rep(r'''    chLimWaveFx(w); chLimGot(rw); chLimQ();''', r'''    chLimWaveFx(w); if (CH_LIM2) chLim.av[w] = { t: 0, a: 0 }; /* c1376: 보상은 최소에서 시작 — 다 잡을 때 들어온다 */ else chLimGot(rw); chLimQ();''')
rep(r'''    if ((chLim.ck -= dt) <= 0) { chLim.ck = 0.2; for (const w of Object.keys(chLim.lock).map(Number)) {''',
    r'''    if (CH_LIM2) { const f = (chLim.sp - 1) / 2; for (const w in chLim.lock) { const a = chLim.av[w]; if (a) { a.t += dt; a.a += dt * f; } } }   /* c1376: 살아 있는 웨이브마다 지금 속도를 적립 */
    if ((chLim.ck -= dt) <= 0) { chLim.ck = 0.2; for (const w of Object.keys(chLim.lock).map(Number)) {''')
rep(r'''if (chLim.gap > 0) chLim.gap -= dt; else if (chLim.cd >= 0 && !chLimFull() && (chLim.cd -= dt) <= 0) { chLim.cd = 0; chLimSpawn(w + 1, chLimRw(true)); }''',
    r'''if (CH_LIM2) { if (chLim.cd >= 0 && !chLimFull() && (chLim.cd -= dt * chLim.sp) <= 0) { const ov = chLim.cd; chLimSpawn(w + 1, chLimRw(true)); chLim.cd += ov; } }   /* c1376: 20초 타이머가 속도만큼 빨리 흐른다 (누르는 버튼 · 2초 텀 없음) */ else
    if (chLim.gap > 0) chLim.gap -= dt; else if (chLim.cd >= 0 && !chLimFull() && (chLim.cd -= dt) <= 0) { chLim.cd = 0; chLimSpawn(w + 1, chLimRw(true)); }''')
rep(r'''const r = chLim.lock[w]; delete chLim.lock[w]; chLim.done.add(w);''',
    r'''const r = chLim.lock[w]; if (CH_LIM2) { r.n = chLim2N(w); const e = chLimB && chLimB.querySelector('[data-w="' + w + '"]'); chLim.src = e && e.offsetParent ? e.getBoundingClientRect() : null; delete chLim.av[w]; }   /* c1376: 다 잡는 순간의 값 */ delete chLim.lock[w]; chLim.done.add(w);''')
rep(r'''LS.best = chLim.clr; chSave();''', r'''LS.best = chLim.clr; chSave(); if (CH_LIM2) chLimGot(r);   /* c1376: 그 웨이브의 보상 칸에서 날아가 박힌다 */''')
rep(r'''for (const w in chLim.lock) { const r = chLim.lock[w], k = chLimKey(r); D[k] = (D[k] || 0) - r.n; }''',
    r'''if (!CH_LIM2 /* c1376: 한계 도전 2는 미리 받은 게 없다 */) for (const w in chLim.lock) { const r = chLim.lock[w], k = chLimKey(r); D[k] = (D[k] || 0) - r.n; }''')
# HUD
rep(r'''if (!e.target.closest('button')) return; e.preventDefault(); chLimCall(); });''',
    r'''const b = e.target.closest('button'); if (!b) return; e.preventDefault(); if (CH_LIM2) chLim2Set(chLim.sp % 3 + 1); /* c1376: 버튼 하나 — 누를 때마다 ×1 → ×2 → ×3 → ×1 */ else chLimCall(); });''')
rep(r'''    const on = chLim.cd >= 0 && chLim.nx && !(chLim.gap > 0);''',
    r'''    if (CH_LIM2) { chLim2Hud(); return; }   /* c1376 */
    const on = chLim.cd >= 0 && chLim.nx && !(chLim.gap > 0);''')
rep(r'''${chLim.to ? '시간 초과' : '한계 도전 종료'}''', r'''${chLim.to ? '시간 초과' : '한계 도전' + (CH_LIM2 ? ' 2' : '') + ' 종료'}''')
rep(r'''window.name = b.dataset.a === 'again' ? 'rd-lim' : '';''', r'''window.name = b.dataset.a === 'again' ? (CH_LIM2 ? 'rd-lim2' : 'rd-lim') : '';''')
rep(r'''  function chLimEnd() {''',
    r'''  // ── c1376: 한계 도전 2 — [다음 웨이브] 대신 속도 버튼 하나 (누를 때마다 ×1 → ×2 → ×3 → ×1 · 20초 타이머가 그만큼 빨리 흐른다) · 보상 = 그 웨이브가 살아 있는 동안의 평균 속도 (최소 ~ 최대) · 다 잡는 순간의 값이 들어온다 ──
  const CH_LIM_ST = CH_LIM_WAIT / 3;   // 6.7초 = ×3에서 다음 웨이브가 오는 시간 — 이보다 짧게 산 웨이브는 모자란 시간을 ×1로 친다 (그래서 처음 값은 최소)
  const chLim2X = (w) => { const a = chLim.av[w]; return a ? Math.max(0, Math.min(1, a.a / Math.max(a.t, CH_LIM_ST))) : 0; };   // 0 (계속 ×1) ~ 1 (계속 ×3)
  const chLim2N = (w) => { const r = chLim.lock[w], F = CH_LIM_RW[r.k], M = chLimRwMin(r.k); return Math.round(M + (F - M) * chLim2X(w)); };
  function chLim2Set(s) { if (!chLim || !(s >= 1 && s <= 3) || chRunOver || paused || !me || me.mode === 'dead') return; chLim.sp = s; chLim2Hud(); }
  function chLim2Hud() {
    const B = chLimB; if (!B) return; const on = chLim.cd >= 0; B.style.display = on ? 'block' : 'none'; if (!on) return;
    if (!B.firstChild) B.innerHTML = '<div class="rs" style="position:absolute;right:0;bottom:100%;margin-bottom:8px;display:flex;flex-direction:column-reverse;align-items:flex-end;gap:2px;pointer-events:none"></div><div class="ct"></div>';   // 보상 칸은 위로 쌓인다 (오래된 웨이브가 아래)
    const RS = B.firstChild, CT = B.lastChild, full = chLimFull(), ck = chLim.sp + ':' + full, ps = Math.floor(chLim.T);
    if (ck !== B._k) { const first = !B._k; B._k = ck; B._ps = -1; const n = chLim.sp;   // 버튼 하나 — 안에 ×N만 · 위 글자 '속도/보상'
      CT.innerHTML = `<div style="display:flex;justify-content:center;margin-bottom:4px;font:900 10.5px/1 system-ui;color:#fff;text-shadow:0 1px 3px rgba(0,0,0,.95);white-space:nowrap">속도/보상</div><button aria-label="속도/보상 ×${n}" style="margin:0 auto;width:51px;height:51px;padding:0;border:0;border-radius:50%;display:flex;align-items:center;justify-content:center;background:${full ? 'radial-gradient(circle at 50% 35%,#c9c9c9,#7d7d7d 70%)' : 'radial-gradient(circle at 50% 35%,#ffc56b,#f07b12 70%)'};box-shadow:0 2px 0 #8a4205,0 4px 10px rgba(0,0,0,.5),inset 0 0 0 2px rgba(255,255,255,.35);touch-action:manipulation"><span class="mx" style="display:inline-block;font:900 21px/1 system-ui;color:#3a1a00">×${n}</span></button>`;
      if (!first) { const b = CT.querySelector('button'), m = CT.querySelector('.mx'); if (b.animate) { b.animate([{ transform: 'scale(.86)' }, { transform: 'scale(1)' }], { duration: 170, easing: 'ease-out' }); m.animate([{ transform: 'scale(1.5)' }, { transform: 'scale(1)' }], { duration: 240, easing: 'ease-out' }); } } }
    if (B._ps !== ps) { B._ps = ps; const sr = stage.getBoundingClientRect(), jr = joy.getBoundingClientRect(), BW = 58, BH = 66; let y = (jr.height ? jr.top : sr.bottom - 180) - sr.top - 88 - BH / 2; const x0 = sr.width - 16 - BW;   // 기존 [다음 웨이브] 버튼과 똑같은 자리 (오른쪽 끝 · 가운데가 조이스틱 윗줄보다 88px 위)
      const R = []; for (const it of items) if (it.el && it.el.offsetParent) { for (const e of [it.el, ...it.el.querySelectorAll('*')]) { const r = e.getBoundingClientRect(); if (r.width) R.push([r.left - sr.left, r.top - sr.top, r.right - sr.left, r.bottom - sr.top]); } }
      for (let g = 0; g < 20; g++) { const h = R.find((r) => r[2] > x0 - 2 && r[0] < x0 + BW + 2 && r[3] > y - 2 && r[1] < y + BH + 2); if (!h) break; y = h[1] - BH - 6; }
      B.style.top = Math.round(y) + 'px'; B._y = y; }
    const ws = Object.keys(chLim.lock).map(Number).filter((w) => chLim.av[w]).sort((a, b) => a - b), f = (chLim.sp - 1) / 2;
    for (const e of [...RS.children]) if (!ws.includes(+e.dataset.w)) e.remove();
    { const need = ws.length * 19 - 2, av = (B._y || 0) - 8 - 50, k = need > av && av > 0 ? Math.max(0.5, av / need).toFixed(3) : ''; if (RS._s !== k) { RS._s = k; RS.style.transformOrigin = '100% 100%'; RS.style.transform = k ? 'scale(' + k + ')' : ''; } }   // 칸이 많아 화면 위로 넘치면 통째로 줄인다
    for (const w of ws) { let e = RS.querySelector('[data-w="' + w + '"]');
      if (!e) { e = document.createElement('div'); e.dataset.w = w; e.style.cssText = 'position:relative;display:flex;align-items:center;gap:2px;width:45px;height:17px;padding:0 4px 4px 3.5px;box-sizing:border-box;border-radius:6px;background:rgba(0,0,0,.58);font:900 9px/1 system-ui;color:#fff;text-shadow:0 1px 2px rgba(0,0,0,.8)';   /* 칸 크기 30% 줄임 (64 × 24 → 45 × 17) */
        e.innerHTML = `<span class="ar" style="display:flex;width:6px;margin-right:auto"></span><span style="display:flex">${chLimKI(chLimKey(chLim.lock[w]), 10)}</span><b class="n" style="display:inline-block;min-width:12px;text-align:right"></b><i style="position:absolute;left:3.5px;right:3.5px;bottom:2px;height:2px;border-radius:1px;background:rgba(255,255,255,.22);overflow:hidden"><i class="g" style="display:block;height:100%;width:0;background:#ffd34d"></i></i>`;   // 화살표 · 아이콘 · 지금 받을 수 · 게이지 (최소 ~ 최대)
        RS.appendChild(e); if (e.animate) e.animate([{ transform: 'scale(.5)', opacity: 0 }, { transform: 'scale(1)', opacity: 1 }], { duration: 220, easing: 'ease-out' }); }
      const a = chLim.av[w], x = chLim2X(w), n = chLim2N(w), d = a.t < CH_LIM_ST ? (f > 0 && x < 1 ? 1 : 0) : f > x + 0.004 ? 1 : f < x - 0.004 ? -1 : 0, pw = (x * 100).toFixed(1) + '%';   // 오르는 중 · 내리는 중 · 그대로
      if (e._w !== pw) { e._w = pw; e.querySelector('.g').style.width = pw; }
      if (e._d !== d) { e._d = d; const c = d > 0 ? '#6fe36f' : d < 0 ? '#ff6b5a' : '#ffd34d', ar = e.querySelector('.ar'); e.querySelector('.g').style.background = c; ar.style.color = c; ar.innerHTML = d ? `<svg viewBox="0 0 8 7" width="6" height="5"><path d="${d > 0 ? 'M4 0L8 7H0z' : 'M0 0H8L4 7z'}" fill="currentColor"/></svg>` : ''; }
      if (e._n !== n) { const nb = e.querySelector('.n'), o = e._n; e._n = n; nb.textContent = n; if (o !== undefined && nb.animate && chLim.T - (e._pt || -9) > 0.3) { e._pt = chLim.T; nb.animate([{ transform: 'scale(1.6)', color: n > o ? '#6fe36f' : '#ff6b5a' }, { transform: 'scale(1)', color: '#fff' }], { duration: 300, easing: 'ease-out' }); } } }   // 숫자가 바뀌면 톡 튄다 (빨리 바뀔 땐 0.3초에 한 번)
  }
  function chLimEnd() {''')
import pathlib; pathlib.Path('c1376_patch.py').write_text('C1376_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
