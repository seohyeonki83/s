import pathlib, re
s = pathlib.Path('c1078.mjs').read_text()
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

# c1079: 상점 · 재화 점검에서 나온 것 고침
#   1) 프리미엄 패스 보석 — 클리어마다 5 (상한 없음) → 클리어 · 소탕 하루 3번까지. 에너지 15개를 보석 9에 사서 3판 돌리면 보석 15가 돌아와 보석이 계속 불어났다
#   2) 스페셜 · 한정 보급 40 / 360 → 30 / 270 (탕탕 S급 보급 300 / 2,680의 1/10). 360일 때는 전부 초월까지 일반 뽑기보다 보석이 더 들었다
#   3) 보석 교환 · 광고 보상 — 소탕 한 번(에너지 5 = 유전자 400 · 강화제 19)에 견줘 터무니없이 비싸던 것 (강화제 10 = 보석 25 · 유전자 800 = 보석 20 · 일반 카드 5 = 보석 30)
#   4) 보석 묶음 · 월간 카드 = 탕탕의 1/10 (80 · 500 · 1,200 · 2,500 · 6,500 · 14,000 / 월 5,000)
#   5) 성장 기금 ₩12,000 → ₩5,900 (월간 카드보다 값어치가 낮았다) · 패키지 내용 손봄
#   6) 주 바뀜이 한국 시간으로 화요일 0시였고, 한정 보급 남은 시간은 월요일 09시에 0이 됐다 → 현지 월요일 0시
#   7) 기간 한정 패키지 — 첫 클리어 뒤 지도로 돌아오면 한 번 띄운다 · 상점 탭 빨간 점
rep("""  if (CH_SV.tk > 0) { CH_SV.gem = (CH_SV.gem || 0) + CH_SV.tk * 10; CH_SV.tk = 0; chSave(); }   /* c1078: 뽑기권 → 보석 */""",
    """  if (CH_SV.tk > 0) { CH_SV.gem = (CH_SV.gem || 0) + CH_SV.tk * 10; CH_SV.tk = 0; chSave(); }   /* c1078: 뽑기권 → 보석 */
  const CH_PASS_GEM = 5, CH_PASS_N = 3;   /* c1079: 프리미엄 패스 보석 — 클리어 · 소탕 한 번에 5, 하루 3번까지 */
  const chPassGem = () => { const S = CH_SV.shop; if (!S || !S.pass) return 0; const d = new Date().toDateString(); if (!S.pg || S.pg.d !== d) S.pg = { d, n: 0 }; if (S.pg.n >= CH_PASS_N) return 0; S.pg.n++; CH_SV.gem = (CH_SV.gem || 0) + CH_PASS_GEM; return CH_PASS_GEM; };
  const chDayN = () => { const d = new Date(); d.setHours(0, 0, 0, 0); return Math.round((d.getTime() - d.getTimezoneOffset() * 60000) / 864e5); };   /* c1079: 현지 날짜 번호 (0 = 1970-01-01 목요일) — 주는 현지 월요일 0시에 바뀐다 */""")

# 클리어 정산 — 패스: 보석은 하루 3번 · 판에서 주운 강화제도 +50% · 첫 클리어 표시는 판마다 다시
rep("""    if (chRunOver) return; chRunOver = true; paused = true; stopInput();
    const R = []; let add = 0;""", """    if (chRunOver) return; chRunOver = true; paused = true; stopInput(); chFirstClr = false;   /* c1079 */
    const R = []; let add = 0;""")
rep("""    if (CH_RUN && win && CH_SV.shop && CH_SV.shop.pass) { const pb = Math.round((chRunGenes + add) * 0.5); add += pb; CH_SV.gem = (CH_SV.gem || 0) + 5; R.push(['🎟️', '프리미엄 패스 +50% · 💎+5', pb, true]); }   /* c1076 */""",
    """    if (CH_RUN && win && CH_SV.shop && CH_SV.shop.pass) { const pb = Math.round((chRunGenes + add) * 0.5), pg = chPassGem(); add += pb;
      { let acc = 0, last = null; CH_SV.enh = CH_SV.enh || {}; for (const k of CH_ENH_K) { if (!chRunEnh[k]) continue; acc += chRunEnh[k] * 0.5; const b = Math.floor(acc + 1e-9); acc -= b; last = k; if (b) { CH_SV.enh[k] = (CH_SV.enh[k] || 0) + b; chRunEnh[k] += b; } } if (last && acc >= 0.5) { CH_SV.enh[last] = (CH_SV.enh[last] || 0) + 1; chRunEnh[last]++; } }   /* c1079: 판에서 주운 강화제도 +50% (소탕과 같게) */
      R.push(['🎟️', '프리미엄 패스 +50%' + (pg ? ' · 💎+' + pg : ''), pb, true]); }   /* c1079: 보석은 하루 3번까지 */   /* c1076 */""")

