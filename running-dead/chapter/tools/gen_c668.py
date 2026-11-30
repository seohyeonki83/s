import pathlib
s = pathlib.Path('c667.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))
def cut(a, z):                                             # a 부터 z 끝까지 (하나뿐인 토막)
    i = s.index(a); j = s.index(z, i) + len(z); t = s[i:j]; assert s.count(t) == 1, a[:60]; return t
# c668: 특성 — 30번 찍는다 (비용 10 · 11 · … · 39, 특성 하나 735 · 넷 2,940). 게이지 3칸이 차면 한 단계 (10단계)
#   · 괴력 · 유전자 증폭: 칸마다 효과 (지금 한 단계의 3분의 1) · 시작 동료 · 무기 해금: 3칸이 다 차야 한 단계 효과
#   · 찍어 둔 특성은 한 번 리셋 (포인트는 전부 돌려받는다)
rep("const chTrait = (k) => CH_TR_ON.includes(k) ? Math.min(10, (CH_SV.tr || {})[k] || 0) : 0;",
    "const chTrait = (k) => CH_TR_ON.includes(k) ? Math.min(30, (CH_SV.tr || {})[k] || 0) : 0;   /* c668: 게이지 칸 수 (0 ~ 30) — 3칸 = 한 단계 */\n  const chTrStep = (k) => Math.floor(chTrait(k) / 3);   // c668: 다 찬 단계 수 (0 ~ 10)")
rep("const chWpnMax = () => { const L = chTrait('wpn'); return", "const chWpnMax = () => { const L = chTrStep('wpn');   /* c668 */ return")
rep("const CH_TR_MAX = 10;", "const CH_TR_MAX = 30;   /* c668: 30칸 = 10단계 × 게이지 3칸 */")
rep("const chStrB = () => 0.15 * chTrait('str');", "const chStrB = () => 0.05 * chTrait('str');   /* c668: 게이지 한 칸마다 +0.05 (30칸 1.5) */")
rep(cut("  const CH_TRD = [\n", "\n  ];\n"), """  const CH_TRD = [   // c668: fx(L) — L = 게이지 칸 수 (0 ~ 30). step = 3칸이 다 차야 효과가 나는 특성
    { k: 'start', ic: '🧟', nm: '시작 동료', step: true, fx: (L) => { const S = Math.floor(L / 3), n = Math.ceil(S / 2), m = S && S % 2 === 0 ? 1 : 0; return S ? '판 시작 시 ' + [n ? '일반 좀비 ' + n : '', m ? '새끼 좀비 1' : ''].filter(Boolean).join(' + ') : '없음'; } },
    { k: 'str', ic: '🦾', nm: '괴력', fx: (L) => `내 미는 힘 +${+(0.05 * L).toFixed(2)}` },
    { k: 'amp', ic: '🧬', nm: '유전자 증폭', fx: (L) => `사람 감염 유전자 +${+(2 * L / 3).toFixed(1)}%` },
    { k: 'wpn', ic: '🔓', nm: '무기 해금', step: true, fx: (L) => { const S = Math.floor(L / 3); return `무기 강화 한도 ${2 + Math.min(6, S) + (S >= 8 ? 1 : 0) + (S >= 10 ? 1 : 0)}단계` + (S === 7 ? ' (다음 단계에서 9단계 해금)' : S === 9 ? ' (다음 단계에서 10단계 해금)' : ''); } },
  ];
""")
rep("const L2 = chTrait('start'); if (!L2) return;", "const L2 = chTrStep('start');   /* c668: 다 찬 단계 수 */ if (!L2) return;")
rep("chAmpAcc += 1 + 0.02 * chTrait('amp');", "chAmpAcc += 1 + 0.02 / 3 * chTrait('amp');   /* c668: 게이지 한 칸마다 +0.67% (30칸 +20%) */")
rep("const chWpnStars = (L, mx) => { const a = chWpnCap(L), b = mx ? a : chWpnCap(L + 1);", "const chWpnStars = (L, mx) => { const a = chWpnCap(Math.floor(L / 3)), b = mx ? a : chWpnCap(Math.floor((L + 1) / 3));   /* c668: L = 게이지 칸 수 */")
rep("동료 좀비를 데리고 시작합니다. 1단계마다 한 칸씩 늘어납니다.", "동료 좀비를 데리고 시작합니다. 한 단계마다 하나씩 늘어납니다.")
rep("10단계면 일반 좀비 5마리와 새끼 좀비 1마리와 함께 시작합니다.',", "10단계면 일반 좀비 5마리와 새끼 좀비 1마리와 함께 시작합니다. 게이지 3칸을 채우면 한 단계가 오릅니다.',")
rep("단계마다 2%씩, 10단계면 20% 더 받습니다.", "게이지 한 칸마다 약 0.67%씩, 한 단계(3칸)에 2%씩 늘어 10단계면 20% 더 받습니다.")
rep("10단계 한도는 9·10단계를 둘 다 찍어야 열립니다.", "10단계 한도는 9·10단계를 둘 다 찍어야 열립니다. 게이지 3칸을 채우면 한 단계가 오릅니다.")
rep("내가 덩치로 각성해도 그 힘에 그대로 더해집니다.',", "내가 덩치로 각성해도 그 힘에 그대로 더해집니다. 게이지 한 칸마다 +0.05씩, 10단계면 +1.5입니다.',")
rep(cut("      const D = CH_TRD.find((d) => d.k === trSel) || CH_TRD[0], L = chTrait(D.k), mx = L >= CH_TR_MAX, c = chTrCost(L);\n", "<span class=\"lv\">${l >= CH_TR_MAX ? 'MAX' : l + '/' + CH_TR_MAX}</span></button>`; };\n"),
"""      const D = CH_TRD.find((d) => d.k === trSel) || CH_TRD[0], L = chTrait(D.k), S = Math.floor(L / 3), G = L % 3, mx = L >= CH_TR_MAX, c = chTrCost(L);   /* c668: S = 단계 (0 ~ 10) · G = 게이지에 찬 칸 (0 ~ 2) */
      const dots = (n) => `<div class="dt">${Array.from({ length: 10 }, (_, i) => `<i class="${i < n ? 'on' : ''}"></i>`).join('')}</div>`;
      const gauge = (n, w, h) => `<span style="display:inline-flex;gap:3px;width:${w}px;flex:none;vertical-align:middle">${[0, 1, 2].map((i) => `<i style="flex:1;height:${h}px;border-radius:3px;box-sizing:border-box;${i < n ? 'background:#c79bff;border:1px solid #c79bff;box-shadow:0 0 5px rgba(199,155,255,.7)' : 'background:#11161e;border:1px solid #3a4250'}"></i>`).join('')}</span>`;   // c668: 3칸으로 나눈 게이지 — 다 차면 한 단계
      const det = `<div class="trd${pop ? ' pop' : ''}"><div class="dh"><div class="ic">${D.ic}</div><div><div class="n1">${D.nm}</div><div class="lv">${S} / 10단계</div></div></div>${dots(S)}` +
        `<div class="tgw" style="display:flex;align-items:center;gap:8px;margin:2px 0 8px;font:800 12px system-ui;color:#9aa6b8">게이지 ${gauge(mx ? 3 : G, 150, 13)}<b style="color:#c79bff">${mx ? 'MAX' : G + ' / 3'}</b><span style="margin-left:auto;font-weight:700">3칸 = 한 단계</span></div>` +
        `<div class="dd">${CH_TR_DESC[D.k] || ''}</div>` + (D.k === 'wpn' ? chWpnStars(L, mx) : '') +
        `<div class="de"><div><span>지금</span>${L ? D.fx(L) : '아직 없음'}</div>${mx ? '' : D.step ? `<div><span>다음</span>${D.fx((S + 1) * 3)} <small style="color:#8fa0b8;font-weight:800">(${3 - G}칸 남음)</small></div>` : `<div><span>다음</span>${D.fx(L + 1)}</div>`}</div>` +
        (mx ? `<div class="mxb">MAX</div>` : `<button class="up" data-tr="${D.k}" ${tp < c ? 'disabled' : ''}>강화 · ${CH_TP_I(18)} ${c}</button>`) + `</div>`;
      const row = (d) => { const l = chTrait(d.k), sl = Math.floor(l / 3); return `<button class="trt${d.k === D.k ? ' on' : ''}${pop === d.k ? ' pop' : ''}" data-sel="${d.k}"><span class="ic">${d.ic}</span><span class="tx"><span class="n1">${d.nm}</span>${dots(sl)}</span>${l >= CH_TR_MAX ? '' : gauge(l % 3, 34, 9)}<span class="lv">${l >= CH_TR_MAX ? 'MAX' : sl + '/10'}</span></button>`; };
""")
rep("· 성장 게이지 1개 · 첫 클리어 5 · 서브 미션 챕터 번호만큼</div>", "· 성장 게이지 1개 · 첫 클리어 5 · 서브 미션 쉬움 1 · 보통 2 · 어려움 3</div>")
rep("    if (!o.t655) { o.tr = {}; o.t655 = 1; }", "    if (!o.t668) { o.tr = {}; o.t668 = 1; }   /* c668: 특성 30칸 개편 — 특성만 리셋 (포인트는 전부 돌려받는다) */\n    if (!o.t655) { o.tr = {}; o.t655 = 1; }")
pathlib.Path('c668_patch.py').write_text('C668_R = ' + repr(R) + '\n')
print(len(R))
