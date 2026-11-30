import pathlib
s = pathlib.Path('c672.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b) if n == 1 else (a, b, n))
def line(anchor):                              # 그 글이 든 줄 전체 (한 줄뿐이어야 한다)
    assert s.count(anchor) == 1, (anchor[:90], s.count(anchor))
    i = s.index(anchor); a = s.rfind('\n', 0, i) + 1; b = s.find('\n', i); return s[a:b]
def subs(anchor, pairs):                       # 그 줄 안에서 여러 군데를 한 번에 (x → y)
    L = line(anchor); N = L
    for x, y in pairs:
        assert N.count(x) == 1, (anchor[:60], x[:80], N.count(x)); N = N.replace(x, y)
    rep(L, N)
def sub(anchor, x, y): subs(anchor, [(x, y)])
def cut(a, z):                                 # a로 시작해서 z 바로 앞까지 (둘 다 한 번뿐)
    assert s.count(a) == 1 and s.count(z) == 1, (a[:60], s.count(a), z[:60], s.count(z))
    i = s.index(a); j = s.index(z); assert i < j; return s[i:j]

# ══ c673-0: 강화제 정의 · 그림을 맨 앞(아웃게임보다 먼저)으로 옮긴다 — 아웃게임 강화제 탭이 그림을 쓴다 ══
ENH = cut("  // ── c672: 무기 강화제 5종 — 각성 가루 · 변이 가루 · 배터리 · 현금 · 폭발 가루 ──", "  const chEbDraw = (k, big) => (g, w, h) => {")
BITS = "  for (const k of CH_ENH_K) CH_BITS['eb_' + k] = CH_ENH[k].bits;\n"
assert ENH.count(BITS) == 1
rep(ENH, BITS)
ENH_TOP = ENH.replace(BITS, "") + r'''  const chEnhUrl = {};
  const chEnhImg = (k, px) => { if (!chEnhUrl[k]) { const c = document.createElement('canvas'); c.width = c.height = 96; chEnhDraw(c.getContext('2d'), k, 96); chEnhUrl[k] = c.toDataURL(); } return `<img src="${chEnhUrl[k]}" width="${px}" height="${px}" style="display:block;flex:none">`; };
  // ── c673: 강화제 강화 — 무기마다 2개씩 10가지, 각 10단계. 비용 = 그 무기의 강화제 10 · 11 · … · 19개 (한 가지 만렙에 145개)
  //   원래 있던 수치(유혹 · 감전 · 산성 시간 · 미는 힘 · 사거리 · 범위 공격 거리) = 0단계가 기본값, 단계마다 10분의 1씩 (chEuLin)
  //   새로 생기는 능력(기계 유혹 · 오작동 · 끈적임 · 회피) = 1단계가 최저값, 10단계가 최고값 (chEuNew). 모양은 1단계를 찍을 때만 바뀐다
  const chEu = (id) => Math.max(0, Math.min(10, (CH_SV.eu || {})[id] || 0));
  const chEuCost = (lv) => 10 + lv;
  const chEuLin = (id, a, b) => a + (b - a) * chEu(id) / 10;
  const chEuNew = (id, a, b) => { const L = chEu(id); return L ? a + (b - a) * (L - 1) / 9 : 0; };
  const chEuF = (v) => String(+(+v).toFixed(1));
  const CH_EU_TABS = ['cash', 'taser', 'bomb', 'awaken', 'mutate'];
  const chEuInj = (k, who) => [
    { id: k + '_mon', nm: '괴물화', look: '머리에 뿔이 돋음', ds: who + ' 덩치로 변하면 미는 힘이 세지고 차와 바리케이트도 밀어냅니다. 히드라로 변하면 사거리가 늘어납니다.', fx: (L) => `덩치 미는 힘 +${chEuF(0.3 * L)} · 히드라 사거리 ×${(1 + 0.05 * L).toFixed(2)}` },
    { id: k + '_mut', nm: '돌연변이화', look: '몸에 돌기가 돋음', ds: who + ' 덩치로 변하면 앞쪽 70도 안의 적을 한꺼번에 때립니다. 히드라로 변하면 공격을 일정 확률로 피합니다.', fx: (L) => L ? `덩치 범위 공격 거리 ×${(0.2 * L).toFixed(1)} · 히드라 회피 ${chEuF(5 + (L - 1) * 25 / 9)}%` : '범위 공격 · 회피 없음' },
  ];
  const CH_EU = {
    cash: [
      { id: 'cash_mach', nm: '기계 유혹', look: '현금에 비트코인이 섞임', ds: '기계(드론 · 사각 로봇 · 보스 차량)도 뿌린 것에 홀립니다.', fx: (L) => L ? `기계가 ${chEuF(1 + (L - 1) * 4 / 9)}초 동안 홀림` : '기계는 홀리지 않음' },
      { id: 'cash_str', nm: '강한 유혹', look: '뿌리는 양이 2배', ds: '인간이 더 오래 정신을 팔립니다. 기계가 홀리는 시간은 기계 유혹만 따릅니다.', fx: (L) => `유혹 ${chEuF(4 + 0.6 * L)}초` },
    ],
    taser: [
      { id: 'taser_dur', nm: '지속력', look: '전류가 노란색으로', ds: '감전이 오래갑니다. 강화하기 전에는 가는 흰색 전류가 나갑니다.', fx: (L) => `감전 ${chEuF(1 + 0.5 * L)}초` },
      { id: 'taser_mal', nm: '오작동', look: '맞은 자리에 파란 불꽃', ds: '테이저에 맞은 기계(드론 · 사각 로봇 · 터렛)가 일정 확률로 오작동해 한동안 인간을 공격합니다. 보스는 걸리지 않습니다.', fx: (L) => L ? `오작동 확률 ${chEuF(5 + (L - 1) * 20 / 9)}%` : '오작동 없음' },
    ],
    bomb: [
      { id: 'bomb_dur', nm: '지속력', look: '묻는 산성 덩어리가 2배로', ds: '적에게 묻은 산성이 오래갑니다.', fx: (L) => `산성 ${chEuF(4 + 0.3 * L)}초` },
      { id: 'bomb_stk', nm: '끈적임', look: '보라색 덩어리가 섞임', ds: '산성이 묻은 적의 모든 동작(이동 · 공격)이 느려집니다.', fx: (L) => L ? `산성 묻은 적 ${chEuF(10 + (L - 1) * 70 / 9)}% 느려짐` : '느려지지 않음' },
    ],
    awaken: chEuInj('awaken', '각성한 내가'),
    mutate: chEuInj('mutate', '변이한 동료가'),
  };
  const chEuCan = () => CH_EU_TABS.reduce((n, k) => n + CH_EU[k].filter((u) => chEu(u.id) < 10 && ((CH_SV.enh || {})[k] || 0) >= chEuCost(chEu(u.id))).length, 0);   // 지금 찍을 수 있는 강화 수
'''
rep("  const CH_TRD = [   // c668: fx(L)", ENH_TOP + "  const CH_TRD = [   // c668: fx(L)")
rep("  const chRunEnh = { awaken: 0, mutate: 0, taser: 0, cash: 0, bomb: 0 }, chEnhTexC = {}, chEnhUrl = {};", "  const chRunEnh = { awaken: 0, mutate: 0, taser: 0, cash: 0, bomb: 0 }, chEnhTexC = {};")
L_IMG = line("  const chEnhTex = (k) => chEnhTexC[k] || (chEnhTexC[k] = chTexOf(96, 96, (g) => chEnhDraw(g, k, 96)));")
# (c672의 chEnhImg 줄은 위로 옮겼으므로 지운다 — 같은 글이 위에도 들어가서 개수가 2가 되므로 앞뒤 줄을 붙여서 찾는다)
OLD_IMG = L_IMG + "\n" + "  const chEnhImg = (k, px) => { if (!chEnhUrl[k]) { const c = document.createElement('canvas'); c.width = c.height = 96; chEnhDraw(c.getContext('2d'), k, 96); chEnhUrl[k] = c.toDataURL(); } return `<img src=\"${chEnhUrl[k]}\" width=\"${px}\" height=\"${px}\" style=\"display:block;flex:none\">`; };\n"
rep(OLD_IMG, L_IMG + "\n")

# ══ c673-1: 저장 — 강화 단계 ══
rep("    o.enh = Object.assign({ awaken: 0, mutate: 0, taser: 0, cash: 0, bomb: 0 }, o.enh || {});   /* c672: 무기 강화제 보유량 */",
    "    o.enh = Object.assign({ awaken: 0, mutate: 0, taser: 0, cash: 0, bomb: 0 }, o.enh || {});   /* c672: 무기 강화제 보유량 */ o.eu = o.eu || {};   /* c673: 강화제 강화 단계 */")

# ══ c673-2: 아웃게임 — 강화제 탭 (아래 버튼 셋째) ══
CSS = ("#outg .bt{gap:6px}#outg .bt .ugb{width:min(120px,30.5vw);position:relative;font-size:17px;gap:5px;padding:13px 0}#outg .bt .ugb .i{font-size:19px;display:flex}#outg .ugb.trb{background:linear-gradient(#b36bff,#7a35d0);box-shadow:0 4px 0 #4a1d85}#outg .ugb.ehb{background:linear-gradient(#3fcf8e,#16935a);box-shadow:0 4px 0 #0b5a35}\n"
       "#outg .ehw{display:flex;gap:5px;margin:8px 0}#outg .ehw span{flex:1;min-width:0;display:flex;align-items:center;justify-content:center;gap:4px;background:#11161e;border:1px solid #2a3442;border-radius:10px;padding:5px 0;font:900 14px system-ui;color:#e8ecf2}#outg .ehw span.on{border-color:#5fd38f;box-shadow:0 0 8px rgba(95,211,143,.35)}\n"
       "#outg .eht{display:flex;gap:5px;margin:0 0 8px}#outg .eht button{flex:1;min-width:0;position:relative;display:flex;flex-direction:column;align-items:center;gap:3px;background:#1e2530;border:2px solid #2a3442;border-radius:12px;padding:7px 2px 6px;color:#c9d1dc;font:800 11px system-ui;white-space:nowrap}#outg .eht button.on{border-color:#5fd38f;background:#1c3328;color:#fff}#outg .eht button i{position:absolute;top:-5px;right:-4px;width:11px;height:11px;border-radius:50%;background:#ff3b5c;box-shadow:0 0 0 2px #161c25}\n"
       "#outg .ehn{display:flex;align-items:center;gap:5px;font:800 12px system-ui;color:#9aa6b8;margin:0 0 8px}#outg .ehn b{color:#fff}\n"
       "#outg .ehc{background:#1e2530;border:2px solid #2a3442;border-radius:14px;padding:11px 12px 12px;margin-bottom:8px}#outg .ehc .h{display:flex;align-items:baseline;justify-content:space-between}#outg .ehc .n1{font-weight:900;font-size:17px}#outg .ehc .lv{font:900 13px system-ui;color:#5fd38f;position:relative}\n"
       "#outg .ehc .g10{display:flex;gap:3px;margin:8px 0}#outg .ehc .g10 i{flex:1;height:12px;border-radius:3px;background:#0d1118;box-shadow:0 0 0 1px #343d4c}#outg .ehc .g10 i.on{background:#5fd38f;box-shadow:0 0 0 1px #5fd38f,0 0 6px rgba(95,211,143,.5)}\n"
       "#outg .ehc .dd{font-size:13px;line-height:1.5;color:#d9e1ec;font-weight:600;word-break:keep-all}#outg .ehc .de{margin-top:8px;background:#11161e;border-radius:12px;padding:7px 10px;font-size:13px;font-weight:700;color:#d9e1ec}#outg .ehc .de div{display:flex;gap:8px;margin:3px 0}#outg .ehc .de span{flex:none;width:30px;color:#8fa0b8;font-weight:900}#outg .ehc .de small{color:#8fa0b8;font-weight:800}#outg .ehc .de .lk{color:#ffd34d}\n"
       "#outg .ehc .up{display:flex;align-items:center;justify-content:center;gap:6px;width:100%;margin-top:10px;padding:12px 0;border-radius:14px;background:linear-gradient(#3fcf8e,#16935a);box-shadow:0 3px 0 #0b5a35;font-weight:900;font-size:16px;color:#fff}#outg .ehc .up:disabled{background:#3a4250;box-shadow:none;color:#8a93a3}#outg .ehc .mxb{margin-top:10px;text-align:center;font-weight:900;color:#5fd38f;font-size:16px;padding:8px 0}\n"
       "#outg .ehc.pop{animation:ehflash .7s ease-out}@keyframes ehflash{0%{border-color:#2a3442}25%{border-color:#5fd38f;box-shadow:0 0 18px rgba(95,211,143,.55)}100%{border-color:#2a3442}}")
rep("#outg .bt{gap:10px}#outg .bt .ugb{width:min(170px,43vw);position:relative}#outg .ugb.trb{background:linear-gradient(#b36bff,#7a35d0);box-shadow:0 4px 0 #4a1d85}", CSS)
subs('<button class="ugb" data-ug="1"><span class="i">💪</span>성장</button>',
     [("${CH_TP_I(24)}</span>특성${chTpLeft() > 0 ? `<span class=\"bd2\">${chTpLeft()}</span>` : ''}</button></div>`;",
       "${CH_TP_I(20)}</span>특성${chTpLeft() > 0 ? `<span class=\"bd2\">${chTpLeft()}</span>` : ''}</button><button class=\"ugb ehb\" data-ehs=\"1\"><span class=\"i\">${chEnhImg('taser', 20)}</span>강화제${chEuCan() > 0 ? `<span class=\"bd2\">${chEuCan()}</span>` : ''}</button></div>`;   /* c673: 강화제 탭 */")])
rep("      if (b.dataset.trs) { trSheet(); return; }   /* c592 */", "      if (b.dataset.trs) { trSheet(); return; }   /* c592 */\n      if (b.dataset.ehs) { ehSheet(); return; }   /* c673 */")
SHEET = r'''    let ehSel = 'cash';   // c673: 강화제 창 — 고른 무기
    const ehSheet = (pop) => {   // c673: 위 = 가진 강화제 5종 · 무기 탭 5개 · 아래 = 고른 무기의 강화 2개 (10칸 게이지 · 설명 · 모양 · 지금/다음 · 강화 버튼)
      const prev = sheet && sheet.querySelector('.sh'), keep = prev ? prev.scrollTop : 0, have = (k) => (CH_SV.enh || {})[k] || 0;
      const bar = `<div class="ehw">${CH_EU_TABS.map((k) => `<span class="${k === ehSel ? 'on' : ''}" data-h="${k}">${chEnhImg(k, 22)}<b>${have(k)}</b></span>`).join('')}</div>`;
      const tabs = `<div class="eht">${CH_EU_TABS.map((k) => { const n = CH_EU[k].filter((u) => chEu(u.id) < 10 && have(k) >= chEuCost(chEu(u.id))).length; return `<button class="${k === ehSel ? 'on' : ''}" data-ehw="${k}">${chEnhImg(k, 26)}<span>${CH_ENH[k].wp}</span>${n ? '<i></i>' : ''}</button>`; }).join('')}</div>`;
      const card = (u) => { const L = chEu(u.id), mx = L >= 10, c = chEuCost(L);
        return `<div class="ehc${pop === u.id ? ' pop' : ''}" data-u="${u.id}"><div class="h"><div class="n1">${u.nm}</div><div class="lv">${mx ? 'MAX' : L + ' / 10'}</div></div>` +
          `<div class="g10">${Array.from({ length: 10 }, (_, i) => `<i class="${i < L ? 'on' : ''}"></i>`).join('')}</div><div class="dd">${u.ds}</div>` +
          `<div class="de"><div><span>모양</span><b class="${L ? '' : 'lk'}" style="font-weight:700">${u.look}${L ? '' : ' <small>· 1단계를 찍으면 바뀜</small>'}</b></div><div><span>지금</span>${u.fx(L)}</div>${mx ? '' : `<div><span>다음</span>${u.fx(L + 1)}</div>`}</div>` +
          (mx ? `<div class="mxb">MAX</div>` : `<button class="up" data-eu="${u.id}" ${have(ehSel) >= c ? '' : 'disabled'}>강화 · ${chEnhImg(ehSel, 20)} ${c}</button>`) + `</div>`; };
      openSheet(`<div class="hd"><div><div class="t2">강화제</div></div><button class="x">✕</button></div><div class="ds">판 안에서 주운 강화제로 무기를 영구히 강화합니다. 강화제 박스와 수송차에서 나옵니다.</div>` + bar + tabs +
        `<div class="ehn">${chEnhImg(ehSel, 18)}<span>${CH_ENH[ehSel].nm} <b>${have(ehSel)}</b>개 · ${CH_ENH[ehSel].wp} 강화에 씁니다</span></div>` + CH_EU[ehSel].map(card).join(''),
        (b) => { if (b.dataset.ehw) { ehSel = b.dataset.ehw; ehSheet(); return; }
          const id = b.dataset.eu; if (!id) return; const L = chEu(id), c = chEuCost(L); if (L >= 10 || have(ehSel) < c) return;
          CH_SV.enh[ehSel] = have(ehSel) - c; CH_SV.eu[id] = L + 1; chSave(); { const m = ov.querySelector('.map'); draw(m ? m.scrollLeft : 0); } ehSheet(id); });
      const t = sheet && sheet.querySelector('.sh'); if (t) t.scrollTop = keep;
      if (pop && sheet) {   // 강화 연출 — 방금 찬 칸이 톡 · 단계 숫자가 팡 하고 '+1'
        const cd = sheet.querySelector('.ehc.pop'), L = chEu(pop), c1 = cd && cd.querySelectorAll('.g10 i')[L - 1], lv = cd && cd.querySelector('.lv');
        if (c1 && c1.animate) c1.animate([{ transform: 'scale(2.2)', filter: 'brightness(2.2)' }, { transform: 'scale(1)', filter: 'brightness(1)' }], { duration: 300, easing: 'ease-out' });
        if (lv && lv.animate) { lv.style.transformOrigin = 'right center'; lv.animate([{ transform: 'scale(1)', color: '#5fd38f' }, { transform: 'scale(1.9)', color: '#ffd34d', offset: 0.35 }, { transform: 'scale(1)', color: '#5fd38f' }], { duration: 650, easing: 'cubic-bezier(.2,1.6,.4,1)' });
          const fl = document.createElement('span'); fl.textContent = L === 1 ? '모양 변화!' : '+1'; fl.style.cssText = 'position:absolute;right:0;top:-4px;font:900 ' + (L === 1 ? 15 : 22) + 'px system-ui;color:#ffd34d;text-shadow:0 0 10px rgba(255,211,77,.85);pointer-events:none;white-space:nowrap'; lv.appendChild(fl);
          if (fl.animate) fl.animate([{ transform: 'translateY(6px) scale(.4)', opacity: 0 }, { transform: 'translateY(-14px) scale(1.25)', opacity: 1, offset: 0.25 }, { transform: 'translateY(-20px) scale(1)', opacity: 1, offset: 0.7 }, { transform: 'translateY(-36px) scale(1)', opacity: 0 }], { duration: 1100, easing: 'ease-out', fill: 'forwards' }); setTimeout(() => fl.remove(), 1150); }
        const hv = sheet.querySelector('.ehw span.on b'); if (hv && hv.animate) hv.animate([{ transform: 'scale(1.6)', color: '#ff8a8a' }, { transform: 'scale(1)', color: '#e8ecf2' }], { duration: 450, easing: 'ease-out' });
      }
    };
'''
rep("    const tutSheet = () => {   // c520: 튜토리얼 상세", SHEET + "    const tutSheet = () => {   // c520: 튜토리얼 상세")

# ══ c673-3: 판 안 강화 — 무기마다 한 가지만 10단계 ══
# 자폭 범위 1.7칸 · 0.3칸씩 (10단계 4.7칸)
sub("const R = 1.7 + 0.5 * chLvB('bomb') + 0.085 * chTrait('bomb');", "const R = 1.7 + 0.5 * chLvB('bomb') + 0.085 * chTrait('bomb');", "const R = 1.7 + (CHAPTER ? 0.3 * Math.min(10, lv('bomb')) : 0.5 * chLvB('bomb')) + 0.085 * chTrait('bomb');   /* c673: 1.7칸 · 0.3칸씩 · 10단계 4.7칸 */")
# 변이 유지 시간 · 각성 최대 게이지 5초 · 2.3초씩 (10단계 28초) · 변이 주사 장탄 3 고정
rep("  const MUT_T = () => CH_MUT_TT[chLvB('mutate')];", "  const chMutT10 = (n) => 5 + 2.3 * Math.max(0, Math.min(10, n));   // c673: 변이 · 각성 시간 — 5초 · 2.3초씩 (10단계 28초)\n  const MUT_T = () => CHAPTER ? chMutT10(lv('mutate')) : CH_MUT_TT[chLvB('mutate')];")
rep("  const itemMax = (k) => k === 'mutate' ? CH_WV('mutN', chLvB('mutate'))", "  const itemMax = (k) => k === 'mutate' ? (CHAPTER ? 3   /* c673: 장탄 3 고정 */ : CH_WV('mutN', chLvB('mutate')))")
rep("  const chAccMax = () => CH_MUT_TT[chLvB('awaken')];", "  const chAccMax = () => CHAPTER ? chMutT10(lv('awaken')) : CH_MUT_TT[chLvB('awaken')];")
subs("else if (it.kind === 'awaken') { it.el.style.setProperty('--p', Math.round(it.acc / 25 * 100));", [("Math.round(it.acc / 25 * 100)", "Math.round(it.acc / 28 * 100)   /* c673: 눈금 = 28초 */"), ("const m = chAccMax() / 25 * 100", "const m = chAccMax() / 28 * 100")])
# 현금 알아채는 거리 12.4칸 · 0.92칸씩 (10단계 21.6칸)
sub("const cashK = () => CHAPTER ? 1.2 * 1.15 * 1.25", "* chCashStep(Math.min(5, lv('cash')))", "* (1 + (1.1 * chCashStep(5) - 1) / 10 * Math.min(10, lv('cash')))   /* c673: 옛 5단계 거리의 1.1배까지 10등분 */")
# 유혹 시간 = 강한 유혹 (4초 → 10초) · 뿌리는 양 2배 · 비트코인 섞임 · 기계 유혹
rep("CH_WV('cashT', chLvB('cash')) * chLingK() * chDiaK()", "chEuLin('cash_str', 4, 10) * chLingK()", 2)
sub("for (let i = 0; i < CASH_N; i++) {      // v237", "for (let i = 0; i < CASH_N; i++) {", "for (let i = 0, cn = CASH_N * (CHAPTER && chEu('cash_str') ? 2 : 1)   /* c673: 강한 유혹 — 2배로 뿌린다 */; i < cn; i++) {")
rep("  function chCashMesh() {\n    if (chRedR('cash')) {", "  let chBtcSeq = false;\n  function chCashMesh() {\n    if (chEu('cash_mach') && (chBtcSeq = !chBtcSeq)) {   /* c673: 기계 유혹 — 둘에 하나는 비트코인 */")
sub("const red = chRedR('cash') > 0, O = chItem0.cash", "const red = chRedR('cash') > 0,", "const red = false   /* c673: 버튼은 늘 현금 */,")
sub("if (CHAPTER && chRedR('cash')) { chDiaCars(fresh); chGoldMachines(fresh); }", "if (CHAPTER && chRedR('cash')) { chDiaCars(fresh); chGoldMachines(fresh); }", "if (CHAPTER && chEu('cash_mach')) chGoldMachines(fresh);   /* c673: 기계 유혹 (차에서 내려 뛰어오는 것은 없앰) */")
sub("const r = chRedR('cash'); if (!r) return; const TM = r * chLingK();", "const r = chRedR('cash'); if (!r) return; const TM = r * chLingK();", "const r = chEuNew('cash_mach', 1, 5); if (!r) return; const TM = r * chLingK();   /* c673: 1초 ~ 5초 */")
# 테이저 — 명수 1 + 0.5씩 (0.5 = 한 명 더, 감전 시간 절반) · 감전 시간 = 지속력 · 오작동
sub("const hit = cand.slice(0, CH_WV('taserN', lv('taser')));", "const hit = cand.slice(0, CH_WV('taserN', lv('taser')));",
    "const tzN = CHAPTER ? 1 + 0.5 * Math.min(10, lv('taser')) : CH_WV('taserN', lv('taser')), hit = cand.slice(0, Math.ceil(tzN)), tzHalf = tzN % 1 && hit.length === Math.ceil(tzN) ? hit[hit.length - 1].c : null;   /* c673: 1명 · 0.5명씩 (10단계 6명) — 0.5 = 맨 끝 한 명은 감전 시간 절반 */")
subs("for (const { c } of hit) { if (chTaserDmg(c)) { zaps.push({ to: c, t: 0.45 }); continue; }",
     [("for (const { c } of hit) { if (chTaserDmg(c))", "for (const { c } of hit) { chTzK = c === tzHalf ? 0.5 : 1; if (chTaserDmg(c))"), ("if (chRedR('taser')) { const f = puff(", "if (chEu('taser_mal')) { const f = puff(")])
rep("      if (!hit.length) zaps.push({ to: null, t: 0.2 });", "      chTzK = 1; if (tzHalf) for (const zp of zaps) if (zp.to === tzHalf) zp.h = true;   /* c673: 절반 대상은 번개도 가늘게 */\n      if (!hit.length) zaps.push({ to: null, t: 0.2 });")
L_TT = line("const r = chBrR('taser', 'chain'), T = (CH_WV('taserT', lv('taser')) + 0.3 * r) * chLingK();")
rep("  function chTaserT(e) {                       // c431: 테이저 감전 시간 (전이 감전이면 +0.3초씩 · 숙주로 등록)\n" + L_TT,
    "  let chTzK = 1;   // c673: 지금 대상의 감전 시간 배율 (절반 대상 0.5)\n  function chTaserT(e) {                       // c673: 테이저 감전 시간 = 지속력 강화 (1초 → 6초) · 잔류제\n    const r = 0, T = (CHAPTER ? chEuLin('taser_dur', 1, 6) : CH_WV('taserT', lv('taser'))) * chLingK() * chTzK;")
subs("const r = chRedR('taser'); if (!r || c.tank || c.boss || c.mad || !(c.drone || c.robot)) return false;",
     [("const r = chRedR('taser'); if (!r || c.tank || c.boss || c.mad", "const r = chEuNew('taser_mal', 0.05, 0.25); if (!r || c.tank || c.boss || c.bBoss || c.mad")])
rep("    if (Math.random() >= 0.25 + 0.05 * (r - 1)) return false;", "    if (Math.random() >= r) return false;   /* c673: 5% ~ 25% (보스 제외) */")
L_TL = line("const red = chRedR('taser') > 0, O = chItem0.taser")
L_TL2 = line("ITEM.taser.col = red ? '#4aa8ff' : O.col; ITEM.taser.icon = red ? O.icon.replace('#ffd23a', '#4aa8ff') : O.icon;")
rep(L_TL + "\n" + L_TL2,
    "    const red = chEu('taser_dur') > 0, O = chItem0.taser || (chItem0.taser = { name: ITEM.taser.name, icon: ITEM.taser.icon, col: ITEM.taser.col });   /* c673: 기본 = 흰색 · 지속력을 찍으면 노랑 */\n"
    "    ITEM.taser.col = red ? O.col : '#e8eef5'; ITEM.taser.icon = red ? O.icon : O.icon.split('#ffd23a').join('#f2f6fb');")
L_Z1 = line("smellCtx.lineWidth = 7; smellCtx.strokeStyle = 'rgba(40, 150, 255, 0.85)'; smellCtx.stroke();")
L_Z2 = line("smellCtx.lineWidth = 2.5; smellCtx.strokeStyle = '#ffffff'; smellCtx.stroke();")
rep(L_Z1 + "\n" + L_Z2,
    "      { const ty = !CHAPTER ? 2 : chEu('taser_dur') ? 1 : 0, hk = zp.h ? 0.6 : 1;   /* c673: 기본 = 가는 흰색 · 지속력 = 노랑 (절반 대상은 더 가늘게) */\n"
    "        smellCtx.lineWidth = (ty ? 7 : 3.4) * hk; smellCtx.strokeStyle = ty === 2 ? 'rgba(40, 150, 255, 0.85)' : ty ? 'rgba(255, 200, 30, 0.9)' : 'rgba(255, 255, 255, 0.4)'; smellCtx.stroke();\n"
    "        smellCtx.lineWidth = (ty ? 2.5 : 1.5) * hk; smellCtx.strokeStyle = ty === 1 ? '#fff6c8' : '#ffffff'; smellCtx.stroke(); }")
# 자폭 산성 — 시간 = 지속력 (4초 → 7초) · 덩어리 크기 (기본 절반 · 지속력을 찍으면 지금 크기) · 끈적임 (보라 덩어리 섞임 · 10% ~ 80%)
rep("((4 + 0.6 * chLvB('bomb'))) * chLingK()", "chGooT()", 4)
rep("  function gooOn(c, T) {", "  const chGooT = () => (CHAPTER ? chEuLin('bomb_dur', 4, 7) : 4 + 0.6 * chLvB('bomb')) * chLingK();   // c673: 자폭 산성 시간 = 지속력 강화 (4초 → 7초) · 잔류제\n"
    "  const chGooSz = () => CHAPTER && !chEu('bomb_dur') ? 0.5 : 1;   // c673: 묻는 덩어리 — 기본은 절반 크기, 지속력을 찍으면 2배 (원래 크기)\n"
    "  const gooPuMat = new THREE.SpriteMaterial({ map: flashTex, color: 0xb24dff, transparent: true, depthTest: false, depthWrite: false });   // c673: 끈적임 — 보라 덩어리\n"
    "  const chGooM = (i) => CHAPTER && chEu('bomb_stk') && i === 1 ? gooPuMat : gooMat;   // 셋 중 하나는 보라\n"
    "  function gooOn(c, T) {")
sub("for (const [ox, oy, sc] of [[0.18, 0.12, 0.42], [-0.16, -0.08, 0.32], [0.05, -0.22, 0.26]]) { const s = new THREE.Sprite(gooMat);",
    "for (const [ox, oy, sc] of [[0.18, 0.12, 0.42], [-0.16, -0.08, 0.32], [0.05, -0.22, 0.26]]) { const s = new THREE.Sprite(gooMat); s.position.set(ox, oy, 0.02); s.scale.setScalar(sc);",
    "for (const [gi, [ox, oy, sc]] of [[0.18, 0.12, 0.42], [-0.16, -0.08, 0.32], [0.05, -0.22, 0.26]].entries()) { const s = new THREE.Sprite(chGooM(gi)); s.position.set(ox, oy, 0.02); s.scale.setScalar(sc * chGooSz());")
sub("for (const [ox, oz, sc] of [[0.3, 0.1, 0.5], [-0.35, -0.12, 0.4], [0, 0.2, 0.34]]) { const s = new THREE.Sprite(gooMat);",
    "for (const [ox, oz, sc] of [[0.3, 0.1, 0.5], [-0.35, -0.12, 0.4], [0, 0.2, 0.34]]) { const s = new THREE.Sprite(gooMat); s.position.set(ox, 0.3, oz); s.scale.setScalar(sc);",
    "for (const [gi, [ox, oz, sc]] of [[0.3, 0.1, 0.5], [-0.35, -0.12, 0.4], [0, 0.2, 0.34]].entries()) { const s = new THREE.Sprite(chGooM(gi)); s.position.set(ox, 0.3, oz); s.scale.setScalar(sc * chGooSz());")
sub("const g = new THREE.Group(), mat = want === 'goo' ? gooMat : chAcidMat; for (const [ox, oy, sc] of",
    "for (const [ox, oy, sc] of [[0.2, 0.1, 0.34], [-0.18, -0.06, 0.28], [0.04, -0.22, 0.24], [-0.06, 0.22, 0.2]]) { const s = new THREE.Sprite(mat); s.position.set(ox, oy, 0.02); s.scale.setScalar(sc);",
    "for (const [gi, [ox, oy, sc]] of [[0.2, 0.1, 0.34], [-0.18, -0.06, 0.28], [0.04, -0.22, 0.24], [-0.06, 0.22, 0.2]].entries()) { const s = new THREE.Sprite(want === 'goo' ? chGooM(gi) : mat); s.position.set(ox, oy, 0.02); s.scale.setScalar(sc * (want === 'goo' ? chGooSz() : 1));")
sub("const PU = CHAPTER && chRedR('bomb') > 0;   // c502", "const PU = CHAPTER && chRedR('bomb') > 0;", "const PU = false, PX = CHAPTER && chEu('bomb_stk') > 0;   /* c673: 끈적임 — 튀는 덩어리에 보라가 섞인다 (섬광 · 연기는 그대로 녹색) */")
sub("const f = puff(x, 0.3, zz, PU ? (i % 2 ? 0xb24dff : 0xd58cff) : i % 2 ? 0x3f8f2a : 0x6fcf3f,", "PU ? (i % 2 ? 0xb24dff : 0xd58cff) : i % 2 ? 0x3f8f2a : 0x6fcf3f,", "PX && i % 3 === 0 ? 0xb24dff : i % 2 ? 0x3f8f2a : 0x6fcf3f,")
sub("const red = chRedR('bomb') > 0, O = chItem0.bomb", "const red = chRedR('bomb') > 0,", "const red = false   /* c673: 버튼 · 기본 산성은 늘 녹색 (보라는 섞이는 덩어리만) */,")
sub("CHAPTER && chRedR('bomb') ? 0xd9b3f2 : 0xa9c28a, 0.12, 0.42, 0.9,", "CHAPTER && chRedR('bomb') ? 0xd9b3f2 : 0xa9c28a,", "0xa9c28a,")
rep("  const chStickyK = () => 1 - 0.15 * chRedR('bomb');", "  const chStickyK = () => 1 - (CHAPTER ? chEuNew('bomb_stk', 0.10, 0.80) : 0);   /* c673: 끈적임 강화 — 10% ~ 80% 느리게 */")
# 주사 — 괴물화 (덩치 힘 +0.3씩 · 히드라 사거리 +5%씩 · 뿔) · 돌연변이화 (덩치 범위 공격 앞쪽 70도 · 거리 0.2배씩 / 히드라 회피 5% ~ 30% · 돌기)
L_MB = line("function chMB(z) { if (!CHAPTER || !z) return null; const k = z === me ? 'awaken' : 'mutate', r = chRedR(k); return r ? { id: 'monster', r } : null; }")
rep(L_MB, "  const chEuZ = (z, u) => chEu((z === me ? 'awaken' : 'mutate') + u);   // c673: 그 좀비가 받는 주사 강화 단계 (나 = 각성 주사 · 동료와 맵 변이 = 변이 주사)\n"
    "  function chMB(z) { if (!CHAPTER || !z) return null; const r = chEuZ(z, '_mon'); return r ? { id: 'monster', r } : null; }   /* c673: 괴물화 1단계부터 괴물 (r = 1 ~ 10) */")
L_AF = line("function chArmF(z) { const B = chMB(z); return (7 + (B && B.id === 'monster' ? 7 * B.r / 5 * chMutK() : 0)")
rep(L_AF, "  function chArmF(z) { return (7 + (CHAPTER && z ? 0.3 * chEuZ(z, '_mon') : 0) + (z === me ? chStrB() : 0)) * (z.bombing ? 3 : 1); }   // c673: 덩치 미는 힘 7 · 괴물화 +0.3씩 (10단계 +3) · 나는 괴력이 더해진다 · 자폭 중 3배")
L_HK = line("function chHydK(z) { const B = chMB(z); return B && B.id === 'monster' ? 1 + B.r / 5 * chMutK() : 1;")
rep(L_HK, "  function chHydK(z) { return CHAPTER && z ? 1 + 0.05 * chEuZ(z, '_mon') : 1; }   // c673: 히드라 사거리 — 괴물화 +5%씩 (10단계 1.5배)")
L_SK = line("function chSplK(z) { const B = chMB(z); return B && B.id === 'monster' ? (0.5 + 0.25 * (B.r - 1)) * chMutK() : 0;")
rep(L_SK, "  function chSplK(z) { return CHAPTER && z ? 0.2 * chEuZ(z, '_mut') : 0; }   // c673: 덩치 범위 공격 거리 — 돌연변이화 0.2배씩 (10단계 2배)")
sub("if (z.mut === 'armor') { n += 2; const B = chMB(z); if (B && B.id === 'monster') n += B.r; }", "n += B.r; }", "n += B.r / 2;   /* c673: 괴물화 10단계에 +5 (전 빨간 별 5개와 같다) */ }")
subs("if (a.mut === 'armor' && (!CHAPTER || chMonster(a)) && (v.kind === 'citizen' ||", [("if (a.mut === 'armor' && (!CHAPTER || chMonster(a)) && (v.kind === 'citizen' ||", "if (a.mut === 'armor' && (!CHAPTER || chSplK(a) > 0)   /* c673: 범위 공격 = 돌연변이화 */ && (v.kind === 'citizen' ||")])
sub("(dx * fx + dz * fz) / (d * fl) < Math.cos((CHAPTER ? 75 : 45) * Math.PI / 180)) continue;", "Math.cos((CHAPTER ? 75 : 45) * Math.PI / 180)", "Math.cos((CHAPTER ? 35 : 45) * Math.PI / 180)   /* c673: 앞쪽 70도 고정 */")
sub("* (CHAPTER ? (chMonster(a) ? 1 : 0.5) : 0.3));   /* c430: 괴물은 범위 피해 100% */", "* (CHAPTER ? (chMonster(a) ? 1 : 0.5) : 0.3));", "* (CHAPTER ? 1 : 0.3));")
sub("if (CHAPTER && v && v.mut === 'hydra' && isZombie(v) && chTrait('mut') && a && !isZombie(a) && Math.random() < chDodgeP())", "chTrait('mut') && a && !isZombie(a) && Math.random() < chDodgeP())", "a && !isZombie(a) && Math.random() < chEuNew((v === me ? 'awaken' : 'mutate') + '_mut', 0.05, 0.30)   /* c673: 돌연변이화 — 히드라 회피 5% ~ 30% */)")
# 모양 — 돌기 (돌연변이화 1단계부터)
rep("    const horn = !!B;   // c448: 괴물 = 뿔 · c453: 흡수도",
    "    const horn = !!B;   // c448: 괴물 = 뿔 · c453: 흡수도\n"
    "    const bump = !!z.mut && chEuZ(z, '_mut') > 0;   // c673: 돌연변이화 = 몸 둘레 돌기\n"
    "    if (bump && !z.brBump) { const g = new THREE.Group(), tri = (a, r0, r1, w, mat, zz) => { const sh = new THREE.Shape(); sh.moveTo(Math.cos(a - w) * r0, Math.sin(a - w) * r0); sh.lineTo(Math.cos(a + w) * r0, Math.sin(a + w) * r0); sh.lineTo(Math.cos(a) * r1, Math.sin(a) * r1); sh.closePath(); const m = new THREE.Mesh(new THREE.ShapeGeometry(sh), mat); m.renderOrder = 1; m.position.z = zz; g.add(m); };\n"
    "      for (const dg of [150, 186, 222, 258, 294, 330, 6, 34]) { const a = dg * Math.PI / 180; tri(a, RADIUS * 0.86, RADIUS * 1.36, 0.2, chBumpMatD, 0.012); tri(a, RADIUS * 0.9, RADIUS * 1.26, 0.14, chBumpMat, 0.016); }\n"
    "      z.mesh.add(g); z.brBump = g; }\n"
    "    else if (!bump && z.brBump) { z.mesh.remove(z.brBump); z.brBump = null; }")
rep("  function chMutLook(z) {                      // c430: 괴물 = 빨간 후광",
    "  const chBumpMat = new THREE.MeshBasicMaterial({ color: 0xf2e8c4, transparent: true, depthTest: false, depthWrite: false, side: THREE.DoubleSide }), chBumpMatD = new THREE.MeshBasicMaterial({ color: 0x3a2c18, transparent: true, depthTest: false, depthWrite: false, side: THREE.DoubleSide });   // c673: 돌연변이 돌기 (뼈색 · 어두운 테두리)\n"
    "  function chMutLook(z) {                      // c430: 괴물 = 빨간 후광")
sub("if (z.mut || z.brHalo || z.brHorn) chMutLook(z);", "if (z.mut || z.brHalo || z.brHorn) chMutLook(z);", "if (z.mut || z.brHalo || z.brHorn || z.brBump) chMutLook(z);")

# ══ c673-4: 설명 글 · 수치 표시 ══
L_SB = line("bomb: (n) => `터지는 범위 ${+(1.7 + 0.5 * Math.min(5, n) + 0.085 * chTrait('bomb')).toFixed(1)}칸 · 산성")
L_SM = line("mutate: (n) => `주사 ${CH_WV('mutN', n)}개 · 변이 ${CH_MUT_TT[Math.min(5, n)]}초`")
L_ST = line("taser: (n) => `한 번에 ${CH_WV('taserN', n)}명 · ${CH_WV('taserT', n)}초 감전 · 장탄 3`")
L_SA = line("awaken: (n) => `최대 사용 시간 ${CH_MUT_TT[Math.min(5, n)]}초 · 가득 차는 데 40초`")
L_SC = line("cash: (n) => `유혹 ${CH_WV('cashT', Math.min(5, n))}초 · 알아채는 거리")
rep(L_SB, "    bomb: (n) => `터지는 범위 ${chEuF(1.7 + 0.3 * n + 0.085 * chTrait('bomb'))}칸`,   /* c673: 판 안에서는 범위만 큰다 (나머지는 강화제 강화 — 아래 chEuTail 줄) */")
rep(L_SM, "    mutate: (n) => `변이 ${chEuF(chMutT10(n))}초 · 주사 3개`,   /* c673 */")
rep(L_ST, "    taser: (n) => `한 번에 ${chTzNm(n)} · 장탄 3`,   /* c673 */")
rep(L_SA, "    awaken: (n) => `최대 사용 시간 ${chEuF(chMutT10(n))}초 · 가득 차는 데 40초`,   /* c673 */")
rep(L_SC, "    cash: (n) => `알아채는 거리 ${(8.64 * 1.15 * 1.25 * (1 + (1.1 * chCashStep(5) - 1) / 10 * n)).toFixed(1)}칸`,   /* c673 */")
rep("  const CH_STAT = {                           // c21: 획득창·설명창에 나오는 수치 (n = 강화 단계)",
    "  const chEuTail = (k) => {                    // c673: 설명 창 맨 아래 한 줄 — 아웃게임 강화제 강화로 정해지는 값 (판 안에서는 안 변한다)\n"
    "    if (!CHAPTER) return ''; let t = '';\n"
    "    if (k === 'bomb') t = `산성 ${chEuF(chEuLin('bomb_dur', 4, 7))}초` + (chEu('bomb_stk') ? ` · 끈적임 ${chEuF(chEuNew('bomb_stk', 10, 80))}%` : '');\n"
    "    else if (k === 'taser') t = `감전 ${chEuF(chEuLin('taser_dur', 1, 6))}초` + (chEu('taser_mal') ? ` · 기계 오작동 ${chEuF(chEuNew('taser_mal', 5, 25))}%` : '');\n"
    "    else if (k === 'cash') t = `유혹 ${chEuF(chEuLin('cash_str', 4, 10))}초` + (chEu('cash_mach') ? ` · 기계 ${chEuF(chEuNew('cash_mach', 1, 5))}초` : '');\n"
    "    else if (k === 'mutate' || k === 'awaken') { const a = chEu(k + '_mon'), b = chEu(k + '_mut'); t = [a ? `괴물화 ${a}단계 (힘 +${chEuF(0.3 * a)} · 사거리 ×${(1 + 0.05 * a).toFixed(2)})` : '', b ? `돌연변이화 ${b}단계 (범위 ×${(0.2 * b).toFixed(1)} · 회피 ${chEuF(chEuNew(k + '_mut', 5, 30))}%)` : ''].filter(Boolean).join(' · '); }\n"
    "    return t ? `<br><span style=\"color:#7fdca6\">강화제: ${t}</span>` : ''; };\n"
    "  const chTzNm = (n) => { const v = 1 + 0.5 * n; return v % 1 ? `${Math.floor(v)}명 + 1명(절반 시간)` : `${v}명`; };   // 테이저 명수 표시 — 0.5 = 한 명 더, 감전 시간 절반\n"
    "  const CH_STAT = {                           // c21: 획득창·설명창에 나오는 수치 (n = 강화 단계)")
L_SH = line("bomb: ['', (n) => `${+(1.7 + 0.5 * Math.min(5, n) + 0.085 * chTrait('bomb')).toFixed(1)}칸·${+(4 + 0.6 * Math.min(5, n)).toFixed(1)}초`], mutate: ['', (n) =>")
rep(L_SH, "    bomb: ['범위', (n) => `${chEuF(1.7 + 0.3 * n + 0.085 * chTrait('bomb'))}칸`], mutate: ['변이', (n) => `${chEuF(chMutT10(n))}초`], taser: ['', (n) => `${chEuF(1 + 0.5 * n)}명`], awaken: ['최대', (n) => `${chEuF(chMutT10(n))}초`], cash: ['거리', (n) => `${(8.64 * 1.15 * 1.25 * (1 + (1.1 * chCashStep(5) - 1) / 10 * n)).toFixed(1)}칸`],   /* c673: 판 안에서 크는 한 가지만 */")
rep("  function chLingK() { return CHAPTER && owned.linger ?",
    "  Object.assign(ITEM_TEXT, {                  // c673: 판 안 강화는 무기마다 한 가지만 큰다\n"
    "    taser: ['대상을 감전시켜 멈춥니다.', '강화 시 한 번에 감전시키는 대상이 늘어납니다.'],\n"
    "    cash: ['인간들이 정신 못 차립니다.', '강화 시 더 먼 곳의 인간도 알아챕니다.', '훈련된 인간은 유혹에 강합니다.'],\n"
    "    awaken: ['충전한 시간만큼 변이하고, 게이지가 찬 만큼 체력을 회복합니다 (가득이면 20%).', '강화 시 최대 사용 시간이 늘어납니다.'],\n"
    "    mutate: ['가장 가까운 동료 하나가 체력이 가득 차며 잠시 변이합니다.', '강화 시 변이가 더 오래 갑니다.'],\n"
    "    bomb: ['가장 위험한 적 곁의 동료 하나가 터지며 산성 덩어리를 뿌립니다.', '강화 시 터지는 범위가 넓어집니다.'],\n"
    "  });\n"
    "  Object.assign(CH_DETAIL, {                  // c673: 자세한 설명도 새 규칙으로\n"
    "    bomb: '가장 위험한 적 곁의 동료 하나가 가장 가까운 인간에게 돌진해 터지며 산성 덩어리를 뿌립니다. 산성이 묻은 적은 계속 피해를 받습니다. 강화하면 터지는 범위가 넓어집니다. 산성 시간과 끈적임은 강화제로 올립니다.',\n"
    "    mutate: '가장 가까운 동료 하나의 체력을 가득 채우고 잠시 변이 좀비로 만듭니다. 변이 좀비는 더 세고 빠릅니다. 주사는 3개를 들고 다닙니다. 강화하면 변이가 더 오래 갑니다. 괴물화와 돌연변이화는 강화제로 올립니다.',\n"
    "    taser: '주변 적에게 전기를 쏴 잠시 멈추게 합니다. 보스도 멈춥니다. 장탄 3발을 연달아 쓸 수 있고, 강화하면 한 번에 감전시키는 수가 늘어납니다 (반 명 = 한 명 더, 감전 시간 절반). 감전 시간과 기계 오작동은 강화제로 올립니다.',\n"
    "    awaken: '충전된 게이지만큼 내가 변이 좀비로 변하고, 게이지가 찬 만큼 체력을 회복합니다. 강화하면 한 번에 쓸 수 있는 시간이 늘어납니다. 괴물화와 돌연변이화는 강화제로 올립니다.',\n"
    "    cash: '바닥에 돈을 뿌려 인간들이 정신 못 차리고 돈을 쫓게 만듭니다. 훈련된 인간은 유혹에 강합니다. 유혹된 인간은 맞아도 유혹 시간이 끝날 때까지 돈을 쫓습니다. 강화하면 더 먼 곳의 인간도 알아챕니다. 유혹 시간과 기계 유혹은 강화제로 올립니다.',\n"
    "  });\n"
    "  function chLingK() { return CHAPTER && owned.linger ?")
sub("for (const k of Object.keys(CH_BRANCH)) { const f = CH_STAT[k]; CH_STAT[k] = (n) => { if (n <= 6) return f(n);", "for (const k of Object.keys(CH_BRANCH)) { const f = CH_STAT[k];", "for (const k of (false ? Object.keys(CH_BRANCH) : [])) {   /* c673: 갈림길 표시 끔 — 7단계부터 설명이 6단계 값 + '갈림길'로 뜨던 것 */ const f = CH_STAT[k];")
sub("const lvText = (kind) => { const n = lv(kind); if (!CHAPTER) return", "(max ? '' : `<br>다음 강화${starTag(n + 1, kind)}: ${statLine(kind, n + 1)}`); };", "(max ? '' : `<br>다음 강화${starTag(n + 1, kind)}: ${statLine(kind, n + 1)}`) + chEuTail(kind)   /* c673 */; };")
sub("(max ? `지금${starTag(n, kind)} (최대): ${statLine(kind, n)}` : `지금${starTag(n, kind)}: ${statLine(kind, n)}<br>${kind === 'bag' ? '획득 뒤' : '강화 뒤'}", "${statLine(kind, n + 1)}`) + `</div></div>`;", "${statLine(kind, n + 1)}`) + chEuTail(kind) + `</div></div>`;   /* c673 */")
sub("const n = lv(k), now = chHas(k) ? lvText(k) : `획득 시: ${statLine(k, 0)}`;", "`획득 시: ${statLine(k, 0)}`;", "`획득 시: ${statLine(k, 0)}` + chEuTail(k);")
# 처음부터 테이저 버튼 · 줍는 아이콘이 흰색/노랑으로 맞게 보이도록 한 번 맞춰 둔다
rep("  // ── c672: 강화제 조각 — 유전자처럼 뾰로롱 튀어나와 땅에 떨어진다.", "  if (CHAPTER) chTaserLook();   // c673: 테이저 색 (기본 흰색 · 지속력 노랑)을 처음부터\n  // ── c672: 강화제 조각 — 유전자처럼 뾰로롱 튀어나와 땅에 떨어진다.")
pathlib.Path('c673_patch.py').write_text('C673_R = ' + repr(R) + '\n')
print(len(R))
