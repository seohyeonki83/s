import pathlib, re
s = pathlib.Path('c1077.mjs').read_text()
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

# c1078: 뽑기권 없앰 (보석으로 통일 — 가진 뽑기권은 장당 보석 10으로 바꿔 준다) · 스페셜 뽑기 (카드 1장 · 고급 이상 확정 · 20회마다 전설 이상 확정)
rep("  const CH_EN_MAX = 60", "  if (CH_SV.tk > 0) { CH_SV.gem = (CH_SV.gem || 0) + CH_SV.tk * 10; CH_SV.tk = 0; chSave(); }   /* c1078: 뽑기권 → 보석 */\n  const CH_EN_MAX = 60")
rep('<div class="gp tkw">${CH_TK_I(19)}<b>${CH_SV.tk || 0}</b></div>', '')
rep("""<button class="pull" data-pull="1" ${!CH_GC_FREE && !(CH_SV.tk > 0) && (CH_SV.gem || 0) < CH_GC_COST ? 'disabled data-why="보석이 부족합니다"' : ''}>""", """<button class="pull" data-pull="1" ${!CH_GC_FREE && (CH_SV.gem || 0) < CH_GC_COST ? 'disabled data-why="보석이 부족합니다"' : ''}>""")
rep("""${CH_SV.tk > 0 ? `${CH_TK_I(20)}<b>1</b>` /* c1077: 뽑기권 먼저 */ : `${CH_GEM_I(18)}${CH_GC_FREE ? `<s>${CH_GC_COST}</s><b>무료</b>` : `<b>${CH_GC_COST}</b>`}`}""", """${CH_GEM_I(18)}${CH_GC_FREE ? `<s>${CH_GC_COST}</s><b>무료</b>` : `<b>${CH_GC_COST}</b>`}""")
# 스페셜 뽑기 버튼 (뽑기 탭 맨 아래, 일반 뽑기 위)
rep("""        `<div class="gcb"><button class="gci" data-gci="1" aria-label="뽑기 정보">""", """        ['l', 's'].map((t) => { const lk = chLimK(); return `<div class="gsp${t === 'l' ? ' lim' : ''}"><div class="gsh"><b>${t === 'l' ? '한정 보급' : '스페셜 보급'}</b><span>${t === 'l' ? `<span class="lki">${lk.map((k) => chWpImg(k, 2, 26)).join('')}</span> 픽업 · <em class="ltm" data-lt="1">${chHMS(chLimLeft())}</em>` : `10회마다 전설 · 신화까지 <em>${CH_SP_PITY - (CH_SV.spM || 0)}</em>회`}</span></div><div class="gsb">${[1, 10].map((n) => `<button class="spb" data-sp="${t}${n}" ${(CH_SV.gem || 0) < CH_SP_COST[n] ? 'disabled data-why="보석이 부족합니다"' : ''}><span>${n}회</span><small>${CH_GEM_I(15)}${CH_SP_COST[n]}</small></button>`).join('')}</div></div>`; }).join('') +
        `<div class="gcb"><button class="gci" data-gci="1" aria-label="뽑기 정보">""")
rep("(b) => { if (b.dataset.gci) { gcInfo(); return; } if (b.dataset.pull) { gcPull(); return; }", "(b) => { if (b.dataset.gci) { gcInfo(); return; } if (b.dataset.pull) { gcPull(); return; } if (b.dataset.sp) { gcPull(b.dataset.sp); return; }")
rep("    const CH_GC_N = 5;", """    const CH_GC_N = 5, CH_SP_P = [0, 90, 9.5, 0.5, 0], CH_SP_COST = { 1: 40, 10: 360 }, CH_SP_PITY = 50;   /* c1078: 스페셜 · 한정 보급 — 고급 90 · 전설 9.5 · 신화 0.5 % · 누적 10회마다 전설 이상 · 50회 안에 신화 확정 (탕탕 S급 보급 틀) */
    const chLimWk = () => { const d = new Date(); d.setHours(0, 0, 0, 0); return Math.floor((d.getTime() / 864e5 + 3) / 7); }, chLimK = () => { const w = chLimWk(); return [CH_WP_K[w % 6], CH_WP_K[(w + 2) % 6]]; }, chLimLeft = () => { const d = new Date(); d.setHours(0, 0, 0, 0); const day = (d.getTime() / 864e5 + 3) % 7; return d.getTime() + (7 - day) * 864e5 - Date.now(); };   /* 한정 보급 — 매주(월요일) 픽업 무기 2종 */
    const chHMS = (ms) => { const t = Math.max(0, Math.floor(ms / 1000)), dd = Math.floor(t / 86400), h = Math.floor(t % 86400 / 3600), m = Math.floor(t % 3600 / 60), ss = t % 60; return dd ? `${dd}일 ${h}시간` : `${h}:${String(m).padStart(2, '0')}:${String(ss).padStart(2, '0')}`; };""")
