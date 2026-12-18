import pathlib
s = pathlib.Path('c1467.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
# ── 스페셜 보상: 칸마다 하나씩 · 캐릭터는 3칸마다 (3 · 6 · 대보스 9) · 유전자 없음 ──
rep("""    const sp = {}; for (const c of [3, 6]) for (const l of col[c].L) { const r = R(['chr', 'chr', 'chr', 'cat', 'gem', 'gene']); sp[c + '_' + l] = r === 'chr' ? { k: r, g: R(CH_CG_K) } : r === 'cat' ? { k: r, n: 3 } : r === 'gem' ? { k: r, n: 100 } : { k: r, n: 1500 }; }   // 3칸마다 스페셜 보상 (임시)
    return { ch, col, E, sp, pk: {}, got: {}, last: '1_1' }; };""",
"""    const sp = chBrSpGen(col);   // c1468: 칸마다 스페셜 (캐릭터는 3칸마다)
    return { ch, col, E, sp, spv: 2, pk: {}, got: {}, last: '1_1' }; };
  const chBrSpGen = (col) => { const R = (a) => a[Math.floor(Math.random() * a.length)], sp = {};   /* c1468: 유전자는 절대 스탯이라 스페셜에서 뺀다 · 보석 60 / 특성 포인트 10 / 강화제 200 / 촉매제 2 (대략 보석 50~60어치) */
    for (let c = 1; c <= 8; c++) for (const l of col[c].L) sp[c + '_' + l] = c % 3 === 0 ? { k: 'chr', g: R(CH_CG_K) } : R([{ k: 'gem', n: 60 }, { k: 'tp', n: 10 }, { k: 'enh', n: 200 }, { k: 'cat', n: 2 }]);
    return sp; };""")
rep("""  const chBrM = () => { if (!CH_SV.br || !CH_SV.br.col) { CH_SV.br = chBrGen(1); chSave(); } return CH_SV.br; };""",
"""  const chBrM = () => { if (!CH_SV.br || !CH_SV.br.col) { CH_SV.br = chBrGen(1); chSave(); }
    if (CH_SV.br.spv !== 2) { const B = CH_SV.br, o = B.sp || {}; B.sp = chBrSpGen(B.col); for (const k in o) if (B.got[k]) B.sp[k] = o[k]; B.spv = 2; chSave(); }   /* c1468: 이미 있는 지도도 새 스페셜로 (받은 칸은 그대로) */
    return CH_SV.br; };""")
rep("""  const chBrSpTxt = (s) => s.k === 'chr' ? CH_CG[s.g][0] : s.k === 'cat' ? '촉매제 ' + s.n : s.k === 'gem' ? '보석 ' + s.n : '유전자 ' + s.n;""",
"""  const chBrSpTxt = (s) => s.k === 'chr' ? CH_CG[s.g][0] : s.k === 'cat' ? '촉매제 ' + s.n : s.k === 'gem' ? '보석 ' + s.n : s.k === 'tp' ? '특성 포인트 ' + s.n : s.k === 'enh' ? '강화제 ' + s.n : '유전자 ' + s.n;""")
rep("""s.k === 'gem' ? CH_GEM_I(Math.round(w * 0.58)) : CH_GENE_I(Math.round(w * 0.58));""",
"""s.k === 'gem' ? CH_GEM_I(Math.round(w * 0.58)) : s.k === 'tp' ? CH_TP_I(Math.round(w * 0.62)) : s.k === 'enh' ? chEnhImg('taser', Math.round(w * 0.72)) : CH_GENE_I(Math.round(w * 0.58));""")
rep("""else if (s.k === 'gem') CH_SV.gem = (CH_SV.gem || 0) + s.n; else CH_SV.genes += s.n; };""",
"""else if (s.k === 'gem') CH_SV.gem = (CH_SV.gem || 0) + s.n; else if (s.k === 'tp') CH_SV.tpB = (CH_SV.tpB || 0) + s.n; else if (s.k === 'enh') { CH_SV.enh = CH_SV.enh || {}; for (let i = 0; i < s.n; i++) { const k = CH_EU_TABS[Math.floor(Math.random() * CH_EU_TABS.length)]; CH_SV.enh[k] = (CH_SV.enh[k] || 0) + 1; } } else CH_SV.genes += s.n; };""")
rep("""  const chTpAll = () => chUpLv('hp') + chUpLv('ahp') + chUpLv('atk') + CH_TP_CLR""", """  const chTpAll = () => (CH_SV.tpB || 0) /* c1468: 스페셜 보상 특성 포인트 */ + chUpLv('hp') + chUpLv('ahp') + chUpLv('atk') + CH_TP_CLR""")
rep("""if (s.k === 'boss') { CH_SV.genes += 3000; CH_SV.gem = (CH_SV.gem || 0) + 100; CH_SV.cat = (CH_SV.cat || 0) + 2; R.push(['👑', '대보스 보상 · 💎+100 · 촉매제 +2', 3000, true]); }""",
"""if (s.k === 'boss') { const bg = CH_CG_K[Math.floor(Math.random() * CH_CG_K.length)]; chCharAdd(bg); CH_SV.gem = (CH_SV.gem || 0) + 100; CH_SV.cat = (CH_SV.cat || 0) + 2; R.push(['👑', '대보스 보상 · ' + CH_CG[bg][0] + ' · 💎+100 · 촉매제 +2', 0, true]); }   /* c1468: 유전자 3000 빼고 캐릭터 (3칸마다 캐릭터) */""")
rep("""`<span class="spc">👑 대보스 보상</span>`""", """`<span class="spc">👑 대보스 보상 · 캐릭터</span>`""")
# ── 캐릭터 화면: 10직업 다 · 얻은 것만 사용 · 안 얻은 건 미리 보기 · 같은 캐릭터는 ×N으로 쌓기 ──
rep("let chrSel = null, chrFz = false, chrMat = null, chrCat = 0;", "let chrSel = null, chrFz = false, chrMat = null, chrCat = 0, chrPv = null;\n    const chrKey = (c) => c.g.slice().sort().join(','), chrStk = (L) => { const M = new Map(); for (const c of L) { const k = chrKey(c); if (!M.has(k)) M.set(k, []); M.get(k).push(c); } return M; };   /* c1468: 장비가 같은 캐릭터는 한 칸에 ×N */")
rep("if (mode === 'chr') { chrFz = false; chrSel = null; chrSheet(); }", "if (mode === 'chr') { chrFz = false; chrSel = null; chrPv = null; chrSheet(); }")
rep("""      chrSel = uid; const sel = use, g = sel ? sel.g : [];
      let h = `<div class="chs"><div class="chtop"><div class="chbig">${chFig(g, 136)}</div><div class="chin"><div class="chnm"><b>${chCharNm(sel)}</b><span class="ut">사용 중</span></div>""",
"""      chrSel = uid; if (chrPv && L.some((c) => c.g.length === 1 && c.g[0] === chrPv)) chrPv = null; const pv = chrPv, sel = pv ? null : use, g = pv ? [pv] : sel ? sel.g : [];   /* c1468: 안 얻은 캐릭터는 미리 보기만 */
      let h = `<div class="chs"><div class="chtop"><div class="chbig">${chFig(g, 136)}</div><div class="chin"><div class="chnm"><b>${pv ? CH_CG[pv][0] : chCharNm(sel)}</b>${pv ? '<span class="ut mis">미보유</span>' : '<span class="ut">사용 중</span>'}</div>""")
rep("""<span class="k2">누르면 선택 · 한 번 더 누르면 해제</span></div><div class="chl">`;""", """<span class="k2">누르면 선택 · 한 번 더 누르면 해제</span></div><div class="chl">`; const M = chrStk(L), cds = CH_CG_K.map((k) => M.get(k) || k); for (const st of M.values()) if (st[0].g.length > 1) cds.push(st);""")
rep("""      h += (L.length ? '' : '<div class="k2" style="grid-column:1/-1;text-align:center;padding:18px 0">보유 캐릭터가 없습니다</div>') + L.map((c) => { const id = c.id; return `<button class="chc${id === uid ? ' sel' : ''}" data-cid="${id}"><span class="ckb${id === uid ? ' on' : ''}"></span>${c && c.g.length > 1 ? `<span class="gn">${c.g.length}</span>` : ''}${chFig(c ? c.g : [], 62)}<span class="nm2">${chCharNm(c)}</span></button>`; }).join('') + '</div>';""",
"""      h += cds.map((x) => { if (typeof x === 'string') return `<button class="chc mis${pv === x ? ' pv' : ''}" data-cpv="${x}">${chFig([x], 62)}<span class="nm2">${CH_CG[x][0]}</span><span class="fzno">미보유</span></button>`;
        const on = x.some((c) => c.id === uid), id = on ? uid : x[0].id; return `<button class="chc${on && !pv ? ' sel' : ''}" data-cid="${id}"><span class="ckb${on ? ' on' : ''}"></span>${x.length > 1 ? `<span class="gn">×${x.length}</span>` : ''}${chFig(x[0].g, 62)}<span class="nm2">${chCharNm(x[0])}</span></button>`; }).join('') + '</div>';""")
rep("""<button class="mbt p" data-cfz="1" ${!sel ? 'disabled""", """<button class="mbt p" data-cfz="1" ${pv ? 'disabled data-why="보유하지 않은 캐릭터입니다"' : !sel ? 'disabled""")
rep("""<button class="mbt r dz" data-cdis="1" ${sel ? '' : 'disabled data-why="분해할 캐릭터를 먼저 선택하세요"'}>""", """<button class="mbt r dz" data-cdis="1" ${pv ? 'disabled data-why="보유하지 않은 캐릭터입니다"' : sel ? '' : 'disabled data-why="분해할 캐릭터를 먼저 선택하세요"'}>""")
rep("""const ci = +b.dataset.cid || 0; CH_SV.chU = ci === CH_SV.chU ? 0 : ci; chSave(); chrRedraw();""", """const ci = +b.dataset.cid || 0, wp = chrPv; chrPv = null; CH_SV.chU = !wp && ci === CH_SV.chU ? 0 : ci; chSave(); chrRedraw();""")
rep("""        if (b.dataset.cfz && sel) {""", """        if (b.dataset.cpv) { const l = sheet && sheet.querySelector('.chl'), sc = l ? l.scrollTop : 0; chrPv = chrPv === b.dataset.cpv ? null : b.dataset.cpv; chrRedraw(); const l2 = sheet && sheet.querySelector('.chl'); if (l2) l2.scrollTop = sc; return; }
        if (b.dataset.cfz && sel) {""")
rep("""const i = chChars().indexOf(sel); if (i >= 0) chChars().splice(i, 1); CH_SV.chU = 0;""", """const i = chChars().indexOf(sel), sk = chrKey(sel); if (i >= 0) chChars().splice(i, 1); { const nx = chChars().find((c) => chrKey(c) === sk); CH_SV.chU = nx ? nx.id : 0; }   /* c1468: 쌓인 게 남아 있으면 하나 줄어든 채로 계속 사용 */""")
# ── 교체 창: 얻은 캐릭터만 (쌓인 건 ×N) ──
rep("""          CH_CG_K.forEach((k) => { const own = L.filter((c) => c.g.length === 1 && c.g[0] === k); if (own.length) cs.push(...own); else cs.push({ id: -1, g: [k], miss: 1 }); });
          cs.push(...L.filter((c) => c.g.length > 1));""", """          cs.push(...chrStk(L.filter((c) => c.id !== A.id)).values());   /* c1468: 얻은 캐릭터만 */""")
rep("""${cs.map((c) => { const ok = !c.miss && chrOk(A, c), why = c.miss ? '미보유' : c === A ? '융합 대상' : !ok ? '장비 겹침' : ''; return `<button class="chc${ok && c.id === ms ? ' sel' : ''}${ok ? '' : ' no'}" ${ok ? `data-mid="${c.id}"` : 'disabled'}>${ok ? `<span class="ckb${c.id === ms ? ' on' : ''}"></span>` : ''}${chFig(c.g, 54)}<span class="nm2">${c.miss ? CH_CG[c.g[0]][0] : chCharNm(c)}</span>${why ? `<span class="fzno">${why}</span>` : ''}</button>`; }).join('')}""",
"""${cs.map((st) => { const c = st.find((x) => x.id === ms) || st[0], ok = chrOk(A, c), on = ok && c.id === ms; return `<button class="chc${on ? ' sel' : ''}${ok ? '' : ' no'}" ${ok ? `data-mid="${c.id}"` : 'disabled'}>${ok ? `<span class="ckb${on ? ' on' : ''}"></span>` : ''}${st.length > 1 ? `<span class="gn">×${st.length}</span>` : ''}${chFig(c.g, 54)}<span class="nm2">${chCharNm(c)}</span>${ok ? '' : '<span class="fzno">장비 겹침</span>'}</button>`; }).join('')}""")
rep("""#outg .fzg .chc .fzno{""", """#outg .chl .chc.mis{filter:grayscale(1) brightness(.5);background:#151a21;border-color:#1c222b}#outg .chl .chc.mis.pv{filter:grayscale(1) brightness(.85);border-color:#c6cfdc}#outg .chnm .ut.mis{background:#5a6676;color:#fff}#outg .chl .chc .fzno{font:900 10.5px system-ui,sans-serif;color:#c6cfdc;margin-top:1px}#outg .fzg .chc .fzno{""")
pathlib.Path('c1468_patch.py').write_text('C1468_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
