import pathlib, re
s = pathlib.Path('c1040.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b) if n == 1 else (a, b, n))
def line(anchor):
    assert s.count(anchor) == 1, (anchor[:90], s.count(anchor))
    i = s.index(anchor); a = s.rfind('\n', 0, i) + 1; b = s.find('\n', i); return s[a:b]
def subs(anchor, pairs):
    L = line(anchor); N = L
    for x, y in pairs:
        assert N.count(x) == 1, (anchor[:60], x[:80], N.count(x)); N = N.replace(x, y)
    rep(L, N)
def sub(anchor, x, y): subs(anchor, [(x, y)])

# c1041: 소탕 · 에너지 · 회색 버튼 툴팁 · 상점 탭 · 특성 2칸 · 클리어 ✦ 10

# ── 특성: 한 단계 = 게이지 2칸 (20칸) · 한 칸 비용 6 + 칸 · 효과 공식은 옛 30칸 눈금 그대로 (chTrait = 칸 × 1.5)
rep("const chTrait = (k) => CH_TR_ON.includes(k) ? Math.min(30, (CH_SV.tr || {})[k] || 0) : 0;",
    "const chTrG = (k) => CH_TR_ON.includes(k) ? Math.min(20, (CH_SV.tr || {})[k] || 0) : 0;   /* c1041: 게이지 칸 수 (0 ~ 20) — 2칸 = 한 단계 */\n  const chTrait = (k) => chTrG(k) * 1.5;   /* c1041: 효과 눈금 (옛 30칸 기준) */")
rep("const chTrStep = (k) => Math.floor(chTrait(k) / 3);", "const chTrStep = (k) => Math.floor(chTrG(k) / 2);   /* c1041 */")
rep("const CH_TR_MAX = 30;", "const CH_TR_MAX = 20;   /* c1041: 20칸 = 10단계 × 2칸 */")
rep("const chTrCost = (lv) => 10 + lv;", "const chTrCost = (lv) => 6 + lv;   /* c1041: 6 · 7 · 8 … */")
rep("const CH_TP_CLR = 5, CH_TP_SUB = 1;", "const CH_TP_CLR = 10 /* c1041: 클리어 ✦ 10 (어느 난이도든) */, CH_TP_SUB = 1;")
rep("{ const lv = chTrait(k); return n + 10 * lv + lv * (lv - 1) / 2; }", "{ const lv = chTrG(k); return n + 6 * lv + lv * (lv - 1) / 2; }   /* c1041 */")
rep("    if (!o.t668) { o.tr = {}; o.t668 = 1; }", "    if (!o.t668) { o.tr = {}; o.t668 = 1; }\n    if (!o.t1041) { o.tr = {}; o.t1041 = 1; }   /* c1041: 특성 2칸 개편 — 특성만 리셋 (포인트는 전부 돌려받는다) */")
# 성장 탭 빨간 점
# 특성 창
subs("const tp = chTpLeft(), D = CH_TRD.find((d) => d.k === trSel) || CH_TRD[0], L = chTrait(D.k), S = Math.floor(L / 3)",
     [("L = chTrait(D.k), S = Math.floor(L / 3)", "L = chTrG(D.k), S = Math.floor(L / 2)")])
subs("const g30 = (n) =>", [("Array.from({ length: 10 }, (_, gi) => { const f = Math.max(0, Math.min(3, n - gi * 3)), dn = f === 3;", "Array.from({ length: 10 }, (_, gi) => { const f = Math.max(0, Math.min(2, n - gi * 2)), dn = f === 2;   /* c1041: 2칸 */")])
subs("return `<span class=\"tgg${dn", [("[0, 1, 2].map((i)", "[0, 1].map((i)")])
subs("const row = (d) => { const l = chTrait(d.k), sl = Math.floor(l / 3);", [
    ("const l = chTrait(d.k), sl = Math.floor(l / 3);", "const l = chTrG(d.k), sl = Math.floor(l / 2);"),
    ("`<button class=\"ub tub mxl\" disabled>MAX</button>`", "`<button class=\"ub tub mxl\" disabled data-why=\"이미 최대 단계입니다\">MAX</button>`"),
    ("${tp < chTrCost(l) ? 'disabled' : ''}", "${tp < chTrCost(l) ? 'disabled data-why=\"특성 포인트가 부족합니다\"' : ''}")])
subs("const k = b.dataset.tr; if (!k) return; const l = chTrait(k);", [
    ("const l = chTrait(k);", "const l = chTrG(k);"), ("trSheet(k, (l + 1) % 3 === 0)", "trSheet(k, (l + 1) % 2 === 0)")])
rep("게이지 3칸을 채우면 한 단계가 오릅니다.", "게이지 2칸을 채우면 한 단계가 오릅니다.", 3)
rep("게이지 한 칸마다 +0.05씩, 10단계면 +1.5입니다.", "단계마다 +0.15씩, 10단계면 +1.5입니다.")

# ── 에너지 · 소탕 (전역)
rep("  const chMutK = () => 1;", """  const CH_EN_MAX = 30, CH_EN_T = 360000, CH_EN_SW = 5;   /* c1041: 에너지 — 최대 30 · 6분마다 1 (꺼져 있어도) · 소탕 한 번 5 */
  const chEn = () => { const now = Date.now(); if (typeof CH_SV.en !== 'number') { CH_SV.en = CH_EN_MAX; CH_SV.enT = now; } if (!(CH_SV.enT <= now)) CH_SV.enT = now;
    if (CH_SV.en >= CH_EN_MAX) CH_SV.enT = now; else { const k = Math.floor((now - CH_SV.enT) / CH_EN_T); if (k > 0) { CH_SV.en = Math.min(CH_EN_MAX, CH_SV.en + k); CH_SV.enT = CH_SV.en >= CH_EN_MAX ? now : CH_SV.enT + k * CH_EN_T; } } return CH_SV.en; };
  const chEnLeft = () => (chEn() >= CH_EN_MAX ? 0 : Math.max(0, CH_EN_T - (Date.now() - CH_SV.enT)));   // 다음 1까지 남은 ms
  const CH_EN_I = (w = 16) => `<svg viewBox="0 0 24 24" width="${w}" height="${w}" style="vertical-align:-3px;flex:none"><path d="M13.5 1.5 4 13.5h6.5L9 22.5l10-12.5h-6.5z" fill="#ffd34d" stroke="#a86a00" stroke-width="1.4" stroke-linejoin="round"/></svg>`;
  const CH_SW_ENH = 19;   /* c1041: 소탕 강화제 = 건물 5개를 부쉈을 때 평균 (건물 하나 박스 약 2개 × 박스 하나 평균 1.875개 ≈ 3.75) */
  const chSwPct = (key) => 80 + 10 * ((CH_SV.sub[key + '0'] ? 1 : 0) + (CH_SV.sub[key + '1'] ? 1 : 0));   // 서브 미션 하나마다 +10%p (80 · 90 · 100)
  const chSwRw = (d, p) => ({ g: Math.round(CH_CLR_G[d] * p / 100), e: Math.round(CH_SW_ENH * p / 100) });
  const chMutK = () => 1;""")

# ── 상단바: 에너지 칩
subs("let h = `<div class=\"top\"><div class=\"gp\">", [
    ("<div class=\"gp gmw\">${CH_GEM_I(18)}<b>${CH_SV.gem || 0}</b></div>",
     "<div class=\"gp gmw\">${CH_GEM_I(18)}<b>${CH_SV.gem || 0}</b></div><div class=\"gp enw\" data-enw=\"1\">${CH_EN_I(17)}<b class=\"enn\">${chEn()}</b><small class=\"ent\"></small></div>")])

# ── 아래 탭: 상점
subs("<button class=\"ugb eqb${mode === 'eqs' ? ' on' : ''}\" data-eqs=\"1\">", [
    ("CH_TR_ON.some((k) => chTrait(k) < CH_TR_MAX && chTpLeft() >= chTrCost(chTrait(k)))", "CH_TR_ON.some((k) => chTrG(k) < CH_TR_MAX && chTpLeft() >= chTrCost(chTrG(k)))"),
    ("뽑기</button></div>`;", "뽑기</button><button class=\"ugb shb${mode === 'shop' ? ' on' : ''}\" data-shop=\"1\"><span class=\"i\">🏪</span>상점</button></div>`;   /* c1041: 상점 탭 (아직 빈 화면) */")])
rep("const full = mode === 'ug' /* c990 */ || mode === 'trs' || mode === 'ehs' || mode === 'eqs';", "const full = mode === 'ug' /* c990 */ || mode === 'trs' || mode === 'ehs' || mode === 'eqs' || mode === 'shop' /* c1041 */;")
rep("|| (b.dataset.eqs && mode === 'eqs'))); const t = ov.querySelector('.top .tb');", "|| (b.dataset.eqs && mode === 'eqs') || (b.dataset.shop && mode === 'shop'))); const t = ov.querySelector('.top .tb');")
rep("else if (mode === 'eqs') eqSheet(); else if (mode === 'set') setSheet();", "else if (mode === 'eqs') eqSheet(); else if (mode === 'shop') openSheet('<div class=\"shp\"></div>', () => {}) /* c1041: 상점 — 아직 아무것도 없다 */; else if (mode === 'set') setSheet();")
rep("      const b = e.target.closest('button');\n      if (b) { if (b.dataset.ug)", "      const b = e.target.closest('button, [data-enw]');   /* c1041: 에너지 칩도 */\n      if (b) { if (b.dataset.ug)")
rep("else if (b.dataset.eqs) setMode('eqs'); else if (b.dataset.set) setMode('set'); return; }", "else if (b.dataset.eqs) setMode('eqs'); else if (b.dataset.shop) setMode('shop'); else if (b.dataset.set) setMode('set'); else if (b.dataset.enw) chTip(b, chEn() >= CH_EN_MAX ? '에너지가 가득 찼습니다' : `6분마다 에너지 1 회복 · 다음 ${chMmSs(chEnLeft())}`); return; }")

# ── 스테이지 칸: 보스 그림 자리에 소탕 보상 돋보기 · 시작하기 옆에 소탕 버튼
subs("h += `<div class=\"cd cl\"><div class=\"tx\">", [
    ("${bo ? `<img src=\"${BI[2] === 'bbot' ? CH_BBOT_IMG : CH_BOSS_IMG[BI[2]] || CH_BOSS_IMG.tank}\" alt=\"\">` : ''}</div>`;",
     "<button class=\"swi\" data-swi=\"1\"><span class=\"mg\">${CH_MIS_MAG0}</span><small>소탕 보상</small></button></div>`;   /* c1041: 보스 그림 대신 소탕 보상 돋보기 */")])
rep("h += ok ? `<button class=\"go\" data-go=\"1\">시작하기</button>` : `<button class=\"go\" disabled>🔒 ${chLockWhy(n, d)}</button>`;",
    "h += `<div class=\"gor\"><button class=\"sw\" data-sw=\"1\" ${!got ? 'disabled data-why=\"아직 클리어하지 못했습니다\"' : chEn() < CH_EN_SW ? 'disabled data-why=\"에너지가 부족합니다\"' : ''}><span>소탕</span><small>${CH_EN_I(13)}${CH_EN_SW}</small></button>` + (ok ? `<button class=\"go\" data-go=\"1\">시작하기</button>` : `<button class=\"go\" disabled data-why=\"${chLockWhy(n, d)}요\">🔒 ${chLockWhy(n, d)}</button>`) + `</div>`;   /* c1041: 소탕 버튼 */")
sub("if (!fixH) { const keep = P.innerHTML;", "{ const g = P.querySelector('.go'); if (g) g.remove(); }", "{ const g = P.querySelector('.gor'); if (g) g.remove(); }")
rep("P.onclick = (e) => { const b = e.target.closest('button'); if (!b || b.disabled || !b.dataset.go) return;",
    "P.onclick = (e) => { const b = e.target.closest('button'); if (b && b.dataset.swi) { swInfo(); return; } if (b && !b.disabled && b.dataset.sw) { chSweep(); return; } if (!b || b.disabled || !b.dataset.go) return;")
rep("{ const F = ov.querySelector('.gof'), g = P.querySelector('.go'); if (F)", "{ const F = ov.querySelector('.gof'), g = P.querySelector('.gor') || P.querySelector('.go'); if (F)")

# 소탕 창 · 소탕 실행 · 툴팁 (stagePanel 바로 앞에)
rep("    const stagePanel = () => {", r"""    const swPop = (inner) => { const o = document.createElement('div'); o.className = 'swp'; o.innerHTML = `<div class="bx">${inner}<button class="cl">확인</button></div>`; o.onclick = (e) => { if (e.target === o || e.target.closest('.cl')) o.remove(); }; ov.appendChild(o);
      const bx = o.querySelector('.bx'); if (bx.animate) bx.animate([{ transform: 'scale(.85)', opacity: 0 }, { transform: 'scale(1)', opacity: 1 }], { duration: 160, easing: 'cubic-bezier(.2,1.4,.4,1)' }); return o; };
    const swInfo = () => {   /* c1041: 소탕 보상 — 서브 미션 0 · 1 · 2개 (80 · 90 · 100%) */
      const key = selN + selD, p = chSwPct(key), C = [80, 90, 100], on = (q) => (q === p ? ' class="on"' : '');
      swPop(`<div class="t">소탕 보상</div><div class="s">스테이지 ${selN} · ${CH_DIF_NM[selD]} · ${CH_EN_I(14)}${CH_EN_SW} 소모</div>` +
        `<table><tr><th></th>${C.map((q, i) => `<th${on(q)}>서브 미션 ${i}개<small>${q}%</small></th>`).join('')}</tr>` +
        `<tr><td class="k">${CH_GENE_I(16)}유전자</td>${C.map((q) => `<td${on(q)}>${chSwRw(selD, q).g}</td>`).join('')}</tr>` +
        `<tr><td class="k"><span class="ei">${chEnhImg('taser', 16)}</span>강화제</td>${C.map((q) => `<td${on(q)}>${chSwRw(selD, q).e}</td>`).join('')}</tr></table>` +
        `<ul><li>서브 미션을 하나 깰 때마다 보상 +10%</li><li>강화제는 6종류에 골고루 나눠 줍니다<span class="ei6">${CH_EU_TABS.map((k) => chEnhImg(k, 15)).join('')}</span></li><li>보석 · 특성 포인트는 나오지 않습니다</li><li>클리어한 난이도만 소탕할 수 있습니다</li></ul>`); };
    const chSweep = () => {   /* c1041: 소탕 — 판 없이 보상만 */
      const key = selN + selD; if (!cleared(key) || chEn() < CH_EN_SW) return; const p = chSwPct(key), r = chSwRw(selD, p), K = CH_EU_TABS.slice(), got = {};
      for (const k of K) got[k] = Math.floor(r.e / K.length); for (let i = K.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [K[i], K[j]] = [K[j], K[i]]; } for (let i = 0; i < r.e % K.length; i++) got[K[i]]++;
      CH_SV.en -= CH_EN_SW; CH_SV.genes += r.g; CH_SV.enh = CH_SV.enh || {}; for (const k of CH_EU_TABS) CH_SV.enh[k] = (CH_SV.enh[k] || 0) + got[k]; chSave();
      { const m = ov.querySelector('.map'); draw(m ? m.scrollLeft : 0); }
      swPop(`<div class="t">소탕 완료!</div><div class="s">스테이지 ${selN} · ${CH_DIF_NM[selD]} · 보상 ${p}%</div><div class="rg">${CH_GENE_I(22)}<b>+${r.g}</b></div><div class="re">${CH_EU_TABS.map((k) => `<span>${chEnhImg(k, 30)}<b>+${got[k]}</b></span>`).join('')}</div>`);
      for (const s of ov.querySelectorAll('.swp .re span, .swp .rg')) if (s.animate) s.animate([{ transform: 'scale(.4)', opacity: 0 }, { transform: 'scale(1.15)', opacity: 1, offset: 0.7 }, { transform: 'scale(1)' }], { duration: 320, delay: 80, fill: 'backwards', easing: 'ease-out' }); };
    const stagePanel = () => {""")

# 회색 버튼 → 1초 툴팁 (버튼은 안 눌리므로 위에서 좌표로 찾는다)
rep("    draw(); document.body.appendChild(ov); fitMap();   /* c688",
    r"""    ov.addEventListener('click', (e) => { for (const b of ov.querySelectorAll('button:disabled')) { const r = b.getBoundingClientRect();   /* c1041: 회색 버튼을 누르면 왜 안 되는지 1초 */
      if (r.width && e.clientX >= r.left && e.clientX <= r.right && e.clientY >= r.top && e.clientY <= r.bottom && (e.target === b || e.target.contains(b))) { e.stopPropagation(); e.preventDefault(); chTip(b, b.dataset.why || chWhy(b)); return; } } }, true);
    { const iv = setInterval(() => { if (!ov.isConnected) { clearInterval(iv); return; } const n = ov.querySelector('.top .enn'), t = ov.querySelector('.top .ent'), was = n ? +n.textContent : 0, e = chEn(); if (n) n.textContent = e; if (t) t.textContent = e >= CH_EN_MAX ? '' : chMmSs(chEnLeft());   /* c1041: 에너지 시계 */
      if (n && was !== e) { chSave(); if (!mode && was < CH_EN_SW && e >= CH_EN_SW) stagePanel(); } }, 1000); }
    draw(); document.body.appendChild(ov); fitMap();   /* c688""")
rep("  const chMutK = () => 1;", r"""  const chMmSs = (ms) => { const s = Math.ceil(ms / 1000); return Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0'); };
  const chTip = (el, msg) => {   /* c1041: 짧은 툴팁 — 슉 나와서 잠깐 있다 슉 사라진다 (닫기 없음) */
    for (const x of document.querySelectorAll('.rdtip')) x.remove(); const r = el.getBoundingClientRect(), t = document.createElement('div'); t.className = 'rdtip'; t.textContent = msg; document.body.appendChild(t);
    const w = t.offsetWidth, h = t.offsetHeight, up = r.top - h - 10 >= 8, x = Math.max(8, Math.min(innerWidth - w - 8, r.left + r.width / 2 - w / 2)); t.style.left = x + 'px'; t.style.top = (up ? r.top - h - 10 : r.bottom + 10) + 'px';
    const a = t.animate([{ opacity: 0, transform: `translateY(${up ? 8 : -8}px) scale(.92)` }, { opacity: 1, transform: 'none', offset: 0.12 }, { opacity: 1, transform: 'none', offset: 0.82 }, { opacity: 0, transform: `translateY(${up ? -6 : 6}px)` }], { duration: 1000, easing: 'ease-out', fill: 'forwards' }); a.onfinish = () => t.remove(); };
  const chWhy = (b) => { const tx = b.textContent || ''; if (/MAX/.test(tx)) return '이미 최대입니다'; if (b.classList.contains('pull')) return '보석이 부족합니다'; if (b.classList.contains('tub')) return '특성 포인트가 부족합니다';
    if (b.dataset.up) return b.closest('.ug.lk') ? '다른 능력치를 먼저 채우세요' : '유전자가 부족합니다'; if (b.classList.contains('up1')) return /·/.test(tx) ? '강화제가 부족합니다' : '강화할 능력치를 먼저 고르세요'; return '지금은 누를 수 없습니다'; };
  const chMutK = () => 1;""")
subs("(lock && pop !== k ? `<button class=\"ub mxl\" disabled>MAX</button>`", [("`<button class=\"ub mxl\" disabled>MAX</button>`", "`<button class=\"ub mxl\" disabled data-why=\"다른 능력치를 채우면 다시 열립니다\">MAX</button>`")])

# CSS
rep("#outg .gof:empty{display:none}", r"""#outg .gof:empty{display:none}
#outg button:disabled{pointer-events:none}
.rdtip{position:fixed;z-index:100000;max-width:calc(100vw - 16px);box-sizing:border-box;padding:9px 15px;border-radius:12px;background:rgba(16,20,28,.96);border:1.5px solid rgba(255,255,255,.22);box-shadow:0 6px 20px rgba(0,0,0,.55);color:#fff;font:800 14px/1.3 system-ui;white-space:nowrap;pointer-events:none;text-align:center}
#outg .gor{display:flex;gap:8px;align-items:stretch}#outg .gor .go{flex:1;min-width:0;margin:0}
#outg .gor .sw{flex:0 0 31%;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:1px;height:50px;padding:0;border:0;border-radius:16px;background:linear-gradient(#5fa8ff,#2f6fd6);box-shadow:0 4px 0 #1b3f80,0 8px 18px rgba(0,0,0,.55);color:#fff;font:900 18px/1 system-ui}
#outg .gor .sw small{display:flex;align-items:center;gap:2px;font:900 12px/1 system-ui;opacity:.95}
#outg .gor .sw:disabled{background:#3a4250;box-shadow:0 4px 0 #20262f,0 8px 18px rgba(0,0,0,.55);color:#8a93a3}#outg .gor .sw:disabled svg{filter:grayscale(1);opacity:.6}
#outg .pn .gor{margin-top:6px}#outg .pn .gor .go{margin:0}
#outg .pn .cl .swi{flex:none;width:88px;height:70px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;border:2px solid #3a4a62;border-radius:12px;background:linear-gradient(#22324a,#18222f);color:#cfe0ff;padding:0}
#outg .pn .cl .swi .mg{font-size:26px;display:flex}#outg .pn .cl .swi small{font:900 12px system-ui;color:#cfe0ff}
#outg .swp{position:absolute;inset:0;z-index:30;display:flex;align-items:center;justify-content:center;background:rgba(0,0,0,.62);padding:20px;box-sizing:border-box}
#outg .swp .bx{width:100%;max-width:380px;box-sizing:border-box;padding:18px 16px 14px;border-radius:18px;background:#161c25;border:2px solid #2d3a4d;box-shadow:0 12px 40px rgba(0,0,0,.6);display:flex;flex-direction:column}
#outg .swp .t{font:900 21px system-ui;color:#fff;text-align:center}#outg .swp .s{display:flex;align-items:center;justify-content:center;gap:3px;margin:5px 0 14px;font:800 13px system-ui;color:#8fa0b8}
#outg .swp table{width:100%;border-collapse:collapse;font:900 16px system-ui;color:#fff}
#outg .swp th{font:800 12px/1.25 system-ui;color:#8fa0b8;padding:0 2px 8px;border-bottom:1.5px solid #2d3a4d;text-align:center}#outg .swp th small{display:block;font:900 15px system-ui;color:#cfe0ff;margin-top:2px}
#outg .swp td{padding:11px 2px;text-align:center;border-bottom:1px solid #232c3a}#outg .swp td.k{text-align:left;font:800 14px system-ui;color:#cfd8e4;white-space:nowrap}#outg .swp td.k svg,#outg .swp td.k .ei{display:inline-flex;vertical-align:-3px;margin-right:4px}
#outg .swp th.on,#outg .swp td.on{background:rgba(95,168,255,.14)}#outg .swp th.on{border-radius:10px 10px 0 0;color:#cfe0ff}#outg .swp th.on small{color:#7fc0ff}
#outg .swp ul{margin:14px 0 4px;padding:0 0 0 18px;font:700 13px/1.5 system-ui;color:#aab6c6}#outg .swp li{margin:3px 0}#outg .swp .ei6{display:inline-flex;gap:2px;vertical-align:-3px;margin-left:5px}
#outg .swp .cl{margin-top:14px;height:48px;border:0;border-radius:14px;background:#2a3340;color:#fff;font:900 17px system-ui}
#outg .swp .rg{display:flex;align-items:center;justify-content:center;gap:8px;font:900 26px system-ui;color:#fff;margin:4px 0 12px}
#outg .swp .re{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}#outg .swp .re span{display:flex;align-items:center;justify-content:center;gap:6px;padding:8px 0;border-radius:12px;background:#1d2532;font:900 17px system-ui;color:#fff}
#outg .top .gp.enw{position:relative;gap:4px}#outg .top .gp.enw .ent{position:absolute;left:0;right:0;top:100%;margin-top:3px;text-align:center;font:800 10px system-ui;color:#ffd34d;text-shadow:0 1px 2px #000}
#outg .top{gap:5px;padding-left:10px;padding-right:10px}#outg .top .gp{padding:4px 9px 4px 6px;font-size:15px;gap:4px}
#outg .bt .ugb{flex:1;min-width:0;max-width:110px;width:auto}#outg .ugb.shb{background:linear-gradient(#ff8fb1,#d84a7a);box-shadow:0 4px 0 #7c1f42}""")

pathlib.Path('c1041_patch.py').write_text('C1041_R = ' + repr(R) + '\n')
print(len(R))