# gcPull 일반화
rep("    const gcPull = () => {", "    const gcPull = (kind = 'n') => {")
rep("if (gcBusy) return; const useTk = CH_SV.tk > 0; if (!CH_GC_FREE && !useTk && (CH_SV.gem || 0) < CH_GC_COST) return; gcBusy = true; if (useTk) CH_SV.tk--; else if (!CH_GC_FREE) CH_SV.gem -= CH_GC_COST;   /* c1077: 뽑기권이 있으면 뽑기권 1장 */",
    "if (gcBusy) return; const sp = kind !== 'n', lim = kind[0] === 'l', spN = sp ? +kind.slice(1) : 0, cost = sp ? CH_SP_COST[spN] : CH_GC_FREE ? 0 : CH_GC_COST; if ((CH_SV.gem || 0) < cost) return; gcBusy = true; CH_SV.gem -= cost;   /* c1078: 보석만 */")
rep("      for (let n = 0; n < CH_GC_N; n++) { let r = Math.random() * 100, gr = 0; for (let i = 0; i < 5; i++) { if (r < CH_GC_P[i]) { gr = i; break; } r -= CH_GC_P[i]; }",
    "      for (let n = 0; n < (sp ? spN : CH_GC_N); n++) { const P = sp ? CH_SP_P : CH_GC_P; let r = Math.random() * 100, gr = 0; for (let i = 0; i < 5; i++) { if (r < P[i]) { gr = i; break; } r -= P[i]; } if (sp) { CH_SV.spN = (CH_SV.spN || 0) + 1; CH_SV.spM = (CH_SV.spM || 0) + 1; if (gr < 2 && CH_SV.spN % 10 === 0) gr = 2; if (gr < 3 && CH_SV.spM >= CH_SP_PITY) gr = 3; if (gr >= 3) CH_SV.spM = 0; }   /* c1078: 천장 — 누적 10회마다 전설 이상 · 50회 안에 신화 (스페셜 · 한정 공유) */")
rep("      const ek = CH_EU_TABS[Math.floor(Math.random() * CH_EU_TABS.length)], en = 1 + Math.floor(Math.random() * 5); CH_SV.enh = CH_SV.enh || {}; CH_SV.enh[ek] = (CH_SV.enh[ek] || 0) + en;",
    "      const ek = CH_EU_TABS[Math.floor(Math.random() * CH_EU_TABS.length)], en = sp ? 0 : 1 + Math.floor(Math.random() * 5); CH_SV.enh = CH_SV.enh || {}; CH_SV.enh[ek] = (CH_SV.enh[ek] || 0) + en;   /* c1078: 스페셜은 덤 강화제 없음 */")
