import pathlib, re
s = pathlib.Path('c842.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b) if n == 1 else (a, b, n))
def line(anchor):                              # 그 글이 든 줄 전체 (한 줄뿐이어야 한다)
    assert s.count(anchor) == 1, (anchor[:90], s.count(anchor))
    i = s.index(anchor); a = s.rfind('\n', 0, i) + 1; b = s.find('\n', i); return s[a:b]
def subs(anchor, pairs):
    L = line(anchor); N = L
    for x, y in pairs:
        assert N.count(x) == 1, (anchor[:60], x[:80], N.count(x)); N = N.replace(x, y)
    rep(L, N)
def sub(anchor, x, y): subs(anchor, [(x, y)])
def cut(a, z):
    assert s.count(a) == 1 and s.count(z) == 1, (a[:60], s.count(a), z[:60], s.count(z))
    i = s.index(a); j = s.index(z); assert i < j; return s[i:j]

# ══ c843: 무기 뽑기 1단계 — 저장 전부 초기화 · 보석 · 무기 뽑기 탭(장비 탭 자리) · 보관함 · 합성 · 등급(일반 · 고급 · 전설 · 신화 · 초월) 디자인
#         · 무기 강화 탭 = 무기마다 능력치 4개 (등급이 오를 때마다 하나씩 열림) · 판 안 장비 드롭 → 무기 드롭 (일반 95% · 고급 5%) · 보석 보상 (어려움 첫 클리어 10 · 서브 미션 3) ══

# ① 저장 전부 초기화 + 보석 · 무기 보관함
rep("    o.enh = Object.assign({ awaken: 0, mutate: 0, taser: 0, cash: 0, bomb: 0 }, o.enh || {});",
    "    if (!o.v6) { o = { genes: 0, clr: {}, sub: {}, up: { hp: 0, ahp: 0, atk: 0 }, tr: {}, seen: {}, tut: false, mig: 1, v2: 1, v3: 1, v4: 1, v5: 1, u2: 1, u3: 1, t655: 1, t668: 1, t670: 1, v6: 1 }; }   /* c843: 무기 뽑기 개편 — 저장 전부 초기화 */\n    o.gem = o.gem || 0; o.wp = o.wp || {};   /* c843: 보석 · 무기 보관함 (무기마다 등급별 개수) */\n    o.enh = Object.assign({ awaken: 0, mutate: 0, taser: 0, cash: 0, bomb: 0 }, o.enh || {});")
sub("localStorage.setItem('rd_save_v1', JSON.stringify({ genes: t2 ? 530 : 0,", "mig: 1, v2: 1, v3: 1, v4: 1, v5: 1, u2: 1, u3: 1, tr: {}, seen: {} }", "mig: 1, v2: 1, v3: 1, v4: 1, v5: 1, u2: 1, u3: 1, v6: 1, tr: {}, seen: {} }")

# ② 등급 · 무기 아이콘 (캔버스) · 장비 → 무기 아이템
GR = r'''  const CH_GR = [   /* c843: 무기 등급 — 일반 = 기본 · 등급이 오를 때마다 능력치 하나씩 열림 */
    { nm: '일반', col: '#a9b2c0', hi: '#3a4250', bg: '#151a21' }, { nm: '고급', col: '#43b6ff', hi: '#1f5a8a', bg: '#0b1826' },
    { nm: '전설', col: '#ffb02e', hi: '#7a4a10', bg: '#221404' }, { nm: '신화', col: '#ff4d6a', hi: '#7a1a2c', bg: '#20060c' }, { nm: '초월', col: '#e07bff', hi: '#5a2a8a', bg: '#170a26', rb: true }];
  const CH_WP_K = ['taser', 'cash', 'bomb', 'mutate', 'awaken'], CH_GC_P = [90, 9, 1, 0, 0], CH_GC_COST = 10, CH_GC_FREE = true;   /* c843: 뽑기 확률 · 비용 (지금은 무료) */
  const chWpGr = (k) => { const a = (CH_SV.wp || {})[k] || []; for (let i = 4; i >= 1; i--) if (a[i] > 0) return i; return 0; };   // 가진 것 중 가장 높은 등급 (일반은 늘 있음)
  const chSvgPaint = (g, body, x, y, s) => { const doc = new DOMParser().parseFromString('<svg xmlns="http://www.w3.org/2000/svg">' + body + '</svg>', 'image/svg+xml'); g.save(); g.translate(x, y); g.scale(s / 24, s / 24);
    for (const el of doc.documentElement.children) { const A = (n) => +(el.getAttribute(n) || 0), f = el.getAttribute('fill'), st = el.getAttribute('stroke'); let p = null;
      if (el.tagName === 'path') p = new Path2D(el.getAttribute('d')); else if (el.tagName === 'rect') { p = new Path2D(); const x0 = A('x'), y0 = A('y'), w = A('width'), h = A('height'), r = Math.min(A('rx'), w / 2, h / 2); p.moveTo(x0 + r, y0); p.arcTo(x0 + w, y0, x0 + w, y0 + h, r); p.arcTo(x0 + w, y0 + h, x0, y0 + h, r); p.arcTo(x0, y0 + h, x0, y0, r); p.arcTo(x0, y0, x0 + w, y0, r); p.closePath(); }
      else if (el.tagName === 'circle') { p = new Path2D(); p.arc(A('cx'), A('cy'), A('r'), 0, Math.PI * 2); } else continue;
      if (f !== 'none') { g.fillStyle = f || '#000'; g.fill(p); } if (st && st !== 'none') { g.strokeStyle = st; g.lineWidth = +(el.getAttribute('stroke-width') || 1); g.stroke(p); } }
    g.restore(); };
  function chWpDraw(g, k, gr, S) {   /* c843: 등급 무기 아이콘 — 둥근 네모 · 등급 색 테두리와 안쪽 빛 · 아래 별(등급 수) · 전설부터 반짝 · 초월은 무지개 테두리 */
    const G = CH_GR[gr], m = S * 0.05, r = S * 0.2, b = S * 0.06;
    const rr = (x, y, w, h, q) => { g.beginPath(); g.moveTo(x + q, y); g.arcTo(x + w, y, x + w, y + h, q); g.arcTo(x + w, y + h, x, y + h, q); g.arcTo(x, y + h, x, y, q); g.arcTo(x, y, x + w, y, q); g.closePath(); };
    rr(m, m, S - 2 * m, S - 2 * m, r); g.fillStyle = '#07090c'; g.fill();
    rr(m + b, m + b, S - 2 * (m + b), S - 2 * (m + b), r * 0.8); const gd = g.createRadialGradient(S / 2, S * 0.42, S * 0.04, S / 2, S / 2, S * 0.56); gd.addColorStop(0, G.hi); gd.addColorStop(1, G.bg); g.fillStyle = gd; g.fill();
    rr(m + b / 2, m + b / 2, S - 2 * m - b, S - 2 * m - b, r * 0.9); g.lineWidth = b;
    if (G.rb) { const lg = g.createLinearGradient(0, 0, S, S); ['#ff6b9a', '#ffd84d', '#5fffb0', '#5fc8ff', '#c77bff'].forEach((c, i) => lg.addColorStop(i / 4, c)); g.strokeStyle = lg; } else g.strokeStyle = G.col; g.stroke();
    chSvgPaint(g, CH_WPN_SVG[k], S * 0.2, S * 0.13, S * 0.6);
    const star = (cx, cy, R, col) => { g.beginPath(); for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, q = i % 2 ? R * 0.45 : R; g.lineTo(cx + Math.cos(a) * q, cy + Math.sin(a) * q); } g.closePath(); g.fillStyle = col; g.fill(); g.lineWidth = S * 0.012; g.strokeStyle = '#07090c'; g.stroke(); };
    for (let i = 0; i < gr; i++) star(S / 2 + (i - (gr - 1) / 2) * S * 0.15, S * 0.83, S * 0.07, G.rb ? ['#ff6b9a', '#ffd84d', '#5fffb0', '#5fc8ff'][i] : G.col);
    if (gr >= 2) { const sp = (cx, cy, R) => { g.beginPath(); g.moveTo(cx, cy - R); g.quadraticCurveTo(cx, cy, cx + R, cy); g.quadraticCurveTo(cx, cy, cx, cy + R); g.quadraticCurveTo(cx, cy, cx - R, cy); g.quadraticCurveTo(cx, cy, cx, cy - R); g.fillStyle = '#fff'; g.fill(); };
      sp(S * 0.24, S * 0.24, S * 0.06); if (gr >= 3) sp(S * 0.77, S * 0.22, S * 0.05); if (gr >= 4) sp(S * 0.8, S * 0.62, S * 0.04); }
  }
  const chWpUrl = {}, chWpImg = (k, gr, px) => { const q = k + gr; if (!chWpUrl[q]) { const c = document.createElement('canvas'); c.width = c.height = 128; chWpDraw(c.getContext('2d'), k, gr, 128); chWpUrl[q] = c.toDataURL(); } return `<img src="${chWpUrl[q]}" width="${px}" height="${px}" style="display:block;flex:none">`; };
  const CH_GEM_I = (w = 18) => `<svg viewBox="0 0 24 24" width="${w}" height="${w}" style="vertical-align:-3px;flex:none"><path d="M6 3h12l4 6-10 12L2 9z" fill="#4fd6ff"/><path d="M9 9h6l-3 12z" fill="#b8f4ff"/><path d="M6 3l3 6h6l3-6M2 9h20M9 9l3 12 3-12" fill="none" stroke="#156d96" stroke-width="1.1" stroke-linejoin="round"/></svg>`;   /* c843: 보석 */
  const CH_EQ_K = CH_WP_K.flatMap((k) => [k + '0', k + '1']);   /* c843: 판 안 드롭 = 무기 (일반 · 고급) — 장비 삭제 */
  const CH_EQ = Object.fromEntries(CH_EQ_K.map((q) => [q, { nm: CH_GR[+q.slice(-1)].nm + ' ' + CH_ENH[q.slice(0, -1)].wp, col: CH_GR[+q.slice(-1)].col }]));
  function chEqDraw(g, q, S) { chWpDraw(g, q.slice(0, -1), +q.slice(-1), S); }
'''
OLD_EQ = cut("  const CH_EQ_K = ['pistol',", "  const chEqUrl = {};")
rep(OLD_EQ, GR)

# ③ 무기 강화 능력치 = 무기마다 4개 (등급마다 하나씩 열림)
OLD_EU = cut("  const CH_EU = {\n", "  const chEuCan = ")
NEW_EU = r'''  const chEu4 = (k) => [{ id: k + '_spl', nm: '덩치 스플래시' }, { id: k + '_rng', nm: '히드라 사거리' }, { id: k + '_pow', nm: '덩치 힘' }, { id: k + '_eva', nm: '히드라 회피' }];
  const CH_EU = {   /* c843: 무기마다 능력치 4개 — 고급 · 전설 · 신화 · 초월에서 하나씩 열림 (각 1 ~ 10단계, 그 무기 강화제) */
    taser: [{ id: 'taser_dur', nm: '감전 지속' }, { id: 'taser_aoe', nm: '방전' }, { id: 'taser_mal', nm: '오작동' }, { id: 'taser_fol', nm: '오작동 유지' }],
    cash: [{ id: 'cash_str', nm: '추가 유혹' }, { id: 'cash_mach', nm: '기계 유혹' }, { id: 'cash_spd', nm: '광적인 집착' }, { id: 'cash_boss', nm: '보스 유혹' }],
    bomb: [{ id: 'bomb_dur', nm: '산성 지속' }, { id: 'bomb_stk', nm: '끈적임' }, { id: 'bomb_baby', nm: '새끼 번식' }, { id: 'bomb_heal', nm: '포식' }],
    mutate: chEu4('mutate'), awaken: chEu4('awaken'),
  };
  const chEuOpen = (k, i) => chWpGr(k) >= i + 1;   /* c843: 그 능력치가 열렸나 */
'''
rep(OLD_EU, NEW_EU)
rep("CH_EU[k].filter((u) => chEu(u.id) < 10 && ((CH_SV.enh || {})[k] || 0) >= chEuCost(chEu(u.id))).length, 0);", "CH_EU[k].filter((u, i) => chEuOpen(k, i) && chEu(u.id) < 10 && ((CH_SV.enh || {})[k] || 0) >= chEuCost(chEu(u.id))).length, 0);   /* c843: 열린 것만 */")

# ④ 무기 강화 설명
OLD_EU2 = cut("    const CH_EU2 = {", "    const chEuNew0 = ")
NEW_EU2 = r'''    const chP = (L, a, b) => Math.round(a + (b - a) * (L - 1) / 9);
    const inj4 = (who) => [
      { ds: `${who} 덩치로 변하면 앞쪽 적을 한꺼번에 때립니다.`, v: (L) => L ? `범위 공격 거리 ×${(0.2 * L).toFixed(1)}` : '범위 공격 없음' },
      { ds: `${who} 히드라로 변하면 사거리가 늘어납니다.`, v: (L) => `사거리 ×${(1 + 0.05 * L).toFixed(2)}` },
      { ds: `${who} 덩치로 변하면 미는 힘이 세집니다.`, v: (L) => `미는 힘 +${chEuF(0.3 * L)}` },
      { ds: `${who} 히드라로 변하면 공격을 확률로 피합니다.`, v: (L) => L ? `회피 ${chEuF(5 + (L - 1) * 25 / 9)}%` : '회피 없음' }];
    const CH_EU2 = {   /* c843: 무기 강화 설명 · 지금/다음 (L = 0 ~ 10) */
      taser: [{ ds: '감전이 더 오래갑니다. 판 안 기본 감전은 2초입니다.', v: (L) => `감전 ${chEuF(2 + 0.3 * L)}초` },
        { ds: '감전된 적이 주변 사람에게 초당 2의 피해를 줍니다. 내 공격력이 오르면 같이 오릅니다.', v: (L) => L ? `범위 = 내 공격 거리의 ${Math.round(70 * (1 + 2 * (L - 1) / 9))}%` : '방전 없음' },
        { ds: '감전된 기계(사각 로봇 · 드론)가 확률로 오작동해 적을 공격합니다.', v: (L) => L ? `오작동 확률 ${2 * L}%` : '오작동 없음' },
        { ds: '오작동한 기계가 동료처럼 나를 따라 싸우다가 시간이 끝나면 스스로 터집니다.', v: (L) => L ? `${chP(L, 30, 120)}초 동안 따라옴` : '따라오지 않음' }],
      cash: [{ ds: '유혹 시간이 늘어납니다. 판 안 기본 유혹은 3초(강화하면 6초)입니다.', v: (L) => `유혹 +${chEuF(0.6 * L)}초` },
        { ds: '기계도 뿌린 돈에 홀립니다.', v: (L) => L ? `기계 홀릴 확률 ${chP(L, 30, 100)}%` : '기계는 홀리지 않음' },
        { ds: '홀린 적이 돈을 향해 더 빠르고 세게 달려듭니다.', v: (L) => `속도 · 미는 힘 ×${(1 + 0.2 * L).toFixed(1)}` },
        { ds: '보스도 뿌린 돈에 홀립니다.', v: (L) => L ? `보스 홀릴 확률 ${chP(L, 30, 100)}%` : '보스는 홀리지 않음' }],
      bomb: [{ ds: '산성이 더 오래갑니다. 기본 산성은 3초입니다.', v: (L) => `산성 ${chEuF(3 + 0.6 * L)}초` },
        { ds: '산성이 묻은 적의 이동과 공격이 느려집니다.', v: (L) => L ? `${chP(L, 10, 90)}% 느려짐` : '느려지지 않음' },
        { ds: '산성이 묻은 적이 쓰러지면 확률로 새끼 좀비가 생깁니다.', v: (L) => L ? `확률 ${5 * L}%` : '생기지 않음' },
        { ds: '산성이 묻은 적을 덮치면 더 많이 회복합니다.', v: (L) => L ? `회복 +${10 * L}%` : '추가 회복 없음' }],
      awaken: inj4('내가'), mutate: inj4('동료가'),
    };
    const CH_WP_BASE = { taser: '판 안: 감전 2초 · 강화하면 감전 인원 증가', cash: '판 안: 유혹 3초 → 6초 · 사거리 증가', bomb: '판 안: 산성 3초 · 강화하면 범위 증가', mutate: '판 안: 강화하면 변이 시간 증가', awaken: '판 안: 강화하면 최대 각성 시간 증가' };
'''
rep(OLD_EU2, NEW_EU2)

# ⑤ 무기 강화 탭 — 등급 머리 · 잠긴 능력치
sub("const tabs = `<div class=\"eht\">${CH_EU_TABS.map((k) => { const n = CH_EU[k].filter((u) => chEu(u.id) < 10", "CH_EU[k].filter((u) => chEu(u.id) < 10", "CH_EU[k].filter((u, i) => chEuOpen(k, i) && chEu(u.id) < 10")
rep("      const card = (u, i) => { const L = chEu(u.id), mx = L >= 10, c = chEuCost(L), T = CH_EU2[ehSel][i];",
    "      const card = (u, i) => { const L = chEu(u.id), mx = L >= 10, c = chEuCost(L), T = CH_EU2[ehSel][i];\n        if (!chEuOpen(ehSel, i)) { const G = CH_GR[i + 1]; return `<div class=\"ehc e2 lk\"><div class=\"h\"><div class=\"n1\">🔒 ${u.nm}</div><div class=\"lv lkg\" style=\"color:${G.col}\">${G.nm} 등급에서 열림</div></div><div class=\"dd\">${T.ds}</div><div class=\"de\"><div><span>처음</span>${T.v(1)}</div><div><span>최대</span>${T.v(10)}</div></div></div>`; }   /* c843: 잠김 */")
rep("      openSheet(`<div class=\"eh2\"><div class=\"cs\">${CH_EU[ehSel].map(card).join('')}</div>",
    "      const gr = chWpGr(ehSel), G = CH_GR[gr], head = `<div class=\"ehg\" style=\"--c:${G.col}\">${chWpImg(ehSel, gr, 46)}<div class=\"t\"><div class=\"n\">${CH_ENH[ehSel].wp} <b>${G.nm}</b></div><div class=\"s\">${CH_WP_BASE[ehSel]}</div></div><button class=\"go2\" data-gcgo=\"1\">뽑기</button></div>`;   /* c843 */\n      openSheet(`<div class=\"eh2\"><div class=\"cs\">${head}${CH_EU[ehSel].map(card).join('')}</div>")
rep("        (b) => { if (b.dataset.ehw) { ehSel = b.dataset.ehw; ehSheet(); return; }\n          const id = b.dataset.eu;",
    "        (b) => { if (b.dataset.ehw) { ehSel = b.dataset.ehw; ehSheet(); return; } if (b.dataset.gcgo) { setMode('eqs'); return; }\n          const id = b.dataset.eu;")

# ⑥ 뽑기 탭 (장비 탭 자리)
OLD_EQS = cut("    const eqSheet = () => {", "    const markSel = () => {")
NEW_EQS = r'''    let gcBusy = false;
    const chWpA = (k) => { CH_SV.wp = CH_SV.wp || {}; return CH_SV.wp[k] || (CH_SV.wp[k] = [0, 0, 0, 0, 0]); };
    const chMergeAt = (k) => { const a = chWpA(k); for (let i = 0; i < 4; i++) if (a[i] >= 10) return i; return -1; };
    const eqSheet = (pop, popG) => {   /* c843: 무기 뽑기 — 뽑기 · 보관함 · 합성 */
      const rates = CH_GR.map((G, i) => `<span style="--c:${G.col}">${G.nm}<b>${CH_GC_P[i]}%</b></span>`).join('');
      const row = (k) => { const a = chWpA(k), gr = chWpGr(k), mg = chMergeAt(k);
        return `<div class="wr${pop === k ? ' pop' : ''}" data-wr="${k}"><div class="wi">${chWpImg(k, gr, 54)}</div><div class="wt"><div class="wn">${CH_ENH[k].wp}<b style="color:${CH_GR[gr].col}">${CH_GR[gr].nm}</b></div>` +
          `<div class="wc">${CH_GR.map((G, i) => `<span class="${a[i] ? 'h' : ''}${pop === k && popG === i ? ' nw' : ''}" style="--c:${G.col}"><i>${G.nm}</i><b>${a[i]}${i < 4 ? '<em>/10</em>' : ''}</b></span>`).join('')}</div></div>` +
          `<button class="mg" data-mg="${k}" ${mg < 0 ? 'disabled' : ''}>합성${mg >= 0 ? `<small style="color:${CH_GR[mg + 1].col}">→ ${CH_GR[mg + 1].nm}</small>` : ''}</button></div>`; };
      openSheet(`<div class="gc2"><div class="ban"><div class="bg"></div><div class="t">무기 뽑기</div><div class="s">5종 무기 중 하나가 나옵니다 · 가진 것 중 가장 높은 등급이 자동으로 쓰입니다</div><div class="rt">${rates}</div>` +
        `<button class="pull" data-pull="1"><span>뽑기</span><span class="cost">${CH_GEM_I(18)}${CH_GC_FREE ? `<s>${CH_GC_COST}</s><b>무료</b>` : `<b>${CH_GC_COST}</b>`}</span></button></div>` +
        `<div class="bh">보관함<span>같은 무기 · 같은 등급 10개 → 다음 등급 1개</span></div>${CH_WP_K.map(row).join('')}</div>`,
        (b) => { if (b.dataset.pull) { gcPull(); return; }
          if (b.dataset.mg) { const k = b.dataset.mg, i = chMergeAt(k); if (i < 0) return; const a = chWpA(k); a[i] -= 10; a[i + 1]++; chSave(); { const m = ov.querySelector('.map'); draw(m ? m.scrollLeft : 0); } eqSheet(k, i + 1); gcMergeFx(k, i + 1); } });
    };
    const gcMergeFx = (k, gr) => { const r = sheet && sheet.querySelector(`.wr[data-wr="${k}"]`); if (!r || !r.animate) return; const G = CH_GR[gr];
      r.animate([{ boxShadow: `0 0 0 0 ${G.col}`, transform: 'scale(1)' }, { boxShadow: `0 0 0 4px ${G.col}, 0 0 26px ${G.col}`, transform: 'scale(1.04)', offset: 0.3 }, { boxShadow: '0 0 0 0 transparent', transform: 'scale(1)' }], { duration: 700, easing: 'ease-out' });
      const im = r.querySelector('.wi img'); if (im && im.animate) im.animate([{ transform: 'scale(0.4) rotate(-20deg)', filter: 'brightness(3)' }, { transform: 'scale(1.25) rotate(6deg)', filter: 'brightness(1.6)', offset: 0.5 }, { transform: 'scale(1)', filter: 'brightness(1)' }], { duration: 650, easing: 'cubic-bezier(.2,1.6,.4,1)' }); };
    const gcPull = () => {   /* c843: 뽑기 연출 — 캡슐이 흔들리다(좋은 등급이면 그 색으로 물듦) 펑 · 빛줄기 속에 무기 카드 */
      if (gcBusy) return; if (!CH_GC_FREE && (CH_SV.gem || 0) < CH_GC_COST) return; gcBusy = true; if (!CH_GC_FREE) CH_SV.gem -= CH_GC_COST;
      let r = Math.random() * 100, gr = 0; for (let i = 0; i < 5; i++) { if (r < CH_GC_P[i]) { gr = i; break; } r -= CH_GC_P[i]; }
      const k = CH_WP_K[Math.floor(Math.random() * CH_WP_K.length)], before = chWpGr(k), a = chWpA(k); a[gr]++; chSave(); const up = chWpGr(k) > before, G = CH_GR[gr];
      const x = document.createElement('div'); x.className = 'gcx'; x.style.setProperty('--c', G.col);
      x.innerHTML = `<div class="ry"></div><div class="cap"><i></i></div><div class="fl"></div><div class="rv"><div class="ri">${chWpImg(k, gr, 132)}</div><div class="rg">${G.nm}</div><div class="rn">${CH_ENH[k].wp}</div>${up ? `<div class="nw">등급 상승! 능력치가 열렸습니다</div>` : `<div class="cnt">${G.nm} ${a[gr]}${gr < 4 ? ' / 10' : ''}개</div>`}<div class="tp">탭해서 닫기</div></div>`;
      ov.appendChild(x); const cap = x.querySelector('.cap'), fl = x.querySelector('.fl'), rv = x.querySelector('.rv'), ry = x.querySelector('.ry');
      const an = (el, k2, o) => el.animate ? el.animate(k2, o) : null, tint = gr ? G.col : '#ffffff';
      an(cap, [{ transform: 'scale(0)' }, { transform: 'scale(1.15)', offset: 0.7 }, { transform: 'scale(1)' }], { duration: 260, easing: 'ease-out' });
      const sh = an(cap, [{ transform: 'rotate(0)', filter: 'drop-shadow(0 0 6px #fff)' }, { transform: 'rotate(-14deg)' }, { transform: 'rotate(12deg)' }, { transform: 'rotate(-10deg)' }, { transform: 'rotate(8deg)' }, { transform: 'rotate(0) scale(1.12)', filter: `drop-shadow(0 0 22px ${tint})` }], { duration: 900, delay: 260, easing: 'ease-in-out', fill: 'forwards' });
      const reveal = () => { cap.style.display = 'none'; an(fl, [{ opacity: 0 }, { opacity: 0.95, offset: 0.25 }, { opacity: 0 }], { duration: 420, easing: 'ease-out' }); ry.style.display = 'block'; rv.style.display = 'flex';
        an(rv.querySelector('.ri'), [{ transform: 'scale(0.2) rotate(-25deg)', opacity: 0 }, { transform: 'scale(1.18) rotate(4deg)', opacity: 1, offset: 0.6 }, { transform: 'scale(1)', opacity: 1 }], { duration: 520, easing: 'cubic-bezier(.2,1.5,.4,1)' });
        for (const q of rv.querySelectorAll('.rg, .rn, .nw, .cnt')) an(q, [{ transform: 'translateY(14px)', opacity: 0 }, { transform: 'translateY(0)', opacity: 1 }], { duration: 360, delay: 260, easing: 'ease-out', fill: 'backwards' });
        setTimeout(() => { x.onpointerdown = (e) => { e.stopPropagation(); x.remove(); gcBusy = false; { const m = ov.querySelector('.map'); draw(m ? m.scrollLeft : 0); } if (mode === 'eqs') eqSheet(k, gr); }; }, 450); };
      if (sh) sh.onfinish = reveal; else reveal();
    };
'''
rep(OLD_EQS, NEW_EQS)

# ⑦ 아래 탭 (장비 → 뽑기) · 위 보석
rep("<span class=\"i\">${chEqImg('glove', 20)}</span>장비</button>", "<span class=\"i\">${CH_GEM_I(20)}</span>뽑기</button>")
rep("<div class=\"gp tpw\">${CH_TP_I(18)}<b class=\"tpn\">${chTpLeft()}</b></div>", "<div class=\"gp tpw\">${CH_TP_I(18)}<b class=\"tpn\">${chTpLeft()}</b></div><div class=\"gp gmw\">${CH_GEM_I(18)}<b>${CH_SV.gem || 0}</b></div>")

# ⑧ 판 안 드롭 = 무기 (일반 95% · 고급 5%) · 주우면 보관함으로
rep("  const chEqPick = (t) =>", "  const chEqPick = () => CH_WP_K[Math.floor(Math.random() * CH_WP_K.length)] + (Math.random() < 0.05 ? '1' : '0');   /* c843: 무기 종류 랜덤 · 일반 95% · 고급 5% */\n  const chEqPickOld = (t) =>")
rep("CH_SV.eq = CH_SV.eq || {}; CH_SV.eq[k] = (CH_SV.eq[k] || 0) + 1;", "{ const w = k.slice(0, -1), g2 = +k.slice(-1); CH_SV.wp = CH_SV.wp || {}; const a = CH_SV.wp[w] || (CH_SV.wp[w] = [0, 0, 0, 0, 0]); a[g2]++; }   /* c843: 보관함으로 */")

# ⑨ 보석 보상
sub("if (!CH_SV.clr[key]) { chAnimKey = 'rd-anim:'", "R.push(['★', CH_DIF_NM[CH_DIF] + ' 첫 클리어 · ✦+' + CH_TP_CLR, g, true]);", "R.push(['★', CH_DIF_NM[CH_DIF] + ' 첫 클리어 · ✦+' + CH_TP_CLR + (CH_DIF === 'h' ? ' · 💎+10' : ''), g, true]); if (CH_DIF === 'h') CH_SV.gem = (CH_SV.gem || 0) + 10;   /* c843: 어려움 첫 클리어 보석 10 */")
sub("chMis.forEach((m, i) => { const k = key + i; if (m.done && !CH_SV.sub[k]) {", "'서브 미션 ' + (i + 1) + ' · ✦+' + chTpSub(CH_STG), CH_SUB_G, true]);", "'서브 미션 ' + (i + 1) + ' · ✦+' + chTpSub(CH_STG) + ' · 💎+3', CH_SUB_G, true]); CH_SV.gem = (CH_SV.gem || 0) + 3;   /* c843: 서브 미션 보석 3 */")

# ⑩ CSS
CSS = r'''#outg .eh2 .cs{overflow-y:auto!important;-webkit-overflow-scrolling:touch}#outg .eh2 .ehc.e2,#outg .eh2 .ehg{flex:none!important;height:auto!important}#outg .eh2 .ehc.e2 .up,#outg .eh2 .ehc.e2 .mxb{margin-top:8px!important}#outg .gmw b{color:#9cf0ff}#outg .ehc.lk{opacity:.55;border-style:dashed}#outg .ehc .lkg{font-size:12px!important}#outg .ehg{display:flex;align-items:center;gap:10px;padding:10px 12px;margin-bottom:8px;border-radius:14px;background:linear-gradient(90deg,color-mix(in srgb,var(--c) 22%,#1e2530),#1e2530);border:2px solid var(--c)}#outg .ehg .t{flex:1;min-width:0}#outg .ehg .n{font:900 17px system-ui;color:#e8ecf2}#outg .ehg .n b{color:var(--c);margin-left:4px}#outg .ehg .s{font:700 12px system-ui;color:#9aa6b8;margin-top:3px}#outg .ehg .go2{flex:none;padding:8px 12px;border:0;border-radius:10px;background:#2a3442;color:#e8ecf2;font:900 13px system-ui}
#outg .gc2{display:flex;flex-direction:column;gap:9px;padding:calc(64px + env(safe-area-inset-top,0px)) 4px 14px}#outg .gc2 .ban{position:relative;overflow:hidden;border-radius:18px;padding:16px 14px 14px;background:linear-gradient(160deg,#2a1d4a,#141a26 60%,#10202c);border:2px solid #5a3d9a}#outg .gc2 .ban .bg{position:absolute;inset:-40%;background:conic-gradient(from 0deg,transparent,rgba(224,123,255,.18),transparent 30%,rgba(67,182,255,.15),transparent 60%,rgba(255,176,46,.15),transparent);animation:gcspin 9s linear infinite}@keyframes gcspin{to{transform:rotate(360deg)}}#outg .gc2 .ban>*{position:relative}#outg .gc2 .ban .t{font:900 24px system-ui;color:#fff;letter-spacing:1px}#outg .gc2 .ban .s{font:700 12px system-ui;color:#b8c2d4;margin-top:4px;word-break:keep-all}#outg .gc2 .rt{display:flex;gap:5px;margin:12px 0}#outg .gc2 .rt span{flex:1;min-width:0;display:flex;flex-direction:column;align-items:center;gap:2px;padding:5px 0;border-radius:9px;background:rgba(0,0,0,.35);border:1px solid var(--c);color:var(--c);font:800 11px system-ui}#outg .gc2 .rt b{font:900 13px system-ui;color:#fff}
#outg .gc2 .pull{width:100%;display:flex;align-items:center;justify-content:center;gap:12px;padding:14px 0;border:0;border-radius:14px;background:linear-gradient(180deg,#b06bff,#7b3fe0);box-shadow:0 5px 0 #4a2490,0 0 18px rgba(176,107,255,.5);color:#fff;font:900 20px system-ui}#outg .gc2 .pull:active{transform:translateY(3px);box-shadow:0 2px 0 #4a2490}#outg .gc2 .pull .cost{display:flex;align-items:center;gap:5px;padding:4px 10px;border-radius:10px;background:rgba(0,0,0,.3);font:900 15px system-ui}#outg .gc2 .pull s{opacity:.6}#outg .gc2 .pull .cost b{color:#ffe14d}
#outg .gc2 .bh{display:flex;align-items:baseline;gap:8px;margin:6px 2px 0;font:900 16px system-ui;color:#e8ecf2}#outg .gc2 .bh span{font:700 11px system-ui;color:#8a96a8}#outg .wr{display:flex;align-items:center;gap:10px;padding:9px 10px;border-radius:14px;background:#1d2430;border:1px solid #2a3442}#outg .wr .wt{flex:1;min-width:0}#outg .wr .wn{display:flex;align-items:center;gap:6px;font:900 15px system-ui;color:#e8ecf2}#outg .wr .wn b{font-size:12px}#outg .wr .wc{display:flex;gap:3px;margin-top:6px}#outg .wr .wc span{flex:1;min-width:0;display:flex;flex-direction:column;align-items:center;padding:3px 0;border-radius:7px;background:#121720;border:1px solid #2a3442;opacity:.5}#outg .wr .wc span.h{opacity:1;border-color:var(--c)}#outg .wr .wc span.nw{animation:gcnw .9s ease-out}@keyframes gcnw{0%{transform:scale(1.5);background:var(--c)}100%{transform:scale(1)}}#outg .wr .wc i{font:800 9px system-ui;font-style:normal;color:var(--c)}#outg .wr .wc b{font:900 12px system-ui;color:#e8ecf2}#outg .wr .wc em{font:700 9px system-ui;font-style:normal;color:#6c7890}
#outg .wr .mg{flex:none;display:flex;flex-direction:column;align-items:center;gap:1px;padding:9px 10px;border:0;border-radius:11px;background:linear-gradient(180deg,#ffb02e,#e07a10);box-shadow:0 3px 0 #8a4205;color:#fff;font:900 14px system-ui}#outg .wr .mg small{font:900 10px system-ui;color:#fff!important;opacity:.9}#outg .wr .mg:disabled{background:#2a3442;box-shadow:none;color:#5c687a}#outg .wr .mg:disabled small{display:none}
#outg .gcx{position:absolute;inset:0;z-index:60;background:radial-gradient(circle at 50% 45%,color-mix(in srgb,var(--c) 25%,#0b0e14),#05070a 70%);display:flex;align-items:center;justify-content:center;touch-action:none}#outg .gcx .cap{width:120px;height:120px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff,#d8def0 30%,#7b3fe0 31%,#4a2490 100%);border:5px solid #0b0e12;position:relative}#outg .gcx .cap i{position:absolute;left:-5px;right:-5px;top:50%;height:10px;margin-top:-5px;background:#0b0e12}#outg .gcx .fl{position:absolute;inset:0;background:var(--c);opacity:0;pointer-events:none}#outg .gcx .ry{display:none;position:absolute;left:50%;top:42%;width:900px;height:900px;margin:-450px 0 0 -450px;background:repeating-conic-gradient(from 0deg,color-mix(in srgb,var(--c) 45%,transparent) 0 10deg,transparent 10deg 24deg);animation:gcspin 12s linear infinite;-webkit-mask:radial-gradient(circle,#000 10%,transparent 60%);mask:radial-gradient(circle,#000 10%,transparent 60%)}#outg .gcx .rv{display:none;position:relative;flex-direction:column;align-items:center;gap:6px}#outg .gcx .ri{filter:drop-shadow(0 0 18px var(--c))}#outg .gcx .rg{font:900 30px system-ui;color:var(--c);text-shadow:0 0 14px var(--c),0 3px 0 #000;letter-spacing:4px}#outg .gcx .rn{font:900 20px system-ui;color:#fff}#outg .gcx .nw{margin-top:4px;padding:6px 14px;border-radius:20px;background:var(--c);color:#0b0e12;font:900 14px system-ui}#outg .gcx .cnt{font:800 14px system-ui;color:#b8c2d4}#outg .gcx .tp{margin-top:18px;font:700 13px system-ui;color:#8a96a8}
'''
rep("#outg .eq2{display:flex;", CSS + "#outg .eq2{display:flex;")
pathlib.Path('c843_patch.py').write_text('C843_R = ' + repr(R) + '\n')
print(len(R))
