import pathlib, re
s = pathlib.Path('c1076.mjs').read_text()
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

# c1077: 뽑기권 — 뽑기 한 번 = 뽑기권 1장 (없으면 보석 10). 상점 맨 위에 뽑기권 칸 · 패키지 · 광고에도
rep("  const CH_GEM_I = (w = 18) =>", """  const CH_TK_I = (w = 18) => `<svg viewBox="0 0 24 24" width="${w}" height="${w}" style="vertical-align:-3px;flex:none"><path d="M2.5 6.5a2 2 0 0 1 2-2h15a2 2 0 0 1 2 2v3a2.5 2.5 0 0 0 0 5v3a2 2 0 0 1-2 2h-15a2 2 0 0 1-2-2v-3a2.5 2.5 0 0 0 0-5z" fill="#ffb547" stroke="#7a4300" stroke-width="1"/><path d="M15.5 5.5v13" stroke="#7a4300" stroke-width="1.3" stroke-dasharray="1.8 1.6"/><path d="M9 8l1.1 2.3 2.5.3-1.8 1.7.5 2.5L9 13.6l-2.3 1.2.5-2.5-1.8-1.7 2.5-.3z" fill="#fff"/></svg>`;   /* c1077: 뽑기권 */
  const CH_GEM_I = (w = 18) =>""")
rep('<div class="gp gmw">${CH_GEM_I(18)}<b>${CH_SV.gem || 0}</b></div>', '<div class="gp gmw">${CH_GEM_I(18)}<b>${CH_SV.gem || 0}</b></div><div class="gp tkw">${CH_TK_I(19)}<b>${CH_SV.tk || 0}</b></div>')
rep("#outg[data-m=shop] .top .gmw,", "#outg[data-m=shop] .top .gmw,#outg[data-m=shop] .top .tkw,#outg[data-m=eqs] .top .tkw,")
# 뽑기 버튼 · 뽑기
rep("""<button class="pull" data-pull="1" ${!CH_GC_FREE && (CH_SV.gem || 0) < CH_GC_COST ? 'disabled' : ''}>""", """<button class="pull" data-pull="1" ${!CH_GC_FREE && !(CH_SV.tk > 0) && (CH_SV.gem || 0) < CH_GC_COST ? 'disabled data-why="보석이 부족합니다"' : ''}>""")
rep("""<span class="cost">${CH_GEM_I(18)}${CH_GC_FREE ? `<s>${CH_GC_COST}</s><b>무료</b>` : `<b>${CH_GC_COST}</b>`}</span>""", """<span class="cost">${CH_SV.tk > 0 ? `${CH_TK_I(20)}<b>1</b>` /* c1077: 뽑기권 먼저 */ : `${CH_GEM_I(18)}${CH_GC_FREE ? `<s>${CH_GC_COST}</s><b>무료</b>` : `<b>${CH_GC_COST}</b>`}`}</span>""")
rep("if (gcBusy) return; if (!CH_GC_FREE && (CH_SV.gem || 0) < CH_GC_COST) return; gcBusy = true; if (!CH_GC_FREE) CH_SV.gem -= CH_GC_COST;",
    "if (gcBusy) return; const useTk = CH_SV.tk > 0; if (!CH_GC_FREE && !useTk && (CH_SV.gem || 0) < CH_GC_COST) return; gcBusy = true; if (useTk) CH_SV.tk--; else if (!CH_GC_FREE) CH_SV.gem -= CH_GC_COST;   /* c1077: 뽑기권이 있으면 뽑기권 1장 */")