rep("""<div class="rv"><div class="g5">${got.map(([k, g], i) => `<div class="c5" style="--c:${CH_GR[g].col}">${chWpImg(k, g, 74)}""", """<div class="rv"><div class="g5${got.length > 5 ? ' g10' : ''}">${got.map(([k, g], i) => `<div class="c5" style="--c:${CH_GR[g].col}">${chWpImg(k, g, got.length > 5 ? 52 : 74)}""")
rep("""</div>`).join('')}</div><div class="ex5">${chEnhImg(ek, 34)}<span>${CH_ENH[ek].nm}</span><b>+${en}</b></div>""", """</div>`).join('')}</div>${en ? `<div class="ex5">${chEnhImg(ek, 34)}<span>${CH_ENH[ek].nm}</span><b>+${en}</b></div>` : ''}""")
rep("delay: 120 * CH_GC_N + 80, easing: 'ease-out', fill: 'backwards' }); }   /* c877 */", "delay: 120 * got.length + 80, easing: 'ease-out', fill: 'backwards' }); }   /* c877 */")
rep("if (mode === 'eqs') eqSheet(got); }; }, (120 * CH_GC_N + 350) * GK); };", "if (mode === 'eqs') eqSheet(got); }; }, (120 * got.length + 350) * GK); };")
# 뽑기 정보 — 확률표
rep("""      const o = swPop(`<div class="t">뽑기 정보</div>` +""", """      const o = swPop(`<div class="t">뽑기 정보</div>` + `<div class="gh">확률</div><table class="gt"><tr><td></td><td>일반 뽑기</td><td>스페셜</td></tr>${[0, 1, 2, 3, 4].map((i) => `<tr><td>${gr(i)}</td><td>${pct(CH_GC_P[i])}</td><td>${pct(CH_SP_P[i])}</td></tr>`).join('')}</table><div class="gl" style="font-size:12px;color:#9aa6b8;margin-top:6px">스페셜·한정 보급: 10회마다 전설 이상 · ${CH_SP_PITY}회 안에 신화 확정 (천장 공유)</div>` +""")
rep("@keyframes shpPop{", "#outg .gc2 .gsp{flex:none;margin-top:6px;padding:10px;border-radius:16px;background:linear-gradient(135deg,#3a2408,#1c1408);border:2px solid #ffb02e;box-shadow:0 0 14px rgba(255,176,46,.35)}#outg .gc2 .gsh{display:flex;align-items:baseline;justify-content:space-between;gap:8px;margin-bottom:8px}#outg .gc2 .gsh b{font:900 17px system-ui;color:#ffd34d}#outg .gc2 .gsh span{font:700 12px system-ui;color:#e8d2a8}#outg .gc2 .gsh em{font-style:normal;font-weight:900;color:#ffb02e}#outg .gc2 .gsb{display:flex;gap:8px}#outg .gc2 .spb{flex:1;display:flex;flex-direction:column;align-items:center;gap:2px;padding:9px 0;border:0;border-radius:12px;background:linear-gradient(#ffcf5a,#f08c12);box-shadow:0 4px 0 #8a4a06;color:#2b1400;font:900 17px system-ui}#outg .gc2 .spb small{display:flex;align-items:center;gap:3px;font:900 13px system-ui}#outg .gc2 .spb:disabled{filter:grayscale(1);opacity:.55}#outg .gcx .g5.g10{max-width:360px;gap:6px}#outg .gcx .g5.g10 .c5{width:66px;padding:5px 0}#outg .gcx .g5.g10 .rn5{font-size:10px}#outg .gcx .g5.g10 .rg5{font-size:11px}@keyframes shpPop{")
# 상점 — 뽑기권 칸 → 스페셜 뽑기 배너 · 패키지/광고에서 뽑기권 빼기
i = s.index("        `<div class=\"sl\">뽑기권<button class=\"go\""); j = s.index("        `<div class=\"sl\">카드 · 패스</div>` +", i)
rep(s[i:j], """        (() => { const S = shS(), lt = S.lto && S.lto.until > Date.now() ? S.lto : null; return lt ? `<div class="sl">기간 한정</div><div class="pk lto"><div class="pn2">스테이지 ${lt.st} 클리어 기념<small>남은 시간 <em class="ltm" data-lto="${lt.until}">${chHMS(lt.until - Date.now())}</em></small></div><div class="pr">${shIcons(SH_LTO.rw)}</div><button class="sb won" data-lto="1">₩${SH_LTO.won.toLocaleString('ko-KR')}</button></div>` : ''; })() +
        `<div class="sl">보급</div><div class="pk spk"><div class="pn2">한정 보급<small><span class="lki">${chLimK().map((k) => chWpImg(k, 2, 22)).join('')}</span> 픽업 · <em class="ltm" data-lt="1">${chHMS(chLimLeft())}</em></small></div><button class="sb gold" data-goeq="1">뽑기 ▶</button></div>` +
        `<div class="pk spk"><div class="pn2">스페셜 보급<small>고급 이상 확정 · 10회마다 전설 · ${CH_SP_PITY}회 안에 신화</small></div><button class="sb gold" data-goeq="1">뽑기 ▶</button></div>` +
        (() => { const S = shS(), n = chFundN(); return `<div class="pk cd2${S.fund ? ' on' : ''}"><div class="pn2">성장 기금<small>스테이지를 처음 깰 때마다 💎 (쉬움 30 · 보통 50 · 어려움 80)${S.fund ? ` · 받은 ${n.got}/${n.all}` : ` · 지금까지 깬 ${n.got}개 바로 지급`}</small></div>${S.fund ? '<button class="sb" disabled data-why="이미 구매했습니다">적용 중</button>' : `<button class="sb won" data-fund="1">₩12,000</button>`}</div>`; })() +
""")
rep("          if (d.tkb) {", "          if (false && d.tkb) {")
rep("const SH_AD = [ { id: 'atk', rw: { tk: 1 }, n: 1 }, { id: 'aen', rw: { en: 10 }, n: 3 },", "const SH_AD = [ { id: 'aen', rw: { en: 10 }, n: 3 },")
rep("rw: { tk: 3, gem: 60, genes: 1000, en: 30, enh: 30 } },", "rw: { gem: 90, genes: 1000, en: 30, enh: 30 } },")
rep("rw: { tk: 10, gem: 150, enh: 120, card: [1, 3] } },", "rw: { gem: 250, enh: 120, card: [1, 3] } },")
rep("rw: { tk: 3, gem: 50, en: 45, genes: 1500 } },", "rw: { gem: 80, en: 45, genes: 1500 } },")
rep("#outg[data-m=shop] .top .gmw,#outg[data-m=shop] .top .tkw,#outg[data-m=eqs] .top .tkw,", "#outg[data-m=shop] .top .gmw,")
rep("#outg .shp .pk.cd2.on{border-color:#ffd34d}", "#outg .shp .pk.cd2.on{border-color:#ffd34d}#outg .shp .pk.spk{background:linear-gradient(135deg,#3a2408,#1c1408);border-color:#ffb02e}#outg .shp .pk.spk .pn2{color:#ffd34d}")

