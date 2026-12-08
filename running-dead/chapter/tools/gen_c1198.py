import pathlib
s = pathlib.Path('c1197.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
def cut(a, b, start=0):
    i = s.index(a, start); j = s.index(b, i + len(a)); return s[i:j]

# ── 1. 성장 규칙: 한 번 50 + 레벨 · 4번에 +1 · 셋 다 차면 레벨 +1
rep("  const CH_UP_COST = 20;   /* c615: 10 → 20 */\n  const chUpCost = (k) => CH_UP_COST;   /* c601:",
    "  const CH_UP_COST = 50 /* c1198: 한 번 50 (+ 레벨) */, CH_UP_N = 4 /* c1198: 4번 찍으면 +1 */;   /* c615: 10 → 20 */\n  const chUpCost = (k) => CH_UP_COST + chUpRound();   /* c1198: 레벨 (= 셋 다 채운 횟수)이 오를 때마다 +1 (50 · 51 · 52 …) */   /* c601:")
rep("  const chUpLv = (k) => Math.floor((CH_SV.up[k] || 0) / 10);", "  const chUpLv = (k) => Math.floor((CH_SV.up[k] || 0) / CH_UP_N);   /* c1198: 4칸 */")
a = "  const CH_UPK = { hp: 1 + CH_UP_K * chUpLv('hp'), ahp: 1 + CH_UP_K * chUpLv('ahp'), atk: 1 + CH_UP_K * chUpLv('atk') };\n"
rep(a, a + r'''  // ── c1198: 성장 레벨 보상 — 3레벨마다 하나 · 9레벨마다 스페셜 (보석은 스페셜에만) · 27레벨에 한 바퀴 · 81레벨마다 전설 무기
  const CH_LV_RW = 3;
  const chLvSp = (L) => L % 9 === 0;
  const chLvRw = (L) => { const c = Math.min(6, Math.floor((L - 1) / 27)), e = 20 + 5 * c /* 바퀴마다 강화제 +5 (최대 50) */, g = Math.round(3 * (CH_UP_COST + L) / 10) * 10 /* 그 레벨에서 세 번 찍을 만큼 */;
    return [{ enh: e }, { genes: g }, { gem: 10, enh: 2 * e }, { card: [0, 3] }, { enh: e }, { gem: 10, card: [0, 5] }, { genes: g }, { card: [0, 3] }, L % 81 === 0 ? { gem: 30, enh: 3 * e, card: [2, 1] } : { gem: 20, enh: 3 * e, card: [1, 1] }][(L / CH_LV_RW - 1) % 9]; };
  const chLvPend = () => Math.max(0, Math.floor(chUpRound() / CH_LV_RW) - Math.floor((CH_SV.lvR || 0) / CH_LV_RW));   // 도달했는데 아직 안 받은 보상 수
  const chTrCan = () => CH_TR_ON.some((k) => chTrG(k) < CH_TR_MAX && chTpLeft() >= chTrCost(chTrG(k)));   // 지금 찍을 수 있는 특성이 있다
  const chCardI = (g, w = 20) => { const G = CH_GR[g] || CH_GR[0]; return `<svg viewBox="0 0 24 24" width="${w}" height="${w}" style="display:block;flex:none"><rect x="3.5" y="1.5" width="17" height="21" rx="3.5" fill="${G.bg}" stroke="${G.col}" stroke-width="2.2"/><path d="M9.1 9.3a2.9 2.9 0 1 1 4.7 2.3c-1 .8-1.8 1.4-1.8 2.7" fill="none" stroke="${G.col}" stroke-width="2.3" stroke-linecap="round"/><circle cx="12" cy="18" r="1.4" fill="${G.col}"/></svg>`; };   // 무작위 무기 카드 (등급 색)
''')
a = "    o.gem = o.gem || 0; o.wp = o.wp || {};   /* c843: 보석 · 무기 보관함"
rep(a, "    if (!o.u4) { o.up = Object.assign({ hp: 0, ahp: 0, atk: 0 }, o.up || {}); for (const k of ['hp', 'ahp', 'atk']) { const v = o.up[k] || 0; o.genes = (o.genes || 0) + (v % 10) * 10; o.up[k] = Math.floor(v / 10) * 4; } o.u4 = 1; }   /* c1198: 성장 개편 (4칸에 +1) — 성장 수치는 그대로 · 채우다 만 칸은 유전자로 돌려준다 (한 칸 10) */\n" + a)

# ── 2. CSS
a = "border-top:0}#outg .bd.full .sh:has(.gs){padding-top:calc(58px + env(safe-area-inset-top,0px))}\n`;"
CSS = pathlib.Path('c1198_css.txt').read_text()
assert '`' not in CSS and '${' not in CSS
rep(a, a[:-2] + CSS + "`;")

# ── 3. 아래 탭: 성장 (점 = 받을 보상) · 특성 (점 = 찍을 수 있다)
old = cut("""<button class="ugb${mode === 'ug' ? ' on' : ''}" data-ug="1">""", "<button class=\"ugb ehb$")
rep(old, """<button class="ugb${mode === 'ug' ? ' on' : ''}" data-ug="1"><span class="i">💪</span>성장${chLvPend() > 0 ? `<span class="bd2 dot"></span>` : ''}</button><button class="ugb trb${mode === 'trs' ? ' on' : ''}" data-trs="1"><span class="i">${CH_TP_I(20)}</span>특성${chTrCan() ? `<span class="bd2 dot"></span>` : ''}</button>""")

# ── 4. 보상 주기: 종류 꼬리표 (날아갈 곳을 고르려고)
rep("L.push([CH_GEM_I(30), rw.gem]); }", "L.push([CH_GEM_I(30), rw.gem, 'gem']); }")
rep("L.push([CH_GENE_I(30), rw.genes]); }", "L.push([CH_GENE_I(30), rw.genes, 'genes']); }")
rep("L.push([chEnhImg(k, 30), got[k]]); } }", "L.push([chEnhImg(k, 30), got[k], 'enh']); } }")
rep("for (const k in got) L.push([chWpImg(k, g, 34), got[k]]); }", "for (const k in got) L.push([chWpImg(k, g, 34), got[k], 'card']); }")

# ── 5. 뽑기: 버튼 2개 (1번 · 5번) · 강화제 글 없음
old = cut("""`<div class="gcb"><button class="gci" data-gci="1" aria-label="뽑기 정보">""", "</button></div></div>`,") + "</button></div></div>`,"
rep(old, """`<div class="gcb g2"><button class="gci" data-gci="1" aria-label="뽑기 정보">${CH_MIS_MAG0}</button>${[1, 5].map((n) => `<button class="pull${n > 1 ? ' x5' : ''}" data-pull="${n}" ${!CH_GC_FREE && (CH_SV.gem || 0) < CH_GC_COST * n ? 'disabled data-why="보석이 부족합니다"' : ''}><span class="pt"><span>뽑기${n > 1 ? ' ×' + n : ''}</span><small>무기 ${CH_GC_N * n}장</small></span><span class="cost">${CH_GEM_I(18)}${CH_GC_FREE ? `<s>${CH_GC_COST * n}</s><b>무료</b>` : `<b>${CH_GC_COST * n}</b>`}</span></button>`).join('')}</div></div>`,   /* c1198: 5배 뽑기 */""")
rep("if (b.dataset.pull) { gcPull(); return; }", "if (b.dataset.pull) { gcPull(b.dataset.pull === '5' ? 'n5' : 'n'); return; }")
rep("if (gcBusy) return; const sp = kind !== 'n', lim = kind[0] === 'l', spN = sp ? +kind.slice(1) : 0, cost = sp ? CH_SP_COST[spN] : CH_GC_FREE ? 0 : CH_GC_COST; if",
    "if (gcBusy) return; const x5 = kind === 'n5' ? 5 : 1 /* c1198: 5배 뽑기 */, sp = kind !== 'n' && kind !== 'n5', lim = kind[0] === 'l', spN = sp ? +kind.slice(1) : 0, cost = sp ? CH_SP_COST[spN] : CH_GC_FREE ? 0 : CH_GC_COST * x5; if")
rep("for (let n = 0; n < (sp ? spN : CH_GC_N); n++) {", "for (let n = 0; n < (sp ? spN : CH_GC_N * x5); n++) {")
a = "CH_SV.enh = CH_SV.enh || {}; CH_SV.enh[ek] = (CH_SV.enh[ek] || 0) + en;"
rep(a, a + " const eg = { [ek]: en }; for (let i = 1; i < x5; i++) { const k2 = CH_EU_TABS[Math.floor(Math.random() * CH_EU_TABS.length)], n2 = 1 + Math.floor(Math.random() * 5); CH_SV.enh[k2] = (CH_SV.enh[k2] || 0) + n2; eg[k2] = (eg[k2] || 0) + n2; }   /* c1198: 5배 = 덤 강화제도 5번 */")
rep("""<div class="g5${got.length > 5 ? ' g10' : ''}">""", """<div class="g5${got.length > 10 ? ' g10 g25' : got.length > 5 ? ' g10' : ''}">""")
rep("chWpImg(k, g, got.length > 5 ? 52 : 74)", "chWpImg(k, g, got.length > 10 ? 46 : got.length > 5 ? 52 : 74)")
rep("""${en ? `<div class="ex5">${chEnhImg(ek, 34)}<span>${CH_ENH[ek].nm}</span><b>+${en}</b></div>` : ''}""",
    """${x5 > 1 ? `<div class="exw">${CH_EU_TABS.filter((k) => eg[k]).map((k) => `<div class="ex5">${chEnhImg(k, 26)}<b>+${eg[k]}</b></div>`).join('')}</div>` : en ? `<div class="ex5">${chEnhImg(ek, 34)}<span>${CH_ENH[ek].nm}</span><b>+${en}</b></div>` : ''}""")
rep("const GK = 2 / 3 /* c1070: 뽑기 연출 시간 2/3 */,", "const CD = got.length > 10 ? 50 : 120 /* c1198: 25장은 빠르게 */, GK = 2 / 3 /* c1070: 뽑기 연출 시간 2/3 */,")
rep("{ const e5 = rv.querySelector('.ex5'); if (e5) an(e5, [{ transform: 'translateY(14px)', opacity: 0 }, { transform: 'translateY(0)', opacity: 1 }], { duration: 380, delay: 120 * got.length + 80,",
    "{ const e5 = rv.querySelector('.exw') || rv.querySelector('.ex5'); if (e5) an(e5, [{ transform: 'translateY(14px)', opacity: 0 }, { transform: 'translateY(0)', opacity: 1 }], { duration: 380, delay: CD * got.length + 80,")
rep("{ duration: 480, delay: 120 * i, easing: 'cubic-bezier(.2,1.5,.4,1)', fill: 'backwards' }));", "{ duration: 480, delay: CD * i, easing: 'cubic-bezier(.2,1.5,.4,1)', fill: 'backwards' }));")
rep("}; }, (120 * got.length + 350) * GK); };", "}; }, (CD * got.length + 350) * GK); };")

# ── 6. 성장 화면 (레벨 보상 라인) · 특성은 따로 탭
old = cut("    const gsH = {};   /* c990:", "    const chWpnCap = (L) =>")
JS = pathlib.Path('c1198_up.txt').read_text()
rep(old, JS)

# ── 6a. 특성 설명 칸 = 늘 '시작 장비' 설명만큼의 높이 (안 보이는 자리잡이 한 벌) — 어느 특성을 골라도 줄이 안 움직이고 · 스크롤 없이 한 화면
rep("""gsOpen('t', `<div class="tr2"><div class="ds2"><div class="tx">${T.ds}</div>${de}<button class="mg" data-lv="1">${CH_MIS_MAG0}</button></div>""",
    """gsOpen('t', `<div class="tr2"><div class="ds2"><div class="dsc"><div class="tx">${T.ds}</div>${de}</div><div class="dsz" aria-hidden="true"><div class="tx">${CH_TR2.gear.ds}</div>${gearDe(chTrStep('gear'))}</div><button class="mg" data-lv="1">${CH_MIS_MAG0}</button></div>""")

# ── 6c. 탭을 옮길 때마다 아래 탭 빨간 점을 다시 본다 (성장 화면은 판을 다시 그리지 않으므로)
rep("const tabOn = () => { ov.dataset.m = mode || 'map';   /* c1043 */ for (const b of ov.querySelectorAll('.bt .ugb'))", "const tabOn = () => { ov.dataset.m = mode || 'map';   /* c1043 */ tabDots();   /* c1198 */ for (const b of ov.querySelectorAll('.bt .ugb'))")

# ── 6b. 특성 포인트가 날아갈 때 잠깐 보이는 숫자가 0 아래로 내려가지 않게
rep("const n1 = chTpLeft(); if (num) num.textContent = n1 - 1;", "const n1 = chTpLeft(); if (num) num.textContent = Math.max(0, n1 - 1);")

# ── 7. 분노 지속 강화 글 (c1189에서 기본이 3초로 바뀌었다 — 강화는 +0.5초씩)
rep("v: (L) => `지속 ${chEuF(5 + 0.5 * L)}초` },   /* c1025 */", "v: (L) => `지속 +${chEuF(0.5 * L)}초` },   /* c1198: 기본 3초 (판 안 강화로 6초까지) + 여기서 +0.5초씩 */   /* c1025 */")

pathlib.Path('c1198_patch.py').write_text('C1198_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
