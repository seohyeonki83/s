import pathlib
s = pathlib.Path('c1496.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
def cut(a, b):   # a 로 시작해서 b 바로 앞까지 (원본에서 잘라 온다)
    i = s.index(a); j = s.index(b, i); return s[i:j]

# ── 1. 결과 창: 이번 정산에서 새로 받은 보상 = 정산 앞뒤 차이 → 지도 연출 열쇠에 실어 보낸다 (갈래 칸도 다시 클리어 연출)
rep("  let chFirstClr = false;\n",
    "  let chFirstClr = false;\n"
    "  const chFlSnap = () => ({ genes: CH_SV.genes || 0, gem: CH_SV.gem || 0, cat: CH_SV.cat || 0, tp: chTpAll(), enh: Object.values(CH_SV.enh || {}).reduce((t, n) => t + (+n || 0), 0), en: typeof CH_SV.en === 'number' ? CH_SV.en : 0, chr: chChars().length, sub: Object.keys(CH_SV.sub || {}).length, got: !!(CH_BR && chBrM().got[CH_BR.k]) });   /* c1497: 클리어 보상 연출 — 정산 앞뒤로 재서 차이를 낸다 */\n")
rep("    const R = []; let add = 0;\n",
    "    const R = []; let add = 0; const fl0 = win ? chFlSnap() : null;   /* c1497 */\n")
rep("    CH_SV.genes += add; chSave();\n    const G = CH_GENE_I(16);",
    "    CH_SV.genes += add; chSave();\n"
    "    if (fl0) { const a = chFlSnap(), F = [], dl = (k) => Math.round(a[k] - fl0[k]);   /* c1497: 지도에서 칸이 팡 터질 때 튀어나와 탭으로 날아갈 보상 (첫 클리어 · 서브 미션 · 스페셜 · 대보스 · 기금 · 패스) — 판 안에서 주운 것은 뺀다 */\n"
    "      for (const k of ['genes', 'tp', 'gem', 'enh', 'cat', 'en']) if (dl(k) > 0) F.push(k + '.' + dl(k));\n"
    "      for (const c of chChars().slice(fl0.chr)) if (c && c.g && c.g[0]) F.push('chr.' + c.g[0]);\n"
    "      if (CH_TUT) { if (chAnimKey === 'rd-anim:t') chAnimKey += ':' + F.join(','); }\n"
    "      else if (CH_BR && chFirstClr) chAnimKey = 'rd-anim:b:' + CH_BR.k + ':' + CH_DIF + ':' + (a.sub > fl0.sub ? 's' : '') + (a.got && !fl0.got ? 'g' : '') + ':' + F.join(','); }   /* c1460에서 갈래 칸은 연출 열쇠를 비워 둬서 클리어 연출이 안 나왔다 */\n"
    "    const G = CH_GENE_I(16);")

# ── 2. 연출 열쇠 읽기
rep("  const chBrTitle = () => {",
    "  const chAnimParse = (nm) => { const p = nm.split(':'), rw = (t) => (t || '').split(',').map((q) => q.split('.')).filter((q) => q.length === 2 && (q[0] === 'chr' ? !!CH_CG[q[1]] : ['genes', 'tp', 'gem', 'enh', 'cat', 'en'].includes(q[0]) && +q[1] > 0)).map(([k, v]) => (k === 'chr' ? { k, g: v } : { k, n: Math.round(+v) }));   /* c1497: 클리어 연출 열쇠 — 'rd-anim:t:보상' 튜토리얼 · 'rd-anim:b:칸:난이도:표시:보상' 갈래 칸 (표시 s = 서브 미션도 이번에 · g = 스페셜도 이번에) · 'rd-anim:번호:난이도' 옛 지도 */\n"
    "    if (p[1] === 't') return { t: true, rw: rw(p[2]) };\n"
    "    if (p[1] === 'b') { const k = p[2] || '', d = p[3], [c, l] = k.split('_').map(Number), B = chBrM(); if (!B.col[c] || !B.col[c].L.includes(l) || !CH_DIF_NM[d] || !CH_SV.clr[chBrK(k) + d]) return null; return { b: k, d, sub: (p[4] || '').includes('s'), got: (p[4] || '').includes('g'), rw: rw(p[5]) }; }\n"
    "    return { n: +p[1], d: p[2] }; };\n"
    "  const chBrTitle = () => {")
rep("const anim = nm.startsWith('rd-anim:') ? (nm === 'rd-anim:t' ? { t: true } : { n: +nm.split(':')[1], d: nm.split(':')[2] }) : null;",
    "const anim = nm.startsWith('rd-anim:') ? chAnimParse(nm) : null;   /* c1497 */")

# ── 3. 지도: 연출 전 모습 (방금 깬 동그라미 · 방금 받은 서브 미션 · 스페셜은 도장이 박힐 때까지 받기 전 모습) · 연출 동안은 방금 깬 칸을 고른 채로
rep("const pre = { hide: anim && !anim.t ? anim.n + anim.d : null, tut: !!(anim && anim.t), lock: null };",
    "const pre = { hide: anim && anim.b ? chBrK(anim.b) + anim.d : anim && !anim.t ? anim.n + anim.d : null, tut: !!(anim && anim.t), lock: null, brk: anim && anim.b ? anim.b : null, brs: !!(anim && anim.b && anim.sub), brg: !!(anim && anim.b && anim.got) };   /* c1497: brk · brs · brg = 갈래 칸 */")
rep("let brS = null; if (!(anim && anim.t)) { chBrM(); brS = chBrDef(); selN = 1; selD = chBrDefD(brS); }",
    "let brS = null; if (!(anim && anim.t)) { chBrM(); brS = chBrDef(); selN = 1; selD = chBrDefD(brS); if (anim && anim.b) { brS = anim.b; selD = anim.d; }   /* c1497: 클리어 연출 동안은 방금 깬 칸 */ }")
rep("    const brDraw = () => { const m = ov.querySelector('.map'), I = m && m.querySelector('.in.brm'); if (!I) return;",
    "    const brPre = (fn) => { if (!pre.brk || !pre.hide) return fn();   /* c1497: 클리어 연출 전 모습으로 그린다 — 그리는 동안만 방금 생긴 기록을 잠깐 가린다 (저장은 안 건드린다 · 끝나면 그대로 돌려놓는다) */\n"
    "      const B = chBrM(), hk = pre.hide, S = CH_SV.sub || {}, v = CH_SV.clr[hk], g = B.got[pre.brk], s0 = S[hk + '0'], s1 = S[hk + '1'];\n"
    "      chSave.hold = 1; delete CH_SV.clr[hk]; if (pre.brg) delete B.got[pre.brk]; if (pre.brs) { delete S[hk + '0']; delete S[hk + '1']; }   // 가린 채로는 저장되지 않게 막아 둔다\n"
    "      try { return fn(); } finally { if (v !== undefined) CH_SV.clr[hk] = v; if (pre.brg && g !== undefined) B.got[pre.brk] = g; if (pre.brs) { if (s0 !== undefined) S[hk + '0'] = s0; if (s1 !== undefined) S[hk + '1'] = s1; } chSave.hold = 0; } };\n"
    "    const brDraw = () => brPre(brDraw0);\n"
    "    const brDraw0 = () => { const m = ov.querySelector('.map'), I = m && m.querySelector('.in.brm'); if (!I) return;")
rep("P.innerHTML = `<div class=\"sh\">${brS ? brHtml(brS, selD) : stageHtml(selN, selD)}</div>`; P.scrollTop = 0; fitMap();",
    "P.innerHTML = `<div class=\"sh\">${brS ? brPre(() => brHtml(brS, selD)) /* c1497 */ : stageHtml(selN, selD)}</div>`; P.scrollTop = 0; fitMap();")

# ── 4. 연출이 끝난 뒤: 다음에 할 칸이 화면 밖일 때만 그쪽으로 (옛 지도용 이동을 갈래 지도용으로)
rep("if (anim) chOgAnim(ov, anim, pre, () => { const a0 = anim; anim = null; pre.hide = null; pre.tut = false; pre.lock = null;",
    "if (anim) chOgAnim(ov, anim, pre, () => { const a0 = anim; anim = null; pre.hide = null; pre.tut = false; pre.lock = null; pre.brk = null; pre.brs = pre.brg = false;   /* c1497 */")
old_scroll = cut("      { const m = ov.querySelector('.map'), nd = ov.querySelector(selN ? `.nd[data-st=", "   /* c678: 연출이 끝나면 다음에 할 곳을 고른 채로 */")
assert old_scroll.endswith("requestAnimationFrame(f); } } } });"), old_scroll[-80:]
rep(old_scroll,
    "      { const m = ov.querySelector('.map'), q = m && m.querySelector('.bdc.sel'), g = q && q.closest('.bgp'), a = g && g.getBoundingClientRect(), b = m && m.getBoundingClientRect();   /* c1497: 다음에 할 칸이 화면 밖으로 잘릴 때만 그쪽으로 옮긴다 (잠금 풀리는 연출 · 카메라 왕복은 없다) */\n"
    "        if (g && (a.left < b.left + 6 || a.right > b.right - 6)) { const to = Math.max(0, Math.min(m.scrollWidth - m.clientWidth, parseFloat(g.style.left) - m.clientWidth / 2)), x0 = m.scrollLeft, t0 = performance.now(); if (Math.abs(to - x0) > 2) { const f = (t) => { const k = Math.min(1, (t - t0) / 600), e = k < 0.5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2; m.scrollLeft = x0 + (to - x0) * e; if (k < 1 && m.isConnected) requestAnimationFrame(f); }; requestAnimationFrame(f); } } } }, clrFly);")

# ── 5. 도장 연출: 갈래 칸 동그라미에 박는다 · 다음 스테이지로 카메라 → 자물쇠 해금은 뺀다 · 박히는 순간 보상이 날아간다
rep("  function chOgAnim(ov, anim, pre, done) {",
    "  function chOgAnim(ov, anim, pre, done, fly) {   /* c1497: 갈래 칸 동그라미에도 박는다 · '다음 스테이지로 카메라 → 자물쇠 해금'은 뺐다 · 도장이 박히는 순간 fly가 보상을 날린다 (fly = 다 박힐 때까지 걸리는 ms) */")
old_pan = cut("    const pan = (x, ms) => new Promise(", "    const ctr = (el) => {")
rep(old_pan, "")
rep("cb = ov.querySelector(`.cb[data-cb=\"${anim.t ? 't' : anim.n + anim.d}\"]`);",
    "cb = anim.b ? ov.querySelector(`.bdc[data-bk=\"${anim.b}\"][data-bq=\"${anim.d}\"]`) /* c1497 */ : ov.querySelector(`.cb[data-cb=\"${anim.t ? 't' : anim.n + anim.d}\"]`);")
rep("      const x0 = map.scrollLeft;\n      if (cb) {\n",
    "      let fw = 0;\n      if (cb) {\n")
rep("        cb.classList.add('on'); cb.animate([{ transform: 'scale(2.2)' }, { transform: 'scale(1)' }], { duration: 400, easing: 'ease-out' });\n",
    "        cb.classList.add('on'); cb.animate([{ transform: 'scale(2.2)' }, { transform: 'scale(1)' }], { duration: 400, easing: 'ease-out' });\n"
    "        fw = (fly && fly(cb, anim)) || 0;   /* c1497: 팡 — 보상이 튀어나와 제 탭으로 */\n")
rep("        await wait(550); st.remove();\n      }\n",
    "        await wait(550); st.remove();\n"
    "        if (fw > 1650) await wait(fw - 1650);   /* c1497: 마지막 보상이 박힐 때까지 */\n"
    "      }\n")
old_nx = cut("      const nx = pre.lock && ov.querySelector(", "      await wait(200);\n      blk.remove(); done();")
assert old_nx.count("await pan(") == 2, old_nx.count("await pan(")
rep(old_nx, "")

# ── 6. 보상 날리기 (지도 화면 안 — 성장 레벨 보상 연출의 도우미를 같이 쓴다)
rep("    const gvClaim = () => {   // 도달한 보상 하나 받기",
    "    const clrFly = (from, an) => {   /* c1497: 스테이지 클리어 — 도장이 박히는 순간 받은 보상이 그 칸에서 다 같이 팡 튀어나왔다가, 쓰이는 탭으로 하나씩 날아가 박힌다 (유전자 · 특성 포인트 → 성장 / 보석 (뽑기) · 강화제 → 무기 / 캐릭터 · 촉매제 → 캐릭터 / 에너지 → 위 에너지 칸). 마지막 것이 박힐 때까지의 시간(ms)을 돌려준다 */\n"
    "      const rw = (an && an.rw) || []; if (!rw.length || !from || !from.animate) return 0;\n"
    "      { const gm = pre.brs && from.querySelector('.gm'); if (gm) { gm.innerHTML = CH_DIA(true, 19); gm.animate([{ transform: 'scale(2.6)' }, { transform: 'scale(1)' }], { duration: 380, easing: 'ease-out' }); } }   // 서브 미션 마름모도 이때 찬다\n"
    "      const P = gvCtr(from), x0 = P[0], y0 = P[1], VW = window.innerWidth, VH = window.innerHeight;\n"
    "      const DST = { genes: '.bt .ugb[data-gg=\"g\"]', tp: '.bt .ugb[data-gg=\"g\"]', gem: '.bt .ugb[data-gg=\"w\"]', enh: '.bt .ugb[data-gg=\"w\"]', chr: '.bt .chb', cat: '.bt .chb', en: '.top .enw' };\n"
    "      const COL = { genes: '#7fe3ff', tp: '#c79bff', gem: '#4fd6ff', enh: '#8dffbd', chr: '#ffd34d', cat: '#dfe7f2', en: '#ffd34d' };\n"
    "      const ICO = (r, j, w) => r.k === 'chr' ? chFig([r.g], Math.round(w * 1.95)) : r.k === 'genes' ? CH_GENE_I(w) : r.k === 'tp' ? CH_TP_I(w) : r.k === 'gem' ? CH_GEM_I(w) : r.k === 'cat' ? CH_CAT_I(w) : r.k === 'en' ? CH_EN_I(w) : chEnhImg(CH_EU_TABS[j % CH_EU_TABS.length], w + 4);\n"
    "      const tgt = (dst) => gvCtr(dst.querySelector('.i') || dst.querySelector('svg, img') || dst);\n"
    "      const L = []; for (const r of rw) { const dst = ov.querySelector(DST[r.k]); if (!dst) continue; const K = r.k === 'chr' ? 1 : r.k === 'genes' ? 5 : r.k === 'gem' ? (r.n >= 100 ? 6 : r.n >= 60 ? 5 : 4) : Math.max(1, Math.min(r.k === 'cat' || r.k === 'en' ? 3 : r.k === 'tp' ? 4 : 5, r.n)); for (let j = 0; j < K; j++) L.push({ r, j, dst, first: j === 0 }); }\n"
    "      const N = L.length; if (!N) return 0;\n"
    "      const T1 = 300, HOLD = 240, GAP = 62, T2 = 460, slot = new Map(), a0 = Math.random() * Math.PI * 2;   // 튀어나오기 0.3초 (다 같이) → 잠깐 떠 있다가 → 0.06초 간격으로 하나씩 출발 → 0.46초 날아감\n"
    "      const land = (q) => { const dst = q.dst; if (!dst.isConnected) return; const C = tgt(dst), col = COL[q.r.k], big = q.r.k === 'chr';   // 박힐 때마다 탭이 튕기고 · 고리 · 반짝이\n"
    "        gvBump(dst); gvRing(C[0], C[1], big ? 96 : 50, col); gvStars(C[0], C[1], big ? 9 : 3, big ? 46 : 26, [col, '#fff']);\n"
    "        if (!q.first) return; const n = slot.get(dst) || 0; slot.set(dst, n + 1); const B2 = dst.getBoundingClientRect(), top = !!dst.closest('.top'), y = top ? B2.bottom + 16 + n * 22 : B2.top - 14 - n * 22;   // 종류마다 처음 박힐 때 '+수량' (같은 탭이면 위로 쌓는다)\n"
    "        const f = gvFx('pl', B2.left + B2.width / 2, y, `<span style=\"display:flex;align-items:center;gap:3px\">${ICO(q.r, 0, 15)}${q.r.k === 'chr' ? CH_CG[q.r.g][0] : '+' + q.r.n}</span>`); f.style.color = col; { const hw = f.offsetWidth / 2 + 4, cx = B2.left + B2.width / 2; f.style.left = Math.max(hw, Math.min(VW - hw, cx)) + 'px'; }   // 화면 옆으로 안 잘리게\n"
    "        gvEnd(f.animate && f.animate([{ transform: 'translate(-50%,-30%) scale(.6)', opacity: 0 }, { transform: 'translate(-50%,-50%) scale(1.2)', opacity: 1, offset: 0.2 }, { transform: 'translate(-50%,-50%) scale(1)', opacity: 1, offset: 0.75 }, { transform: `translate(-50%,${top ? '-10%' : '-120%'}) scale(1)`, opacity: 0 }], { duration: 1150, easing: 'ease-out', fill: 'forwards' }), f); };\n"
    "      L.forEach((q, i) => { const big = q.r.k === 'chr', w = big ? 66 : 34, ang = a0 + Math.PI * 2 * i / N + (Math.random() - 0.5) * 0.5, rad = 46 + (i % 3) * 20 + Math.random() * 10;\n"
    "        const sx = Math.max(22 - x0, Math.min(VW - 22 - x0, Math.cos(ang) * rad)), sy = Math.max(60 - y0, Math.min(VH - 60 - y0, Math.sin(ang) * rad * 0.85)), C = tgt(q.dst), tx = C[0] - x0, ty = C[1] - y0;\n"
    "        const T = T1 + HOLD + i * GAP + T2, o1 = T1 / T, o2 = (T1 + 110) / T, o3 = (T1 + HOLD + i * GAP) / T, f = gvFx('ic', x0 - w / 2, y0 - w / 2, `<div class=\"cfi\">${ICO(q.r, q.j, 34)}</div>`), g = f.firstChild;\n"
    "        if (!f.animate) { f.remove(); land(q); return; }\n"
    "        g.animate([{ transform: 'translateY(0) scale(.2)', opacity: 0, easing: 'cubic-bezier(.2,1.3,.4,1)' }, { transform: `translateY(${sy}px) scale(1.3)`, opacity: 1, offset: o1, easing: 'ease-out' }, { transform: `translateY(${sy + 4}px) scale(1)`, opacity: 1, offset: o2 }, { transform: `translateY(${sy + 4}px) scale(1)`, opacity: 1, offset: o3, easing: 'cubic-bezier(.75,0,1,.7)' }, { transform: `translateY(${ty}px) scale(.5)`, opacity: 1 }], { duration: T, fill: 'both' });   // 세로 — 늦게 떨어져서 길이 휜다\n"
    "        gvEnd(f.animate([{ transform: 'translateX(0)', easing: 'cubic-bezier(.2,1.3,.4,1)' }, { transform: `translateX(${sx}px)`, offset: o1 }, { transform: `translateX(${sx}px)`, offset: o3, easing: 'cubic-bezier(.45,0,.9,.6)' }, { transform: `translateX(${tx}px)` }], { duration: T, fill: 'both' }), f, () => land(q)); });   // 가로\n"
    "      return T1 + HOLD + (N - 1) * GAP + T2 + 120; };\n"
    "    const gvClaim = () => {   // 도달한 보상 하나 받기")
rep("#outg .top .gnw.bump,#outg .top .gmw.bump{animation:gpbump .45s ease-out}",
    "#outg .top .gnw.bump,#outg .top .gmw.bump,#outg .top .enw.bump{animation:gpbump .45s ease-out}")
# ── 7. 지도를 열 때 고른 칸을 가운데로 — 화면에 붙기 전(너비 0)에 '맞췄다' 표시를 해 버려서 실제로는 늘 맨 왼쪽에서 열렸다. 붙은 뒤 첫 그리기에서 맞춘다
rep("      if (!m.dataset.bs) { m.dataset.bs = '1'; const q = I.querySelector('.bdc.sel') || I.querySelector('.nd.tn'), g = q && q.closest('.bgp, .nd'); if (g) m.scrollLeft = Math.max(0, parseFloat(g.style.left) - m.clientWidth / 2); } };",
    "      if (!m.dataset.bs && m.clientWidth /* c1497: 화면에 붙은 뒤에만 (붙기 전엔 너비 0 — 옮겨지지 않는데 표시만 남아서 늘 맨 왼쪽에서 열렸다) */) { m.dataset.bs = '1'; const q = I.querySelector('.bdc.sel') || I.querySelector('.nd.tn'), g = q && q.closest('.bgp, .nd'); if (g) m.scrollLeft = Math.max(0, parseFloat(g.style.left) - m.clientWidth / 2); } };")
# ── 8. 튜토리얼 클리어 연출로 지도를 열 때 나던 오류 — 지도를 다시 그리면서 떼어진 깃발의 위치를 읽었다 (화면엔 티가 안 났다)
rep("if (m && nd && keep === undefined) requestAnimationFrame(() => { m.scrollLeft = Math.max(0, nd.offsetLeft + nd.offsetParent.offsetLeft - m.clientWidth / 2); });",
    "if (m && nd && keep === undefined) requestAnimationFrame(() => { if (nd.offsetParent /* c1497: 다시 그려져서 떼어진 깃발이면 건너뛴다 */) m.scrollLeft = Math.max(0, nd.offsetLeft + nd.offsetParent.offsetLeft - m.clientWidth / 2); });")
# ── 9. 안전장치: 연출 전 모습으로 그리는 동안은 저장을 막는다 · 연출 도중에는 에너지 시계가 아래 칸을 다시 그리지 않는다 (지도를 다시 그리면 도장이 지워진다)
rep("  function chSave() { if (window.__rdInfo) return;", "  function chSave() { if (window.__rdInfo || chSave.hold /* c1497: 클리어 연출 전 모습을 그리는 동안 */) return;")
rep("if (n && was !== e) { chSave(); if (!mode && was < CH_EN_SW && e >= CH_EN_SW) stagePanel(); } }, 1000); }",
    "if (n && was !== e) { chSave(); if (!anim /* c1497: 클리어 연출 도중엔 다시 그리지 않는다 (끝나면 어차피 다시 그린다) */ && !mode && was < CH_EN_SW && e >= CH_EN_SW) stagePanel(); } }, 1000); }")
pathlib.Path('c1497_patch.py').write_text('C1497_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