# 소탕 — 패스 보석 (하루 3번 안에서)
sub("CH_SV.en -= CH_EN_SW; CH_SV.genes += r.g;", "CH_SV.enh[k] = (CH_SV.enh[k] || 0) + got[k]; chSave();", "CH_SV.enh[k] = (CH_SV.enh[k] || 0) + got[k]; const pg = pz ? chPassGem() : 0 /* c1079 */; chSave();")
rep("""<div class="rg">${CH_GENE_I(22)}<b>+${r.g}</b></div><div class="re">""", """<div class="rg">${CH_GENE_I(22)}<b>+${r.g}</b>${pg ? `<span style="margin-left:14px;display:inline-flex;align-items:center;gap:4px">${CH_GEM_I(22)}<b>+${pg}</b></span>` : ''}</div><div class="re">""")

# 보석 묶음 — 탕탕 (80 · 500 · 1,200 · 2,500 · 6,500 · 14,000)의 1/10
rep("const CH_SHOP_GEM = [[8, 1200], [45, 6000], [100, 12000], [220, 25000], [560, 59000], [1200, 119000]];", "const CH_SHOP_GEM = [[8, 1200], [50, 6000], [120, 12000], [250, 25000], [650, 59000], [1400, 119000]];   /* c1079: 탕탕 묶음의 1/10 */")
rep("shWeek = () => { const d = new Date(); d.setHours(0, 0, 0, 0); return 'w' + Math.floor((d.getTime() / 864e5 + 3) / 7); };", "shWeek = () => 'w' + Math.floor((chDayN() + 3) / 7);   /* c1079: 현지 월요일 0시 */")

# 패키지
rep("rw: { gem: 90, genes: 1000, en: 30, enh: 30 } },", "rw: { gem: 90, genes: 2000, en: 30, enh: 60 } },")
rep("rw: { gem: 120, genes: 6000 } },", "rw: { gem: 150, genes: 10000 } },")
rep("rw: { gem: 250, enh: 120, card: [1, 3] } },", "rw: { gem: 250, enh: 300, card: [2, 1] } },   /* c1079: 전설 카드 1장 */")
rep("const SH_LTO = { won: 3900, rw: { gem: 150, genes: 3000, enh: 40 } };", "const SH_LTO = { won: 3900, rw: { gem: 150, genes: 3000, enh: 150 } };")
rep("const CH_FUND = { e: 30, n: 50, h: 80 }, chFundN", "const CH_FUND = { e: 30, n: 50, h: 80 }, CH_FUND_WON = 5900 /* c1079: 12,000 → 5,900 */, chFundN")

# 보석 교환 · 광고 — 소탕 한 번 (에너지 5 ≈ 보석 3 ~ 6 = 유전자 400 · 강화제 19)에 맞춘다. 일반 카드 5장 = 보석 30은 뽑기 (보석 10에 5장 + 강화제)보다 3배 비싸서 뺐다
rep("{ id: 'g1', rw: { genes: 800 }, gem: 20, n: 3 }, { id: 'g2', rw: { genes: 3000 }, gem: 60, n: 2 },", "{ id: 'g1', rw: { genes: 2000 }, gem: 20, n: 3 }, { id: 'g2', rw: { genes: 6500 }, gem: 60, n: 2 },")
rep("{ id: 'e1', rw: { enh: 10 }, gem: 25, n: 3 }, { id: 'c1', rw: { card: [0, 5] }, gem: 30, n: 2 } ];", "{ id: 'e1', rw: { enh: 100 }, gem: 15, n: 3 } ];   /* c1079 */")
rep("{ id: 'aenh', rw: { enh: 5 }, n: 2 }, { id: 'agene', rw: { genes: 400 }, n: 3 } ];", "{ id: 'aenh', rw: { enh: 30 }, n: 2 }, { id: 'agene', rw: { genes: 500 }, n: 3 } ];   /* c1079 */")

# 상점 탭 빨간 점 · 받은 뒤 갱신
rep("    const shTop = () => {", """    const shDot = () => { const S = shS(); return !S.day.free || !!(shMc() && S.mcC !== shDay()) || !!(S.life && S.lfC !== shDay()) || !!(S.lto && S.lto.until > Date.now()); };   /* c1079: 상점 탭 빨간 점 — 무료 보석 · 카드 보석을 아직 안 받았거나 기간 한정이 떠 있다 */
    const shDotUp = () => { const b = ov.querySelector('.bt .shb'); if (!b) return; const d = b.querySelector('.dot'), on = shDot(); if (on && !d) b.insertAdjacentHTML('beforeend', '<span class="bd2 dot"></span>'); else if (!on && d) d.remove(); };
    const shTop = () => { shDotUp();""")
rep("fill: 'backwards', easing: 'ease-out' }); shTop(); shopSheet(); };", "fill: 'backwards', easing: 'ease-out' }); shTop(); if (mode === 'shop') shopSheet(); };   /* c1079: 상점 밖 (기간 한정 창)에서 샀을 때는 상점을 열지 않는다 */")
rep("""data-shop="1"><span class="i">🏪</span>상점</button></div>`;""", """data-shop="1"><span class="i">🏪</span>상점${shDot() ? `<span class="bd2 dot"></span>` : ''}</button></div>`;""")