# 상점
rep("      if (rw.gem) { CH_SV.gem = (CH_SV.gem || 0) + rw.gem; L.push([CH_GEM_I(30), rw.gem]); }", "      if (rw.tk) { CH_SV.tk = (CH_SV.tk || 0) + rw.tk; L.push([CH_TK_I(34), rw.tk]); }\n      if (rw.gem) { CH_SV.gem = (CH_SV.gem || 0) + rw.gem; L.push([CH_GEM_I(30), rw.gem]); }")
rep("const shIcons = (rw, s = 18) => [rw.gem && [CH_GEM_I(s), rw.gem],", "const shIcons = (rw, s = 18) => [rw.tk && [CH_TK_I(s + 2), rw.tk], rw.gem && [CH_GEM_I(s), rw.gem],")
rep("const n = ov.querySelector('.top .gnw span'); if (n) n.textContent = CH_SV.genes; };", "const n = ov.querySelector('.top .gnw span'); if (n) n.textContent = CH_SV.genes; const t = ov.querySelector('.top .tkw b'); if (t) t.textContent = CH_SV.tk || 0; };")
rep("{ id: 'starter', nm: '초보자 패키지', won: 1200, lim: 'once', tag: '첫 구매 한정', rw: { gem: 60, genes: 1000, en: 30, enh: 30 } },", "{ id: 'starter', nm: '초보자 패키지', won: 1200, lim: 'once', tag: '첫 구매 한정', rw: { tk: 3, gem: 60, genes: 1000, en: 30, enh: 30 } },")
rep("{ id: 'weapon', nm: '무기 패키지', won: 12000, lim: 'once', rw: { gem: 150, enh: 120, card: [1, 3] } },", "{ id: 'weapon', nm: '무기 패키지', won: 12000, lim: 'once', rw: { tk: 10, gem: 150, enh: 120, card: [1, 3] } },")
rep("{ id: 'week', nm: '주간 보급', won: 3900, lim: 'wk', rw: { gem: 50, en: 45, genes: 1500 } },", "{ id: 'week', nm: '주간 보급', won: 3900, lim: 'wk', rw: { tk: 3, gem: 50, en: 45, genes: 1500 } },")
rep("const SH_AD = [ { id: 'aen', rw: { en: 10 }, n: 3 },", "const SH_TK = [ { id: 't1', n: 1, gem: 10 }, { id: 't10', n: 10, gem: 90 }, { id: 'tw10', n: 10, won: 9900 }, { id: 'tw30', n: 30, won: 27000 }, { id: 'tw100', n: 100, won: 85000 } ];   /* c1077: 뽑기권 — 보석(10장 묶음 10% 할인) · 현금 (많이 살수록 싸다) */\n    const SH_AD = [ { id: 'atk', rw: { tk: 1 }, n: 1 }, { id: 'aen', rw: { en: 10 }, n: 3 },")
rep("        `<div class=\"sl\">카드 · 패스</div>` +", """        `<div class="sl">뽑기권<button class="go" data-goeq="1">뽑기 ▶</button></div><div class="sg">${SH_TK.map((T) => `<div class="sc">${T.n >= 10 && T.gem ? '<span class="x2">10% 할인</span>' : ''}<div class="si">${CH_TK_I(26 + Math.min(3, Math.round(Math.log10(T.n) * 3)) * 4)}<b class="tkn">×${T.n}</b></div><button class="sb${T.won ? ' won' : ''}" data-tkb="${T.id}" ${T.gem && gem < T.gem ? 'disabled data-why="보석이 부족합니다"' : ''}>${T.won ? '₩' + T.won.toLocaleString('ko-KR') : CH_GEM_I(15) + T.gem}</button></div>`).join('')}</div>` +
        `<div class="sl">카드 · 패스</div>` +""")
rep("          if (d.gbuy !== undefined) { gemPay(+d.gbuy); return; }", """          if (d.gbuy !== undefined) { gemPay(+d.gbuy); return; }
          if (d.goeq) { setMode('eqs'); return; }
          if (d.tkb) { const T = SH_TK.find((q) => q.id === d.tkb); if (T.won) { shPay('뽑기권 ' + T.n + '장', T.won, `<div class="pr big">${shIcons({ tk: T.n }, 30)}</div>`, () => shGot(shGive({ tk: T.n }))); return; } if ((CH_SV.gem || 0) < T.gem) return; CH_SV.gem -= T.gem; shGot(shGive({ tk: T.n })); return; }""")
rep("@keyframes shpPop{", "#outg .shp .sl{display:flex;align-items:center;justify-content:space-between}#outg .shp .sl .go{flex:none;width:auto;margin:0;border:0;border-radius:10px;padding:5px 12px;background:#3a4a62;color:#fff;font:900 13px system-ui}#outg .shp .sg .si b.tkn{color:#ffb547}@keyframes shpPop{")

pathlib.Path('c1077_patch.py').write_text('C1077_R = ' + repr(R) + '\n')
print(len(R))
