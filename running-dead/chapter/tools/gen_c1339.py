import pathlib
s = pathlib.Path('c1338.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
# 1. 하양 · 노랑 30 → 20
rep("CH_LIM_CIV = 30, CH_LIM_CIVT = 5,", "CH_LIM_CIV = 20 /* c1339: 30 → 20 */, CH_LIM_CIVT = 5,")
# 2. 모든 그룹 0초에 한 번에
rep("CH_LIM_GAP = 10 /* c1337: 0 · 10초 */,", "CH_LIM_GAP = 0 /* c1339: 웨이브 전부 0초에 한 번에 (c1337: 0 · 10초) */,")
# 3. 드론은 남은 수 · 제한 시간 · 절반 점수에 안 센다
rep("chLim.n0[w] = P.n; chLim.s0[w] = P.sc; chLim.left[w] = P.n; chLim.ls[w] = P.sc;", "{ const L = P.g.flat().filter((k) => k !== 'drone'), sc = L.reduce((a, k) => a + CH_LIM_SC[k], 0); chLim.n0[w] = L.length; chLim.s0[w] = sc; chLim.left[w] = L.length; chLim.ls[w] = sc; }   /* c1339: 드론은 안 센다 (못 잡아도 깬 걸로) */")
rep(" for (const d of chDrones) if (d.limW === w && !d.dead) a('drone'); for (const e of chLim.q) if (e.w === w) e.u.forEach(a); chLim.ls[w] = sc; return n; };", " for (const e of chLim.q) if (e.w === w) e.u.forEach((t) => { if (t !== 'drone') a(t); }); chLim.ls[w] = sc; return n; };   /* c1339: 드론은 남은 수 · 제한 시간에 안 센다 */")
# 4. 웨이브 돌파 연출 없음
rep("    chLimFx(`<span style=\"font:900 24px system-ui;color:#7fe3ff\">웨이브 ${w} 돌파</span>`, '36%', -30, '#7fe3ff');\n", "")
# 5. 웨이브 시작 연출 — 'N 웨이브' 큰 글씨가 떴다가 위쪽 웨이브 글자로 날아가 바뀐다
rep("    chLimBanner(w + ' 웨이브 시작'); chLimGot(rw); chLimQ();", "    chLimWaveFx(w); chLimGot(rw); chLimQ();")
rep("if (chLim.bn) { const b = chLim.bn; chLim.bn = null; chLimBanner(b); }", "if (chLim.bn) { const b = chLim.bn; chLim.bn = null; chLimWaveFx(b); }")
rep("  function chLimBanner(t) {", r"""  function chLimWaveFx(w) {   // c1339: 웨이브 시작 — 가운데 '웨이브 N' 큰 글씨가 떴다가 위쪽 웨이브 글자로 날아가 바뀐다
    if (chLim && !chLim.T) { chLim.bn = w; return; }   // 첫 웨이브는 로딩 화면 뒤 — 판이 실제로 돌기 시작할 때
    const sr = stage.getBoundingClientRect(), e = document.createElement('div'); e.textContent = '웨이브 ' + w;
    e.style.cssText = 'position:absolute;left:0;top:0;z-index:9;pointer-events:none;font:900 48px/1 system-ui,sans-serif;color:#ffd34d;text-shadow:0 0 14px rgba(255,190,40,.8),0 3px 8px rgba(0,0,0,.95);white-space:nowrap;transform-origin:50% 50%'; stage.appendChild(e);
    const ew = e.offsetWidth, eh = e.offsetHeight, cx = sr.width / 2 - ew / 2, cy = sr.height * 0.36 - eh / 2;
    const wt = chLimH && chLimH.querySelector('.wt'), r = wt ? wt.getBoundingClientRect() : null, tx = r ? r.left - sr.left + r.width / 2 - ew / 2 : cx, ty = r ? r.top - sr.top + r.height / 2 - eh / 2 : 10, ts = r ? Math.max(0.3, r.height / eh) : 0.5;
    const done = () => { e.remove(); if (!chLim) return; chLim.hw = Math.max(chLim.hw || 0, w); if (chLimH) { chLimH._h = ''; chLimHud(); const n = chLimH.querySelector('.wt'); if (n && n.animate) n.animate([{ transform: 'scale(1.5)', color: '#ffd34d' }, { transform: 'scale(1)', color: '#fff' }], { duration: 420, easing: 'ease-out' }); } };
    if (!e.animate) { done(); return; }
    const an = e.animate([{ transform: `translate(${cx}px,${cy}px) scale(.3)`, opacity: 0 }, { transform: `translate(${cx}px,${cy}px) scale(1.15)`, opacity: 1, offset: 0.16 }, { transform: `translate(${cx}px,${cy}px) scale(1)`, opacity: 1, offset: 0.55 }, { transform: `translate(${tx}px,${ty}px) scale(${ts})`, opacity: 1 }], { duration: 1500, easing: 'cubic-bezier(.5,0,.4,1)', fill: 'forwards' });
    an.onfinish = done;
  }
  function chLimBanner(t) {""")
rep("    const h = `웨이브 ${chLim.w}<div", "    const h = `<span class=\"wt\" style=\"display:inline-block\">웨이브 ${chLim.hw ?? chLim.w}</span><div")
rep("got: {}, paid: {}, disp: {} /* c1333: 이번 판에 얻은 것만 */,", "got: {}, paid: {}, disp: {} /* c1333: 이번 판에 얻은 것만 */, hw: LS.best /* c1339: 위에 보이는 웨이브 (연출이 닿으면 바뀐다) */,")
# 6. 버튼 위 '다음 웨이브'
rep("    chLimB.innerHTML = `<button style=\"width:64px;height:64px;padding:0;border:0;", "    chLimB.innerHTML = `<div style=\"margin-bottom:5px;text-align:center;font:900 13px/1 system-ui;color:#fff;text-shadow:0 1px 3px rgba(0,0,0,.95);white-space:nowrap\">다음 웨이브</div>` /* c1339 */ + `<button style=\"margin:0 auto;width:64px;height:64px;padding:0;border:0;")
# 7. 타임어택 없앰 (제한 시간 · 게이지)
rep("chLim.dl[w] = chLim.T + CH_LIM_TL;", "/* c1339: 타임어택 없앰 */")
import pathlib; pathlib.Path('c1339_patch.py').write_text('C1339_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
