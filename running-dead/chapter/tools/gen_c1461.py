import pathlib
s = pathlib.Path('c1460.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
# 1. 지도: 칸마다 쉬움 · 보통 · 어려움 동그라미를 가로로 (번호 줄 없앰 · 서브 미션 보석은 동그라미 오른쪽 아래 · 스페셜 보상은 어려움 동그라미에)
a = s.index('    const brDraw = () => {'); b = s.index('m.clientWidth / 2); } };\n', a) + len('m.clientWidth / 2); } };\n')
rep(s[a:b], r'''    const brDraw = () => { const m = ov.querySelector('.map'), I = m && m.querySelector('.in.brm'); if (!I) return;   /* c1461: 칸마다 쉬움 · 보통 · 어려움 동그라미를 가로로 (지도는 가로로 길게) */
      const B = chBrM(), H = Math.max(120, m.clientHeight), top = 30, bot = H - 82, pitch = Math.max(50, Math.min(92, (bot - top) / 2.4)), mid = Math.max(top + 26, (top + bot) / 2), LY = [mid - pitch, mid, mid + pitch], GW = 3 * 44 + 2 * 9 + 10, CW = GW + 62, X0 = 140 + GW / 2, W = X0 + 8 * CW + 80, cx = (c) => X0 + (c - 1) * CW, gl = (c) => cx(c) - (c === 9 ? 35 : GW / 2), gr = (c) => cx(c) + GW / 2;
      const reach = {}; for (let c = 1; c <= 9; c++) { const L = B.col[c].L; reach[c] = B.pk[c] !== undefined ? [B.pk[c]] : c === 1 ? L.slice() : L.filter((l) => (B.E[c - 1] || []).some((e) => e[1] === l && reach[c - 1].includes(e[0]))); }
      let s = `<svg class="bgl" width="${W}" height="${H}"><defs><linearGradient id="brg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#587a47"/><stop offset="1" stop-color="#4c6b3e"/></linearGradient></defs><rect width="${W}" height="${H}" fill="url(#brg)"/>`;
      for (let i = 0; i < 22; i++) { const x = (i * 157 + 40 + B.ch * 53) % W, y = 30 + (i * 71 + B.ch * 29) % Math.max(40, H - 100); s += `<ellipse cx="${x}" cy="${y}" rx="${26 + (i * 13) % 22}" ry="${12 + (i * 7) % 10}" fill="#3f5c33" opacity=".45"/>`; }
      s += `<path d="M0 ${H - 30}Q${W / 4} ${H - 42} ${W / 2} ${H - 32}T${W} ${H - 36}V${H}H0z" fill="#16324a"/>`;
      const ln = (x1, y1, x2, y2, st) => { const mx = (x1 + x2) / 2, d = `M${x1} ${y1}C${mx} ${y1} ${mx} ${y2} ${x2} ${y2}`; return `<path d="${d}" fill="none" stroke="#1d2218" stroke-width="8" stroke-linecap="round" opacity="${st === 'dim' ? 0.28 : 0.8}"/><path d="${d}" fill="none" stroke="${st === 'done' ? '#8dffbd' : st === 'next' ? '#fff' : '#e9dfb5'}" stroke-width="2.5" stroke-dasharray="${st === 'done' ? 'none' : '7 6'}" stroke-linecap="round" opacity="${st === 'dim' ? 0.25 : 1}"/>`; };
      s += ln(88, mid, gl(1), LY[1], B.pk[1] !== undefined ? 'done' : 'next');
      for (let c = 1; c < 9; c++) for (const [a, b] of B.E[c] || []) { const st = B.pk[c] === a && B.pk[c + 1] === b ? 'done' : B.pk[c] === a && B.pk[c + 1] === undefined && chBrC(c + '_' + a, 'e') ? 'next' : reach[c].includes(a) && reach[c + 1].includes(b) ? 'far' : 'dim'; s += ln(gr(c), LY[a], gl(c + 1), LY[b], st); }
      s += '</svg>';
      let h = s + `<div class="nd tn${!brS && selN === 0 ? ' seln' : ''}" data-tn="1" style="left:60px;top:${mid}px"><div class="nm">생체 연구소</div><div class="cbx"><i class="cb ${pre.tut ? '' : 'on'}${!brS && selN === 0 ? ' sel' : ''}" data-cb="t"></i></div></div>`;
      h += `<div class="nd tbn" data-tb="1" style="left:8px;top:8px;transform:none;flex-direction:row;align-items:center;gap:3px;padding:3px 5px;background:rgba(0,0,0,0.62);border-radius:14px;border:1px solid rgba(255,255,255,0.25)"><div style="font:900 10px system-ui,sans-serif;white-space:nowrap;color:#ffd34d">B 테스트</div>${['e', 'n', 'h', 'g'].map((q) => `<i class="tbd" data-tbd="${q}" style="width:24px;height:24px;border-radius:50%;box-sizing:border-box;border:2px solid ${(CH_SV.tbc || {})[q] ? '#ffd34d' : '#9aa3b0'};background:rgba(0,0,0,0.6);display:flex;align-items:center;justify-content:center;font:900 10px system-ui,sans-serif;font-style:normal;color:#fff;cursor:pointer">${{ e: '쉬', n: '보', h: '어', g: '무' }[q]}</i>`).join('')}</div>`;
      for (let c = 1; c <= 9; c++) { const col = B.col[c];
        for (const l of col.L) { const k = c + '_' + l, s2 = B.sp[k], st = B.pk[c] === l ? 'pk' : chBrAv(c, l) ? 'av' : reach[c].includes(l) ? 'far' : 'skip', Q = c === 9 ? ['h'] : ['e', 'n', 'h'];
          h += `<div class="bgp ${st}${c === 9 ? ' boss' : ''}" style="left:${cx(c)}px;top:${LY[l]}px">` + Q.map((q) => { const on = chBrC(k, q), sp = q === 'h' && (s2 || c === 9);
            const cls = 'bdc d' + q + (on ? ' on' : '') + (!on && !chBrOk(k, q) && st !== 'skip' ? ' lkd' : '') + (sp ? ' sp' : '') + (sp && B.got[k] ? ' got' : '') + (k === brS && q === selD ? ' sel' : '');
            const inn = c === 9 ? '<span class="ic">💀</span>' : sp ? `<span class="ic">${chBrSpI(s2, 30)}</span>${s2.k !== 'chr' ? `<span class="ct">×${s2.n}</span>` : ''}` : '';
            return `<i class="${cls}" data-bk="${k}" data-bq="${q}">${inn}${st === 'skip' ? '' : `<span class="gm">${CH_DIA(!chMisNeed(chBrK(k) + q), 19)}</span>`}</i>`; }).join('') + '</div>'; } }
      I.style.width = W + 'px'; I.innerHTML = h;
      if (!m.dataset.bs) { m.dataset.bs = '1'; const q = I.querySelector('.bdc.sel') || I.querySelector('.nd.tn'), g = q && q.closest('.bgp, .nd'); if (g) m.scrollLeft = Math.max(0, parseFloat(g.style.left) - m.clientWidth / 2); } };
''')
# 2. 패널 머리: 난이도 탭 버튼 없앰 → 글자로
a = s.index("let h = `<div class=\"hd one br\">"); b = s.index("`<div class=\"r\">${tb ?", a)
rep(s[a:b], "let h = `<div class=\"hd one br\"><div class=\"l\">${boss ? '대보스' : '스테이지 ' + c} · <span class=\"dn${d}\">${CH_DIF_NM[d]}</span></div>` + ")
# 3. 스페셜 보상은 어려움에서만
rep("sg = s && !B.got[k] ?", "sg = s && d === 'h' && !B.got[k] ?")
rep("if (CH_BR && win) { const B = chBrM()", "if (CH_BR && win && CH_DIF === 'h') { const B = chBrM()")   # c1461: 스페셜 · 대보스 보상 = 어려움 첫 클리어
# 4. 동그라미를 누르면 그 칸 · 그 난이도
rep("{ const bq = e.target.closest('.bnd'); if (bq) { brPick(bq.dataset.bk); return; } }", "{ const bq = e.target.closest('.bdc'); if (bq) { brPick(bq.dataset.bk, bq.dataset.bq); return; } }")
# 5. CSS
rep("#outg .brm svg.bgl{position:absolute;left:0;top:0}", "#outg .brm svg.bgl{position:absolute;left:0;top:0}\n" + r'''#outg .brm .bgp{position:absolute;transform:translate(-50%,-50%);display:flex;gap:9px;padding:5px;border-radius:30px;background:rgba(10,16,10,.4)}
#outg .brm .bgp.pk{background:rgba(255,211,77,.16);box-shadow:0 0 0 2px rgba(255,211,77,.55)}
#outg .brm .bgp.skip{opacity:.42}
#outg .brm .bdc{position:relative;width:44px;height:44px;border-radius:50%;box-sizing:border-box;border:3px solid #9aa3b0;background:rgba(0,0,0,.6);box-shadow:0 3px 8px rgba(0,0,0,.5);display:flex;align-items:center;justify-content:center;font-style:normal;cursor:pointer;transition:transform .12s}
#outg .brm .bdc::after{position:absolute;left:0;right:0;top:50%;transform:translateY(-50%);text-align:center;font:900 22px system-ui,sans-serif;color:#fff;line-height:1}
#outg .brm .bdc.on{background:#2e9e5b;border-color:#8dffbd}
#outg .brm .bdc.on::after{content:'✓'}
#outg .brm .bdc.lkd{opacity:.7}
#outg .brm .bdc.lkd::after{content:'🔒';font-size:17px}
#outg .brm .bdc.sp{border-color:#ffd34d;background:#231c08}
#outg .brm .bdc.sp.lkd{opacity:1}
#outg .brm .bdc.sp.lkd::after{display:none}
#outg .brm .bdc.sp.on{background:#2e9e5b;border-color:#8dffbd}
#outg .brm .bdc .ic{display:flex;align-items:center;justify-content:center}
#outg .brm .bdc.on .ic,#outg .brm .bdc.got .ic{opacity:.35}
#outg .brm .bdc .ct{position:absolute;right:-10px;top:-8px;min-width:20px;padding:1px 4px;border-radius:9px;background:#11161e;border:1.5px solid #ffd34d;font:900 10.5px system-ui,sans-serif;color:#ffd34d;text-align:center;box-sizing:border-box}
#outg .brm .bdc .gm{position:absolute;right:-7px;bottom:-7px;filter:drop-shadow(0 1px 2px rgba(0,0,0,.9))}
#outg .brm .bgp.boss .bdc{width:60px;height:60px;border-color:#ff6b6b;background:#2c0a0a;font-size:30px}
#outg .brm .bgp.boss .bdc.on{background:#2e9e5b;border-color:#8dffbd}
#outg .brm .bdc.sel{border-color:#ffd34d!important;box-shadow:0 0 0 3px rgba(255,211,77,.95),0 0 14px rgba(255,211,77,.85);transform:scale(1.12);z-index:2}
#outg .bd.full.chf .sh{display:flex;flex-direction:column;overflow:hidden;padding-bottom:6px}#outg .bd.full.chf .chs{flex:1 1 auto;height:auto;min-height:0}
#outg .bt .ugb,#outg .bt .ugb.ehb{flex:1 1 0!important;width:auto!important;min-width:0;max-width:128px}\n#outg[data-m=ug] .mid > .bd.full,#outg[data-m=trs] .mid > .bd.full,#outg[data-m=ehs] .mid > .bd.full,#outg[data-m=eqs] .mid > .bd.full{bottom:58px}\n#outg .mid > .sbt{position:absolute;left:0;right:0;bottom:0;height:58px;z-index:6;display:flex;gap:8px;padding:7px 10px;box-sizing:border-box;background:#11161e;border-top:2px solid #222b38}\n#outg .sbt .sbb{flex:1;position:relative;border:0;border-radius:12px;background:#1e2530;color:#8fa0b8;font:900 16px system-ui,sans-serif;display:flex;align-items:center;justify-content:center;gap:6px;cursor:pointer}\n#outg .sbt .sbb.on{background:#33435a;color:#fff;box-shadow:inset 0 -3px 0 #ffd34d}\n#outg .sbt .sbb .i{display:flex;font-size:17px}\n#outg .brm .bdc .gm svg{position:static;inset:auto;width:19px;height:19px}#outg .brm .bdc .ic svg{position:static;inset:auto;width:30px;height:30px}\n@media (max-height:620px){#outg .mid > .sbt{height:44px;padding:4px 10px}#outg .sbt .sbb{font-size:15px}#outg[data-m=ug] .mid > .bd.full,#outg[data-m=trs] .mid > .bd.full,#outg[data-m=ehs] .mid > .bd.full,#outg[data-m=eqs] .mid > .bd.full{bottom:44px}}\n#outg .hd.br .dne{color:#7fb0ff}#outg .hd.br .dnn{color:#ffd34d}#outg .hd.br .dnh{color:#ff6b6b}''')
# 6. 캐릭터 화면: 사용하기 · 융합 버튼은 하단 붙박이 (아이폰 아래 여백이 들어가 떠 있던 것)
rep("sheet.className = 'bd full';", "sheet.className = 'bd full' + (mode === 'chr' ? ' chf' : '');")
# 7. 테스트용: 캐릭터 4마리 한 번 넣어 주기 (나중에 지움)
rep("chChars().push(c); return c; };", "chChars().push(c); return c; };\n  if (!CH_SV.t1461) { CH_SV.t1461 = 1; for (const g of ['gun', 'helmet', 'shoes', 'bag']) chCharAdd(g); chSave(); }   /* c1461: 테스트용 캐릭터 4마리 (나중에 지움) */")
# 8. 아래 탭 4개 (캐릭터 · 성장 · 무기 · 상점) — 성장 → [성장 | 특성], 무기 → [강화 | 뽑기] 아래 붙박이 탭
a = s.index('<div class="bt"><button class="ugb chb'); b = s.index('</div>`;   /* c1041: 상점 탭', a)
rep(s[a:b], '<div class="bt"><button class="ugb chb${mode === \'chr\' ? \' on\' : \'\'}" data-chr="1"><span class="i">${chFig(chCharUse() ? chCharUse().g : [], 24)}</span>캐릭터</button><button class="ugb${SBG[mode] === \'g\' ? \' on\' : \'\'}" data-gg="g"><span class="i">💪</span>성장${chLvPend() > 0 || chTrCan() ? `<span class="bd2 dot"></span>` : \'\'}</button><button class="ugb ehb${SBG[mode] === \'w\' ? \' on\' : \'\'}" data-gg="w"><span class="i">${chEnhImg(\'taser\', 20)}</span>무기${chEuCan() > 0 || CH_EU_TABS.some(chEuFree) || chWpCanMg() ? `<span class="bd2 dot"></span>` : \'\'}</button><button class="ugb shb${mode === \'shop\' ? \' on\' : \'\'}" data-shop="1"><span class="i">🏪</span>상점${shDot() ? `<span class="bd2 dot"></span>` : \'\'}</button>')
rep("    const tabOn = () => { ov.dataset.m = mode || 'map';   /* c1043 */ tabDots();", """    const SBG = { ug: 'g', trs: 'g', ehs: 'w', eqs: 'w' }, sbLast = { g: 'ug', w: 'ehs' };   /* c1461: 아래 탭 묶음 — 마지막에 본 칸을 기억 */
    const sbtSync = () => { const M = ov.querySelector('.mid'); if (!M) return; let t = M.querySelector(':scope > .sbt'); const g = SBG[mode]; if (!g) { if (t) t.remove(); return; } sbLast[g] = mode;
      if (!t) { t = document.createElement('div'); t.className = 'sbt'; M.appendChild(t); }
      const L = g === 'g' ? [['ug', '💪', '성장', chLvPend() > 0], ['trs', CH_TP_I(18), '특성', chTrCan()]] : [['ehs', chEnhImg('taser', 18), '강화', chEuCan() > 0 || CH_EU_TABS.some(chEuFree)], ['eqs', CH_GEM_I(18), '뽑기', chWpCanMg()]];
      t.innerHTML = L.map(([m, i, n, d]) => `<button class="sbb${m === mode ? ' on' : ''}" data-sb="${m}"><span class="i">${i}</span>${n}${d ? '<span class="bd2 dot"></span>' : ''}</button>`).join(''); };
    const tabOn = () => { ov.dataset.m = mode || 'map';   /* c1043 */ sbtSync(); tabDots();""")
rep("(b.dataset.chr && mode === 'chr') || (b.dataset.ug && mode === 'ug') || (b.dataset.trs && mode === 'trs') || (b.dataset.ehs && mode === 'ehs') || (b.dataset.eqs && mode === 'eqs') ||", "(b.dataset.chr && mode === 'chr') || (b.dataset.gg && SBG[mode] === b.dataset.gg) ||")
a = s.index('    const tabDots = () => {'); b = s.index('};', a) + 2
rep(s[a:b], """    const tabDots = () => { const g = chLvPend() > 0, t = chTrCan(), e = chEuCan() > 0 || CH_EU_TABS.some(chEuFree), w = chWpCanMg(); dotSet('.bt .ugb[data-gg="g"]', g || t); dotSet('.bt .ugb[data-gg="w"]', e || w); dotSet('.sbt [data-sb="ug"]', g); dotSet('.sbt [data-sb="trs"]', t); dotSet('.sbt [data-sb="ehs"]', e); dotSet('.sbt [data-sb="eqs"]', w); };""")
rep("chTpFly(sheet); dotSet('.bt .trb', chTrCan())", "chTpFly(sheet); tabDots()", 2)
rep("      dotSet('.bt .ugb[data-ug]', chLvPend() > 0);", "      tabDots();")
rep("card: '.bt .eqb'", "card: '.bt .ehb'")
rep("      ov.innerHTML = h;\n      if (mode !== 'set'", "      ov.innerHTML = h; sbtSync();\n      if (mode !== 'set'")
rep("if (b) { if (b.dataset.chr) setMode('chr');", "if (b) { if (b.dataset.sb) { if (mode !== b.dataset.sb) setMode(b.dataset.sb); } else if (b.dataset.gg) setMode(SBG[mode] === b.dataset.gg ? mode : sbLast[b.dataset.gg]); else if (b.dataset.chr) setMode('chr');")
# 9. 뽑기 — 하위 탭 줄만큼 판이 낮아져서, 아주 작은 화면에서는 카드가 전 최소보다 조금 더 작아질 수 있게 (k 최저 0 → -0.12)
rep("let k = Math.max(0, Math.min(1, (g.clientHeight - (50 * n + 51)) / D));", "let k = Math.max(-0.12, Math.min(1, (g.clientHeight - (50 * n + 51)) / D));")
rep("for (let t = 0; t < 3 && over > 0 && k > 0; t++) { k = Math.max(0, k - (over + 1) / D);", "for (let t = 0; t < 3 && over > 0 && k > -0.12; t++) { k = Math.max(-0.12, k - (over + 1) / D);")
pathlib.Path('c1461_patch.py').write_text('C1461_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
