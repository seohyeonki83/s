import pathlib
s = pathlib.Path('c692.mjs').read_text()
R = []
def rep(a, b):
    assert s.count(a) == 1, (a[:90], s.count(a)); R.append((a, b))
def cut(a, z):
    assert s.count(a) == 1 and s.count(z) == 1; i = s.index(a); j = s.index(z); return s[i:j]
# c693: 무기 강화 화면 — 제목 · 안내 글 · 머리 그림 · 모양 줄 없음. 위 = 강화 두 칸 (크기 고정) · 아래 붙박이 = 가진 강화제 줄 + 무기 탭 줄
OLD = cut("    const ehSheet = (pop) => {", "    const setSheet = () => {")
NEW = r'''    const inj = (who) => [   // c693: 각성 · 변이 주사 설명 (나 / 동료)
      { ds: `${who} 변이했을 때 더 강해집니다.`, v: (L) => `덩치 좀비 힘 +${chEuF(0.3 * L)}<br>히드라 좀비 사거리 ×${(1 + 0.05 * L).toFixed(2)}` },
      { ds: `${who} 변이하면 특수 능력이 생깁니다.`, v: (L) => L ? `덩치 좀비 스플래시 데미지 ×${L}<br>히드라 좀비 회피 ${chEuF(5 + (L - 1) * 25 / 9)}%` : '덩치 좀비 특수 능력 없음<br>히드라 좀비 특수 능력 없음' } ];
    const CH_EU2 = {   // c693: 강화 설명 · 지금/다음 (L = 단계 0 ~ 10)
      cash: [{ ds: '비트코인을 섞어 뿌립니다. 기계도 유혹당합니다.', v: (L) => L ? `기계 홀리는 시간 ${chEuF(chEuNew0(L, 1, 5))}초` : '기계는 홀리지 않음' }, { ds: '더 강하게 인간을 유혹합니다.', v: (L) => `유혹 시간 ${chEuF(3 + 0.5 * L)}초` }],
      taser: [{ ds: '감전이 더 오래갑니다.', v: (L) => `감전 시간 ${chEuF(1 + 0.5 * L)}초` }, { ds: '감전이 기계를 오작동시킵니다. 기계가 같은 편을 공격합니다.', v: (L) => L ? `오작동 확률 ${chEuF(chEuNew0(L, 5, 25))}%` : '오작동 없음' }],
      bomb: [{ ds: '적에게 묻은 산성이 더 오래 갑니다.', v: (L) => `산성 지속 ${chEuF(4 + 0.3 * L)}초` }, { ds: '산성이 묻은 적의 행동이 느려집니다.', v: (L) => `${L ? chEuF(chEuNew0(L, 10, 80)) : 0}% 느려짐` }],
      awaken: inj('내가'), mutate: inj('동료가'),
    };
    const chEuNew0 = (L, a, b) => (L ? a + (b - a) * (L - 1) / 9 : 0);
    const ehSheet = (pop) => {   // c693
      const have = (k) => (CH_SV.enh || {})[k] || 0;
      const bar = `<div class="ehw">${CH_EU_TABS.map((k) => `<span class="${k === ehSel ? 'on' : ''}" data-h="${k}">${chEnhImg(k, 22)}<b>${have(k)}</b></span>`).join('')}</div>`;
      const tabs = `<div class="eht">${CH_EU_TABS.map((k) => { const n = CH_EU[k].filter((u) => chEu(u.id) < 10 && have(k) >= chEuCost(chEu(u.id))).length; return `<button class="${k === ehSel ? 'on' : ''}" data-ehw="${k}">${chWpnI(k, 28)}<span>${CH_ENH[k].wp}</span>${n ? '<i></i>' : ''}</button>`; }).join('')}</div>`;
      const card = (u, i) => { const L = chEu(u.id), mx = L >= 10, c = chEuCost(L), T = CH_EU2[ehSel][i];
        return `<div class="ehc e2${pop === u.id ? ' pop' : ''}" data-u="${u.id}"><div class="h"><div class="n1">${u.nm}</div><div class="lv">${mx ? 'MAX' : L + '/10'}</div></div>` +
          `<div class="g10">${Array.from({ length: 10 }, (_, j) => `<i class="${j < L ? 'on' : ''}"></i>`).join('')}</div><div class="dd">${T.ds}</div>` +
          `<div class="de"><div><span>지금</span>${T.v(L)}</div><div><span>다음</span>${mx ? '-' : T.v(L + 1)}</div></div>` +
          (mx ? `<div class="mxb">MAX</div>` : `<button class="up" data-eu="${u.id}" ${have(ehSel) >= c ? '' : 'disabled'}>강화 · ${chEnhImg(ehSel, 20)} ${c}</button>`) + `</div>`; };
      openSheet(`<div class="eh2"><div class="cs">${CH_EU[ehSel].map(card).join('')}</div><div class="bt2">${bar}${tabs}</div></div>`,
        (b) => { if (b.dataset.ehw) { ehSel = b.dataset.ehw; ehSheet(); return; }
          const id = b.dataset.eu; if (!id) return; const L = chEu(id), c = chEuCost(L); if (L >= 10 || have(ehSel) < c) return;
          CH_SV.enh[ehSel] = have(ehSel) - c; CH_SV.eu[id] = L + 1; chSave(); { const m = ov.querySelector('.map'); draw(m ? m.scrollLeft : 0); } ehSheet(id); });
      if (pop && sheet) {   // 강화 연출 — 방금 찬 칸이 톡 · 단계 숫자가 팡 · 가진 강화제 숫자가 깜빡
        const cd = sheet.querySelector('.ehc.pop'), L = chEu(pop), c1 = cd && cd.querySelectorAll('.g10 i')[L - 1], lv = cd && cd.querySelector('.lv');
        if (c1 && c1.animate) c1.animate([{ transform: 'scale(2.2)', filter: 'brightness(2.2)' }, { transform: 'scale(1)', filter: 'brightness(1)' }], { duration: 300, easing: 'ease-out' });
        if (lv && lv.animate) { lv.style.transformOrigin = 'right center'; lv.animate([{ transform: 'scale(1)', color: '#5fd38f' }, { transform: 'scale(1.9)', color: '#ffd34d', offset: 0.35 }, { transform: 'scale(1)', color: '#5fd38f' }], { duration: 650, easing: 'cubic-bezier(.2,1.6,.4,1)' }); }
        const hv = sheet.querySelector('.ehw span.on b'); if (hv && hv.animate) hv.animate([{ transform: 'scale(1.6)', color: '#ff8a8a' }, { transform: 'scale(1)', color: '#e8ecf2' }], { duration: 450, easing: 'ease-out' });
      }
    };
'''
rep(OLD, NEW)
a = "#outg .gof .go:disabled{box-shadow:0 4px 0 #20262f,0 8px 18px rgba(0,0,0,.55)}"
rep(a, a + "#outg .eh2{display:flex;flex-direction:column;height:100%;box-sizing:border-box}#outg .eh2 .cs{flex:1 1 auto;min-height:0;overflow-y:auto;display:flex;flex-direction:column;gap:8px}"
    "#outg .eh2 .ehc.e2{margin:0;height:262px;box-sizing:border-box;display:flex;flex-direction:column}#outg .eh2 .ehc.e2 .dd{min-height:40px}#outg .eh2 .ehc.e2 .de{flex:none}#outg .eh2 .ehc.e2 .de div{align-items:flex-start}#outg .eh2 .ehc.e2 .up,#outg .eh2 .ehc.e2 .mxb{margin-top:auto;flex:none;height:46px;padding:0;box-sizing:border-box;display:flex;align-items:center;justify-content:center}"
    "#outg .eh2 .ehc .lv{font-size:15px}#outg .eh2 .bt2{flex:none;margin-top:8px}#outg .eh2 .ehw{margin:0 0 6px}#outg .eh2 .eht{margin:0}")
pathlib.Path('c693_patch.py').write_text('C693_R = ' + repr(R) + '\n'); print(len(R))
