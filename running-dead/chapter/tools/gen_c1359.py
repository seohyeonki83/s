import pathlib
s = pathlib.Path('c1358.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("- 0.30 /* c1357: 웨이브 1 = 72 (102 − 30) · c1356: −20 */", "- 0.15 /* c1359: 웨이브 1 = 87 (102 − 15) · c1357: −30 · c1356: −20 */")
rep("CH_LIM_WAIT = 15 /* c1342: 20 → 15 */", "CH_LIM_WAIT = 30 /* c1359: 30초 (c1342: 15) — 30칸으로 나눠 보상이 3분의 1까지 깎인다 */, CH_LIM_MAXW = 10 /* c1359: 동시에 최대 10웨이브 */")
rep("n: min || chLim.cd < 0 ? M : Math.max(M, F - Math.floor((CH_LIM_WAIT - chLim.cd) * (F - M) / CH_LIM_WAIT + 1e-6)) }; };",
    "n: min || chLim.cd < 0 ? M : Math.max(M, F - Math.min(F - M, Math.floor((F - M + 1) * Math.min(CH_LIM_WAIT, Math.floor(CH_LIM_WAIT - chLim.cd + 1e-6)) / CH_LIM_WAIT))) }; };   /* c1359: 1초 단위 30칸 — 최대 → 3분의 1을 고르게 (보석 3 · 2 · 1 = 10초씩) */")
rep("chLim.w = w; chLim.t = 0; chLim.cd = -1; chLim.rk = null; /* c1339: 타임어택 없앰 */",
    "chLim.w = w; chLim.t = 0; chLim.cd = CH_LIM_WAIT; chLim.gap = 2 /* c1359: 2초 빈 텀 (안 센다) 뒤에 버튼 · 30초 시작 */; chLim.rk = chLimRk(); chLim.nx = chLimMake(w + 1); /* c1359: 부르자마자 다음 버튼 · 30초부터 (c1339: 타임어택 없앰) */")
rep("    const w = chLim.w, half = (chLim.ls[w] ?? 0) <= chLim.s0[w] * 2 / 3 + 1e-6;   /* c1342: 점수 3분의 1만 깎여도 (전: 절반) */\n    if (chLim.cd < 0 && (chLim.t >= CH_LIM_OUT || half)) { chLim.cd = CH_LIM_WAIT; chLim.rk = chLimRk(); chLim.nx = chLimMake(w + 1); }   // 15초가 지났거나 절반을 잡았다 → 버튼 · 15초 뒤엔 저절로 (최저 보상)\n    if (chLim.cd >= 0 && (chLim.cd -= dt) <= 0)",
    "    const w = chLim.w;   /* c1359: 버튼은 늘 떠 있다 (15초 · 3분의 1 조건 없앰) · 10웨이브가 겹쳐 있으면 멈춤 */\n    if (chLim.gap > 0) chLim.gap -= dt; else if (chLim.cd >= 0 && !chLimFull() && (chLim.cd -= dt) <= 0)")
rep("  function chLimCall() {   // 버튼 — 지금 보이는 보상으로 바로 부른다\n    if (!chLim || chLim.cd < 0 ||",
    "  const chLimFull = () => Object.keys(chLim.lock).length >= CH_LIM_MAXW;   /* c1359: 안 끝난 웨이브 10개 */\n  function chLimCall() {   // 버튼 — 지금 보이는 보상으로 바로 부른다\n    if (!chLim || chLim.cd < 0 || chLim.gap > 0 || chLimFull() ||")
rep("const on = chLim.cd >= 0 && chLim.nx;", "const on = chLim.cd >= 0 && chLim.nx && !(chLim.gap > 0);   /* c1359: 2초 텀 동안은 숨김 */")
rep("key = chLim.w + ':' + chLimKey(rw) + ':' + n + ':' + sec; if (key === chLimB._k) return; chLimB._k = key;",
    "full = chLimFull(), key = chLim.w + ':' + chLimKey(rw) + ':' + n + ':' + sec + ':' + full; if (key === chLimB._k) return; chLimB._k = key;")
rep("    { let top = Infinity; for (const it of items) if (it.el && it.el.offsetParent) top = Math.min(top, it.el.getBoundingClientRect().top); const sr = stage.getBoundingClientRect(); chLimB.style.bottom = Math.max(256, isFinite(top) ? sr.bottom - top + 22 : 0) + 'px'; }   /* c1323: 무기가 많아 맨 위 무기 칸이 높아지면 그 위로 */\n",
    "    { const sr = stage.getBoundingClientRect(), jr = joy.getBoundingClientRect(), BW = 70, BH = 86; let y = (jr.height ? jr.top : sr.bottom - 180) - sr.top; const x0 = sr.width - 6 - BW;   /* c1359: 오른쪽 끝 · 위 = 조이스틱 윗줄 */\n      const R = []; for (const it of items) if (it.el && it.el.offsetParent) { for (const e of [it.el, ...it.el.querySelectorAll('*')]) { const r = e.getBoundingClientRect(); if (r.width) R.push([r.left - sr.left, r.top - sr.top, r.right - sr.left, r.bottom - sr.top]); } }\n      for (let g = 0; g < 20; g++) { const h = R.find((r) => r[2] > x0 - 2 && r[0] < x0 + BW + 2 && r[3] > y - 2 && r[1] < y + BH + 2); if (!h) break; y = h[1] - BH - 6; }   /* 무기 칸과 겹치면 그 위로 */\n      chLimB.style.top = Math.round(y) + 'px'; }\n")
rep("<span style=\"font:900 15px/1 system-ui;color:#3a1a00\">${sec}초</span>", "<span style=\"font:900 ${full ? 13 : 15}px/1 system-ui;color:#3a1a00\">${full ? '10/10' : sec + '초'}</span>")
rep("background:radial-gradient(circle at 50% 35%,#ffc56b,#f07b12 70%);", "background:${full ? 'radial-gradient(circle at 50% 35%,#c9c9c9,#7d7d7d 70%)' : 'radial-gradient(circle at 50% 35%,#ffc56b,#f07b12 70%)'};")
rep("position:absolute;left:50%;bottom:calc(256px + env(safe-area-inset-bottom, 0px));transform:translateX(-50%);z-index:6;", "position:absolute;right:6px;top:0;width:70px;z-index:6;")
import pathlib; pathlib.Path('c1359_patch.py').write_text('C1359_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
