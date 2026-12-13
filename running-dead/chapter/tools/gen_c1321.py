import pathlib
s = pathlib.Path('c1320.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
# ── c1321: 한계 도전 — 적 미리보기 · 적 소개 빼기, 세팅 창 돋보기 (판 안 돋보기 창 그대로 + 동료 수치) ──
rep("function chSave() { try {", "function chSave() { if (window.__rdInfo) return;   /* c1321: 세팅 창 돋보기용 숨은 판은 저장 안 함 */ try {")
rep("    if (!CH_SV.tut || nm === 'rd-run:t') { res('t'); return; }", "    if (nm === 'rd-liminfo') { window.__rdInfo = true; CH_LIM = true; CH_STG = 1; CH_DIF = 'e'; res('m'); return; }   /* c1321: 세팅 창 돋보기 — 숨은 판에서 판 안 돋보기 창을 만들어 보낸다 */\n    if (!CH_SV.tut || nm === 'rd-run:t') { res('t'); return; }")
rep("const v = document.getElementById('ver'); if (v) v.textContent = '한계 도전';", "const v = document.getElementById('ver'); if (v) v.textContent = '한계 도전';\n    if (window.__rdInfo) chLimInfoPost();   /* c1321 */")
rep("  function chLimRing() {", r'''  function chLimInfoPost() {   // c1321: 무기 · 가방 · 장비 돋보기 창 (판 안과 똑같은 것 — 무기 강화 · 장비 효과까지 지금 상태 그대로) + 동료 · 히드라 · 덩치 수치
    const H = {}, A = {};
    for (const k of [...CH_LIM_W, ...CH_GEAR.map((q) => q[0])]) { if (!ITEM[k] || H[k] !== undefined) continue; const o = ilv[k]; ilv[k] = -1;   // 단계 표시는 세팅 창에서 칠한다
      try { H[k] = chWpInfo(k); } catch (e) { H[k] = ''; } if (o === undefined) delete ilv[k]; else ilv[k] = o; }
    const mk = (t, x) => { try { chExact = true; const c = chPut(x, 20, { x0: x - 1, z0: 19, x1: x + 1, z1: 21 }, '', null); chExact = false; c.sleep = false; makeZombie(c); if (t) mutate(c, t);
      return { hp: Math.round(c.maxHp), rng: t === 'hydra' ? Math.round(c.sense * 0.91 * chHydK(c) * 10) / 10 : 0 }; } catch (e) { chExact = false; return {}; } };
    A.ally = mk(null, -8); A.hyd = mk('hydra', 0); A.arm = mk('armor', 8);
    try { if (parent !== window) parent.postMessage({ rdLimInfo: { H, A } }, '*'); } catch (e) {}
  }
  function chLimRing() {''')
rep("if (CH_RUN || CH_TUT) {   /* c577", "if (CH_LIM) return;   /* c1321: 한계 도전은 적 소개 없음 */ if (CH_RUN || CH_TUT) {   /* c577")
rep("    const C = chLimComp(chLim.w + 1)", "    const C = 0 && chLimComp(chLim.w + 1)   /* c1321: 적 미리보기 뺌 */")
rep('    chLimB.innerHTML = `<div style="display:flex;gap:10px;padding:5px 11px;border-radius:12px;background:rgba(0,0,0,.6);font:900 14px system-ui;color:#fff">${C}</div><button', '    chLimB.innerHTML = `<button')
MG = '<i class="mg"><svg viewBox="0 0 24 24" width="11" height="11"><circle cx="10" cy="10" r="6" fill="none" stroke="#fff" stroke-width="3.2"/><path d="M14.5 14.5 20 20" stroke="#fff" stroke-width="3.6" stroke-linecap="round"/></svg></i>'
rep('<span class="li">${IC(k)}</span><span class="ln">', '<span class="li" data-li="${k}">${IC(k)}' + MG + '</span><span class="ln" data-li="${k}">')
rep("#outg .lmo .li{width:30px;height:30px;flex:none;display:flex;align-items:center;justify-content:center}", "#outg .lmo .li{position:relative;width:30px;height:30px;flex:none;display:flex;align-items:center;justify-content:center;cursor:pointer}#outg .lmo .li .mg{position:absolute;right:-6px;bottom:-6px;width:18px;height:18px;border-radius:50%;background:#2f6fd6;border:2px solid #171d27;display:flex;align-items:center;justify-content:center;box-sizing:border-box}#outg .lmo .ln{cursor:pointer}" +
  "#outg .lmi{position:fixed;inset:0;z-index:70;background:rgba(4,6,10,.94);display:flex;flex-direction:column;align-items:center;padding:calc(16px + env(safe-area-inset-top,0px)) 0 calc(14px + env(safe-area-inset-bottom,0px));color:#fff;font:600 15px/1.5 var(--font)}#outg .lmi .sc{flex:1;min-height:0;width:100%;overflow-y:auto;-webkit-overflow-scrolling:touch;display:flex;flex-direction:column;align-items:center;padding-bottom:8px}#outg .lmi .big{font-size:52px;line-height:1}#outg .lmi .t{margin-top:6px;font:800 21px/1.2 var(--font);color:#fff}#outg .lmi .now{margin-top:8px;padding:4px 12px;border-radius:10px;background:#10302c;color:#4fe0c0;font:900 14px/1.4 var(--font)}#outg .lmi .ds{margin:12px 16px 0;width:calc(100% - 32px)!important;max-width:380px;padding:14px 16px;border-radius:12px;background:#151b25;box-sizing:border-box;word-break:keep-all;text-align:left}#outg .lmi .main{font:800 16px/1.45 var(--font)}#outg .lmi .cl{flex:none;margin-top:10px;width:min(320px,80vw);padding:13px 0;border:0;border-radius:14px;background:#3a4250;color:#fff;font:900 17px var(--font)}#outg .lmi .ld{margin-top:38vh;color:#c9d3e0;font:800 15px var(--font)}")
rep("      o.onclick = (e) => { const b = e.target.closest('button'); if (!b || b.disabled) return;", r'''      /* c1321: 돋보기 — 숨은 판(저장 안 함)에서 판 안 돋보기 창을 받아 온다. 세팅을 바꾸면 조금 있다 다시 받는다 (장비 효과가 수치에 들어가서) */
      let INFO = null, infoIf = null, infoT = 0, lmiEl = null, lmiK = '';
      const loadInfo = () => { clearTimeout(infoT); if (infoIf) infoIf.remove(); const f = document.createElement('iframe'); f.name = 'rd-liminfo'; f.tabIndex = -1; f.setAttribute('aria-hidden', 'true'); f.src = location.href.split('#')[0];
        f.style.cssText = 'position:fixed;left:-9999px;top:0;width:360px;height:640px;opacity:0;pointer-events:none;border:0'; document.body.appendChild(f); infoIf = f; };
      const infoLater = () => { clearTimeout(infoT); infoT = setTimeout(loadInfo, 1200); };
      const onMsg = (e) => { const d = e.data; if (!d || !d.rdLimInfo || !infoIf || e.source !== infoIf.contentWindow) return; INFO = d.rdLimInfo; infoIf.remove(); infoIf = null; infoFill(); };
      window.addEventListener('message', onMsg);
      const infoEnd = () => { clearTimeout(infoT); if (infoIf) infoIf.remove(); infoIf = null; window.removeEventListener('message', onMsg); };
      const UD = { ally: '일반 동료 좀비 5마리를 데리고 시작합니다.', hyd: '토사물을 내뿜는 히드라 변이 좀비를 데리고 시작합니다. 원거리 공격을 하고, 변이는 판 내내 풀리지 않습니다.', arm: '덩치 큰 변이 좀비를 데리고 시작합니다. 체력이 높고 적을 밀어붙이며, 변이는 판 내내 풀리지 않습니다.' };
      const unitInfo = (k, n) => { const A = INFO.A[k] || {}, L = [['체력', A.hp != null ? A.hp + ' (동료 체력 성장 포함)' : '-']]; if (k === 'hyd' && A.rng) L.push(['사거리', A.rng + '칸']); L.push(['세팅 비용', k === 'ally' ? '5마리에 2P' : '1마리에 5P'], ['한도', '없음']);
        return `<div class="big">${IC(k).replace(/width="26" height="26"/, 'width="64" height="64"')}</div><div class="t">${NM(k)}</div><div class="now">지금 세팅 · ${ST(k, n)}</div><div class="ds"><div class="main">${UD[k]}</div><div style="margin-top:10px;padding-top:8px;border-top:1px solid rgba(255,255,255,.15);font:600 14px/1.4 var(--font)">` +
          L.map(([a, b]) => `<div style="display:flex;justify-content:space-between;gap:12px;padding:3px 0"><span style="color:#9aa6b8">${a}</span><b style="color:#fff;font-weight:800;text-align:right">${b}</b></div>`).join('') + `</div></div>`; };
      const infoFill = () => { const m = lmiEl; if (!m) return; const k = lmiK, n = S[k] || 0;
        m.innerHTML = `<div class="sc">${!INFO ? '<div class="ld">불러오는 중…</div>' : isU(k) ? unitInfo(k, n) : INFO.H[k] || '<div class="ld">정보 없음</div>'}</div><button class="cl">닫기</button>`;
        if (!INFO || isU(k)) return; const t = m.querySelector('.t'); if (t) t.insertAdjacentHTML('afterend', `<div class="now">지금 세팅 · ${ST(k, n)}</div>`);
        const w = m.querySelector('.wlv'); if (!w) return; w.style.maxHeight = 'none'; w.style.overflow = 'visible';   // 판 안 강화 단계 — 지금 세팅한 단계를 칠한다 (얻기 = 첫 줄)
        [...w.children].forEach((r, i) => { if (n && i < n - 1) r.style.opacity = '.5'; if (n && i === n - 1) { r.style.background = 'rgba(79,224,192,.16)'; r.style.boxShadow = 'inset 0 0 0 2px #4fe0c0'; if (r.firstElementChild) r.firstElementChild.style.color = '#4fe0c0'; } }); };
      const infoShow = (k) => { const m = document.createElement('div'); m.className = 'lmi'; o.appendChild(m); lmiEl = m; lmiK = k; infoFill();
        m.onclick = (e) => { if (e.target.closest('.cl')) { m.remove(); lmiEl = null; } }; if (!INFO && !infoIf) loadInfo(); };
      loadInfo();
      o.onclick = (e) => { if (e.target.closest('.lmi')) return; const li = e.target.closest('[data-li]'); if (li) { infoShow(li.dataset.li); return; }
        const b = e.target.closest('button'); if (!b || b.disabled) return;''')
rep("        if (b.dataset.lx) { chSave(); o.remove(); return; }", "        if (b.dataset.lx) { chSave(); infoEnd(); o.remove(); return; }")
rep("S[k] = (S[k] || 0) + d; if (!S[k]) delete S[k]; chSave(); draw(); return; }", "S[k] = (S[k] || 0) + d; if (!S[k]) delete S[k]; chSave(); draw(); infoLater(); return; }")
rep("if (b.dataset.lr) { for (const k of Object.keys(S)) delete S[k]; chSave(); draw(); return; }", "if (b.dataset.lr) { for (const k of Object.keys(S)) delete S[k]; chSave(); draw(); infoLater(); return; }")
rep("CH_LIM = true; chSave(); ov.remove(); go(1, 'e'); } };", "CH_LIM = true; chSave(); infoEnd(); ov.remove(); go(1, 'e'); } };")
import pathlib
pathlib.Path('c1321_patch.py').write_text('C1321_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