rep("const k = CH_WP_K[Math.floor(Math.random() * CH_WP_K.length)]; chWpPut(k, gr); got.push([k, gr]);", "const KS = lim ? chLimK() : CH_WP_K, k = KS[Math.floor(Math.random() * KS.length)]; chWpPut(k, gr); got.push([k, gr]);   /* c1078: 한정 = 픽업 2종 */")
# 성장 기금 · 기간 한정 패키지
rep("    const SH_GEMX = [", """    const SH_LTO = { won: 3900, rw: { gem: 150, genes: 3000, enh: 40 } };   /* c1078: 스테이지 첫 클리어 뒤 3시간 한정 */
    const CH_FUND = { e: 30, n: 50, h: 80 }, chFundN = () => { let got = 0, all = 0; for (let st = 1; st <= 4; st++) for (const q of ['e', 'n', 'h']) { all++; if (CH_SV.clr[st + q]) got++; } return { got, all }; };   /* c1078: 성장 기금 */
    const SH_GEMX = [""")
rep("          if (d.goeq) { setMode('eqs'); return; }", """          if (d.goeq) { setMode('eqs'); return; }
          if (d.lto) { const lt = S.lto; if (!lt || lt.until <= Date.now()) return; shPay('클리어 기념 패키지', SH_LTO.won, `<div class="pr big">${shIcons(SH_LTO.rw, 26)}</div>`, () => { shS().lto = null; shGot(shGive(SH_LTO.rw)); }); return; }
          if (d.fund) { if (S.fund) return; shPay('성장 기금', 12000, `<small>스테이지를 처음 깰 때마다 보석<br>쉬움 30 · 보통 50 · 어려움 80</small>`, () => { const S2 = shS(); S2.fund = 1; let g = 0; for (const k in CH_SV.clr) if (CH_SV.clr[k] && CH_FUND[k.slice(-1)]) g += CH_FUND[k.slice(-1)]; shGot(g ? shGive({ gem: g }) : [], '성장 기금 적용!'); }); return; }""")
# 판 결과: 첫 클리어 → 성장 기금 보석 · 3시간 한정 패키지
rep("    if (CH_RUN && win && CH_SV.shop && CH_SV.shop.pass) {", """    if (CH_RUN && win && chFirstClr) { const S = CH_SV.shop = CH_SV.shop || { once: {} }; if (S.fund) { const fg = { e: 30, n: 50, h: 80 }[CH_DIF]; CH_SV.gem = (CH_SV.gem || 0) + fg; R.push(['📈', '성장 기금 · 💎+' + fg, 0, true]); } S.lto = { st: CH_STG, until: Date.now() + 3 * 3600e3 }; }   /* c1078 */
    if (CH_RUN && win && CH_SV.shop && CH_SV.shop.pass) {""")
rep("      if (!CH_SV.clr[key]) { chAnimKey =", "      if (!CH_SV.clr[key]) { chFirstClr = true; chAnimKey =")
rep("  function chRunResult(win) {", "  let chFirstClr = false;\n  function chRunResult(win) {")
# 남은 시간 매초 갱신
rep("    let gcBusy = false;", "    setInterval(() => { if (!ov.isConnected) return; for (const e of ov.querySelectorAll('.ltm')) e.textContent = chHMS(e.dataset.lto ? +e.dataset.lto - Date.now() : chLimLeft()); }, 1000);   /* c1078 */\n    let gcBusy = false;")
rep("@keyframes shpPop{", "#outg .gc2 .gsp.lim{background:linear-gradient(135deg,#2a0f3a,#170a24);border-color:#e07bff;box-shadow:0 0 14px rgba(224,123,255,.35)}#outg .gc2 .gsp.lim .gsh b{color:#f0b8ff}#outg .gc2 .gsp.lim .spb{background:linear-gradient(#f0a8ff,#b05ae6);box-shadow:0 4px 0 #5a2a8a}#outg .lki{display:inline-flex;gap:2px;vertical-align:middle}#outg .lki img{border-radius:5px}#outg .ltm{font-style:normal;font-weight:900;color:#ffd34d}#outg .shp .pk.lto{border-color:#ff4d6d;background:linear-gradient(135deg,#3a0f18,#1c0a10)}#outg .shp .pk.lto .pn2{color:#ff8aa0}#outg .gc2 .gsp+.gsp{margin-top:6px}@keyframes shpPop{")

pathlib.Path('c1078_patch.py').write_text('C1078_R = ' + repr(R) + '\n')
print(len(R))
