import pathlib
s = pathlib.Path('c691.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b) if n == 1 else (a, b, n))
def line(anchor):
    assert s.count(anchor) == 1, (anchor[:90], s.count(anchor)); i = s.index(anchor); a = s.rfind('\n', 0, i) + 1; b = s.find('\n', i); return s[a:b]
def cut(a, z):
    assert s.count(a) == 1 and s.count(z) == 1, (a[:60], s.count(a), z[:60], s.count(z)); i = s.index(a); j = s.index(z); return s[i:j]

# ══ 1. 월드맵 — 스테이지 사이 2배 (지도 가로 2배, 땅 · 강은 가로로 늘이고 건물 · 나무는 그대로) · 동그라미 1.5배 · 동그라미 밑에 서브 미션 마름모 2개 ══
M = cut("    const mapSvg = `<svg viewBox=\"0 0 2400 1000\" preserveAspectRatio=\"none\">", "    const draw = (keep) => {")
L = M.split('\n')
N = []
for x in L:
    if x.startswith('    const mapSvg'): x = x.replace('viewBox="0 0 2400 1000"', 'viewBox="0 0 4800 1000"')
    if x.startswith('<rect width="2400" height="1000" fill="url(#sea)"/>'): x = '<g transform="scale(2,1)">' + x
    if x.startswith('<path d="M1540 120'): x = x + '</g>'
    if x.startswith('<g fill="#3a5a2e">'): x = x.replace('<circle cx="${x}"', '<circle cx="${x * 2}"')
    if x.startswith('${[1, 2, 3, 4].map((n) => [n, NODES[n][0] * 24'): x = x.replace('NODES[n][0] * 24', 'NODES[n][0] * 48')
    if x.startswith('<g stroke="#2f5c54"'): assert x.count('NODES[0][0] * 24') == 3; x = x.replace('NODES[0][0] * 24', 'NODES[0][0] * 48')
    N.append(x)
M2 = '\n'.join(N); assert M2.count('scale(2,1)') == 1 and M2.count('</g></g>') + M2.count('"/></g>') >= 1
rep(M, M2)
LP = line("    const path = () => { let d = `M ${NODES[0][0] * 24}")
rep(LP, LP.replace('NODES[0][0] * 24', 'NODES[0][0] * 48').replace('/ 2 * 24', '/ 2 * 48').replace('${bx * 24}', '${bx * 48}'))
rep("${['e', 'n', 'h'].map((q) => `<i class=\"cb ${cleared(n + q) ? 'on' : ''}${ok && !chUnlocked(n, q) ? ' lkd' : ''}${n === selN && q === selD ? ' sel' : ''}\" data-cb=\"${n + q}\"></i>`).join('')}",
    "${['e', 'n', 'h'].map((q) => `<span class=\"cw\"><i class=\"cb ${cleared(n + q) ? 'on' : ''}${ok && !chUnlocked(n, q) ? ' lkd' : ''}${n === selN && q === selD ? ' sel' : ''}\" data-cb=\"${n + q}\"></i><span class=\"dd\">${CH_DIA(!!CH_SV.sub[n + q + '0'], 12)}${CH_DIA(!!CH_SV.sub[n + q + '1'], 12)}</span></span>`).join('')}")   # c692: 동그라미 밑에 서브 미션 마름모 2개
rep("      const cb = e.target.closest('.cb'); pick(n,", "      const cw = e.target.closest('.cw'), cb = cw ? cw.querySelector('.cb') : e.target.closest('.cb'); pick(n,")
# ══ 2. 성장 · 설정 — 위는 전부 가린다 (지도 안 보임) · 누르는 칸은 아래에 붙박이 ══
CSS = ("#outg .in{aspect-ratio:4.8/1;min-width:1880px}"
       "#outg .cb{width:54px!important;height:54px!important;font-size:30px!important}#outg .cb.lkd::after{font-size:21px}#outg .cbx{gap:10px!important}"
       "#outg .in .cw .dd svg{position:static;width:13px;height:13px;inset:auto}#outg .cw{display:flex;flex-direction:column;align-items:center;gap:4px}#outg .cw .dd{display:flex;gap:3px;filter:drop-shadow(0 1px 2px rgba(0,0,0,.8))}"
       "#outg.pnB .mid .pn{position:absolute;inset:0;z-index:3;background:#0d1117}"
       # 특성 화면
       "#outg .tr2{position:relative;display:flex;flex-direction:column;height:100%;box-sizing:border-box}"
       "#outg .tr2 .ds2{flex:1 1 auto;min-height:0;overflow-y:auto;position:relative;background:#11161e;border-radius:14px;padding:14px 46px 12px 14px;margin-bottom:10px}"
       "#outg .tr2 .ds2 .tx{font:700 15px/1.5 system-ui;color:#e8ecf2;word-break:keep-all}"
       "#outg .tr2 .ds2 .de{margin-top:10px;font:700 14px/1.6 system-ui;color:#d9e1ec}#outg .tr2 .ds2 .de span{display:inline-block;width:42px;color:#8fa0b8;font-weight:900}"
       "#outg .tr2 .ds2 .mg{position:absolute;right:10px;top:10px;width:30px;height:30px;border-radius:9px;background:#252e3b;display:flex;align-items:center;justify-content:center;font-size:17px}"
       "#outg .tr2 .tl{display:flex;flex-direction:column;gap:6px}"
       "#outg .tr2 .tt{display:flex;align-items:center;gap:10px;width:100%;text-align:left;background:#1e2530;border:2px solid #2a3442;border-radius:12px;padding:8px 10px;color:#e8ecf2}"
       "#outg .tr2 .tt.on{border-color:#c79bff;background:#2a2140;box-shadow:0 0 10px rgba(199,155,255,.25)}"
       "#outg .tr2 .tt .ic{width:38px;height:38px;border-radius:10px;background:#11161e;display:flex;align-items:center;justify-content:center;font-size:21px;flex:none}"
       "#outg .tr2 .tt .tx{flex:1;min-width:0}#outg .tr2 .tt .hd2{display:flex;justify-content:space-between;align-items:baseline;font:900 15px system-ui}#outg .tr2 .tt .hd2 b{font:900 15px system-ui;color:#c79bff}"
       "#outg .tr2 .up{flex:none;display:flex;align-items:center;justify-content:center;gap:6px;width:100%;height:52px;margin-top:10px;border-radius:14px;background:linear-gradient(#b36bff,#7a35d0);box-shadow:0 3px 0 #4a1d85;font-weight:900;font-size:17px;color:#fff}"
       "#outg .tr2 .up:disabled{background:#3a4250;box-shadow:none;color:#8a93a3}"
       "#outg .tr2 .lvp{position:absolute;inset:0;z-index:4;background:rgba(8,10,14,.92);display:flex;flex-direction:column;padding:18px 18px 16px;box-sizing:border-box}"
       "#outg .tr2 .lvp .lst{flex:1;overflow-y:auto;font:700 15px/1.5 system-ui;color:#e8ecf2}#outg .tr2 .lvp .lst div{display:flex;gap:10px;padding:5px 0;border-bottom:1px solid #222b38}#outg .tr2 .lvp .lst div span{flex:none;width:50px;color:#c79bff;font-weight:900}#outg .tr2 .lvp .lst div.cur{color:#ffd34d}"
       "#outg .tr2 .lvp .cl{flex:none;height:50px;margin-top:12px;border-radius:14px;background:#2a3340;font-weight:900;font-size:17px}")
a = "#outg .gof .go:disabled{box-shadow:0 4px 0 #20262f,0 8px 18px rgba(0,0,0,.55)}"
rep(a, a + CSS)
# ══ 3. 특성 화면 — 위 설명 (돋보기 → 모든 단계) · 가운데 탭 4개 (아이콘 · 이름 · 단계 · 게이지) · 아래 강화 버튼 붙박이 ══
OLD = cut("    const trSheet = (pop, stepUp) => {", "    let ehSel = 'cash';")
NEW = r'''    const CH_TR2 = {   // c692: 특성 설명 · 지금/다음 · 단계별 (S = 단계 0 ~ 10 · L = 칸 0 ~ 30)
      start: { ds: '동료를 데리고 시작할 수 있습니다.', v: (S) => { const n = Math.ceil(S / 2), m = S && S % 2 === 0 ? 1 : 0; return `일반 좀비 ${n}마리 · 새끼 좀비 ${m}마리`; } },
      str: { ds: '충격에 더 잘 버티고 강한 힘으로 밀어붙입니다.', v: (S) => `미는 힘 ${S} · 버티는 힘 ${S}` },
      amp: { ds: '유전자를 얻을 때 보너스 유전자를 얻습니다.', v: (S) => `+${2 * S}%` },
      wpn: { ds: '다섯 종의 무기를 한 단계 더 강화시킬 수 있습니다.', v: (S) => `무기 강화 한도 ${chWpnCap(S)}단계` },
    };
    const trSheet = (pop, stepUp, lvOpen) => {   /* c692 */
      const tp = chTpLeft(), D = CH_TRD.find((d) => d.k === trSel) || CH_TRD[0], L = chTrait(D.k), S = Math.floor(L / 3), mx = L >= CH_TR_MAX, c = chTrCost(L), T = CH_TR2[D.k];
      const g30 = (n) => `<div class="tg30" data-n="${n}" style="display:flex;gap:3px;width:100%;margin:5px 0 0">${Array.from({ length: 10 }, (_, gi) => { const f = Math.max(0, Math.min(3, n - gi * 3)), dn = f === 3;
        return `<span class="tgg${dn ? ' dn' : ''}" style="flex:1;min-width:0;display:flex;gap:1px;padding:1px;border-radius:4px;box-sizing:border-box;${dn ? 'background:rgba(199,155,255,.25);box-shadow:0 0 0 1px #c79bff,0 0 6px rgba(199,155,255,.5)' : 'box-shadow:0 0 0 1px #343d4c'}">${[0, 1, 2].map((i) => `<i style="flex:1;min-width:0;height:9px;border-radius:2px;${i < f ? 'background:#c79bff' : 'background:#0d1118'}"></i>`).join('')}</span>`; }).join('')}</div>`;
      const de = D.k === 'wpn' ? chWpnStars(L, mx) : `<div class="de"><div><span>현재</span>${T.v(S)}</div>${S < 10 ? `<div><span>다음</span>${T.v(S + 1)}</div>` : ''}</div>`;
      const lv = lvOpen ? `<div class="lvp"><div class="lst">${Array.from({ length: 10 }, (_, i) => `<div class="${i + 1 === S ? 'cur' : ''}"><span>${i + 1}단계</span>${T.v(i + 1)}</div>`).join('')}</div><button class="cl" data-lvx="1">닫기</button></div>` : '';
      const row = (d) => { const l = chTrait(d.k), sl = Math.floor(l / 3); return `<button class="tt${d.k === D.k ? ' on' : ''}" data-sel="${d.k}"><span class="ic">${d.ic}</span><span class="tx"><span class="hd2"><span>${d.nm}</span><b>${l >= CH_TR_MAX ? 'MAX' : sl + '/10단계'}</b></span>${g30(l)}</span></button>`; };
      openSheet(`<div class="tr2"><div class="ds2"><div class="tx">${T.ds}</div>${de}<button class="mg" data-lv="1">${CH_MIS_MAG0}</button></div><div class="tl">${CH_TRD.map(row).join('')}</div>` +
        (mx ? `<button class="up" disabled>MAX</button>` : `<button class="up" data-tr="${D.k}" ${tp < c ? 'disabled' : ''}>강화 · ${CH_TP_I(18)} ${c}</button>`) + lv + `</div>`,
        (b) => { if (b.dataset.lv) { trSheet(null, false, true); return; } if (b.dataset.lvx) { trSheet(); return; } if (b.dataset.sel) { trSel = b.dataset.sel; trSheet(); return; }
          const k = b.dataset.tr; if (!k) return; const l = chTrait(k); if (l >= CH_TR_MAX || chTpLeft() < chTrCost(l)) return; CH_SV.tr[k] = l + 1; chSave(); { const m = ov.querySelector('.map'); draw(m ? m.scrollLeft : 0); } trSheet(k, (l + 1) % 3 === 0); });
      if (pop && sheet) {   // 강화 연출 — 방금 찬 칸이 톡 · 한 묶음이 다 차면 단계 글자가 팡
        const tt = sheet.querySelector('.tt.on'), cs = tt && tt.querySelectorAll('.tgg i'), c1 = cs && cs[L - 1]; if (c1 && c1.animate) c1.animate([{ transform: 'scale(2.4)', filter: 'brightness(2)' }, { transform: 'scale(1)', filter: 'brightness(1)' }], { duration: 260, easing: 'ease-out' });
        const lb = tt && tt.querySelector('.hd2 b'); if (stepUp && lb && lb.animate) lb.animate([{ transform: 'scale(1)', color: '#c79bff' }, { transform: 'scale(1.8)', color: '#ffd34d', offset: 0.35 }, { transform: 'scale(1)', color: '#c79bff' }], { duration: 650, easing: 'cubic-bezier(.2,1.6,.4,1)' });
        const tpn = ov.querySelector('.top .tpn'); if (tpn && tpn.animate) tpn.animate([{ transform: 'scale(1.6)', color: '#ff8a8a' }, { transform: 'scale(1)', color: '#fff' }], { duration: 400 });
      }
    };
'''
rep(OLD, NEW)
rep("  let trSel = 'start';", "  let trSel = 'start';\n  const CH_MIS_MAG0 = '<svg viewBox=\"0 0 24 24\" width=\"1em\" height=\"1em\"><circle cx=\"10\" cy=\"10\" r=\"6\" fill=\"none\" stroke=\"#e8eef5\" stroke-width=\"3\"/><path d=\"M14.5 14.5 20 20\" stroke=\"#e8eef5\" stroke-width=\"3.4\" stroke-linecap=\"round\"/></svg>';   // c692: 특성 설명 돋보기")
pathlib.Path('c692_patch.py').write_text('C692_R = ' + repr(R) + '\n'); print(len(R))
# ══ 4. 판 안 왼쪽 위 강화제 표시 — 원래 크기 (유전자 줄과 같은 13px) · 왼쪽 정렬 · 날아오는 그림도 작게 ══
R2 = []
a = 'gap:2px\\">${chEnhImg(k, 15)}<b style=\\"font-weight:800\\">'
a = a.replace('\\"', '"')
assert s.count(a) == 1, s.count(a); R2.append((a, a.replace('chEnhImg(k, 15)', 'chEnhImg(k, 13)').replace('gap:2px', 'gap:3px')))
b = "f.innerHTML = chEnhImg(k, 24); f.style.cssText = `position:absolute;left:${sx - 12}px;top:${sy - 12}px;"
assert s.count(b) == 1; R2.append((b, "f.innerHTML = chEnhImg(k, 18); f.style.cssText = `position:absolute;left:${sx - 9}px;top:${sy - 9}px;"))
c = "chEnhEl.style.cssText = 'position:absolute;left:max(16px, env(safe-area-inset-left, 0px));z-index:4;pointer-events:none;display:flex;align-items:center;gap:7px;"
assert s.count(c) == 1; R2.append((c, c.replace('display:flex;align-items:center;gap:7px;', 'display:flex;align-items:center;justify-content:flex-start;gap:8px;')))
R.extend(R2)
pathlib.Path('c692_patch.py').write_text('C692_R = ' + repr(R) + '\n'); print(len(R))