# 카드 · 패스 · 기금 글과 값
rep("card('mc', '월간 카드', 5900, '즉시 💎50 · 30일 동안 매일 💎10', mc, mcAct)", "card('mc', '월간 카드', 5900, '즉시 💎50 · 30일 동안 매일 💎15', mc, mcAct)")
rep("data-mcc=\"1\">${CH_GEM_I(16)}10 받기 · ${mc}일</button>", "data-mcc=\"1\">${CH_GEM_I(16)}15 받기 · ${mc}일</button>")
rep("'영구 · 클리어 · 소탕 보상 +50% · 클리어마다 💎5'", "'영구 · 클리어 · 소탕 보상 +50% · 하루 3번 💎5'")
rep("""<button class="sb won" data-fund="1">₩12,000</button>""", """<button class="sb won" data-fund="1">₩${CH_FUND_WON.toLocaleString('ko-KR')}</button>""")
rep("shPay('성장 기금', 12000,", "shPay('성장 기금', CH_FUND_WON,")
rep("`<div class=\"pr big\">${shIcons({ gem: 50 }, 26)}</div><small>30일 동안 매일 💎10</small>`, () => { const S2 = shS(); S2.mc = Math.max(Date.now(), S2.mc || 0) + 30 * 864e5; S2.mcC = shDay(); shGot(shGive({ gem: 60 })); });",
    "`<div class=\"pr big\">${shIcons({ gem: 50 }, 26)}</div><small>30일 동안 매일 💎15</small>`, () => { const S2 = shS(); S2.mc = Math.max(Date.now(), S2.mc || 0) + 30 * 864e5; S2.mcC = shDay(); shGot(shGive({ gem: 65 })); });")
rep("S.mcC = shDay(); shGot(shGive({ gem: 10 })); return; }", "S.mcC = shDay(); shGot(shGive({ gem: 15 })); return; }")
rep("`<small>영구 · 클리어 · 소탕 보상 +50%<br>클리어할 때마다 💎5</small>`", "`<small>영구 · 클리어 · 소탕 보상 +50%<br>클리어 · 소탕 💎5 (하루 3번)</small>`")

# 스페셜 · 한정 보급 값 · 주 바뀜
subs("const CH_GC_N = 5, CH_SP_P = [0, 90, 9.5, 0.5, 0]", [("CH_SP_COST = { 1: 40, 10: 360 }", "CH_SP_COST = { 1: 30, 10: 270 } /* c1079: 40 · 360 → 30 · 270 (탕탕 300 · 2,680의 1/10) */")])
subs("const chLimWk = () => {", [
    ("chLimWk = () => { const d = new Date(); d.setHours(0, 0, 0, 0); return Math.floor((d.getTime() / 864e5 + 3) / 7); }", "chLimWk = () => Math.floor((chDayN() + 3) / 7) /* c1079 */"),
    ("chLimLeft = () => { const d = new Date(); d.setHours(0, 0, 0, 0); const day = (d.getTime() / 864e5 + 3) % 7; return d.getTime() + (7 - day) * 864e5 - Date.now(); };", "chLimLeft = () => { const d = new Date(); d.setHours(0, 0, 0, 0); return d.getTime() + (7 - (chDayN() + 3) % 7) * 864e5 - Date.now(); };")])

# 기간 한정 창 — 첫 클리어 뒤 지도로 돌아오면 한 번
rep("""    let gcBusy = false;""", """    const ltoPop = () => { const lt = shS().lto; if (!lt || lt.until <= Date.now() || lt.seen || !ov.isConnected) return; lt.seen = 1; chSave(); shDotUp();   /* c1079: 기간 한정 — 상점을 열어야만 보이면 모르고 지나간다 */
      shPay(`스테이지 ${lt.st} 클리어 기념`, SH_LTO.won, `<div class="pr big">${shIcons(SH_LTO.rw, 26)}</div><small>기간 한정 · 남은 시간 <em class="ltm" data-lto="${lt.until}">${chHMS(lt.until - Date.now())}</em></small>`, () => { const L = shS().lto; if (!L || L.until <= Date.now()) return; shS().lto = null; shGot(shGive(SH_LTO.rw)); }); };
    let gcBusy = false;""")
rep("    draw(); document.body.appendChild(ov); fitMap();   /* c688:", "    draw(); document.body.appendChild(ov); fitMap(); if (!anim) setTimeout(ltoPop, 600);   /* c1079 */   /* c688:")
rep("mode = null; closeSheet(); { const m0 = ov.querySelector('.map'); draw(m0 ? m0.scrollLeft : 0); }", "mode = null; closeSheet(); { const m0 = ov.querySelector('.map'); draw(m0 ? m0.scrollLeft : 0); } setTimeout(ltoPop, 900);   /* c1079 */")

pathlib.Path('c1079_patch.py').write_text('C1079_R = ' + repr(R) + '\n')
print(len(R))
