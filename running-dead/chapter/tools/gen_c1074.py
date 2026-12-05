import pathlib, re
s = pathlib.Path('c1073.mjs').read_text()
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

# c1074: 상점 — 에너지 15개를 보석으로 (하루 4번 · 9 → 12 → 15 → 18 · 최대치를 넘어도 쌓인다)
rep("#outg[data-m=shop] .top .gmw{display:flex}", "#outg[data-m=shop] .top .gmw,#outg[data-m=shop] .top .enw{display:flex}#outg .shp{display:flex;flex-direction:column;gap:10px}#outg .shp .sl{font:900 15px system-ui;color:#9aa6b8;margin:4px 2px 0}#outg .shp .sc{display:flex;flex-direction:column;align-items:center;gap:8px;width:150px;padding:16px 12px 12px;border-radius:18px;background:linear-gradient(#232c3a,#1a212c);border:2px solid #3a4a62;box-sizing:border-box}#outg .shp .si{display:flex;align-items:center;gap:4px;height:48px}#outg .shp .si b{font:900 24px system-ui;color:#ffd34d}#outg .shp .sm{font:800 12px system-ui;color:#8a96a8}#outg .shp .sb{width:100%;padding:10px 0;border-radius:12px;border:0;background:linear-gradient(#5fd4ff,#2f8fe0);color:#fff;font:900 17px system-ui;display:flex;align-items:center;justify-content:center;gap:5px}#outg .shp .sb:disabled{background:#2c3442;color:#6b7686}#outg .shp .sc.pop{animation:shpPop .35s ease-out}@keyframes shpPop{0%{transform:scale(1.12);border-color:#ffd34d}100%{transform:scale(1)}}")
rep("else if (mode === 'shop') openSheet('<div class=\"shp\"></div>', () => {}) /* c1041: 상점 — 아직 아무것도 없다 */;", "else if (mode === 'shop') shopSheet() /* c1074 */;")
rep("    let gcBusy = false;", r'''    const CH_SHOP_EN = 15, CH_SHOP_P = [9, 12, 15, 18];   /* c1074: 에너지 15개 — 하루 4번, 살수록 비싸진다 */
    const chEnBuyN = () => { const d = new Date().toDateString(); if (!CH_SV.enBuy || CH_SV.enBuy.d !== d) CH_SV.enBuy = { d, n: 0 }; return CH_SV.enBuy.n; };
    const shopSheet = (pop) => { const n = chEnBuyN(), left = CH_SHOP_P.length - n, pr = CH_SHOP_P[Math.min(n, CH_SHOP_P.length - 1)], gem = CH_SV.gem || 0;
      openSheet(`<div class="shp"><div class="sl">에너지</div><div class="sc${pop ? ' pop' : ''}"><div class="si">${CH_EN_I(40)}<b>×${CH_SHOP_EN}</b></div><div class="sm">오늘 ${left}/${CH_SHOP_P.length}</div><button class="sb" data-buy="en" ${left <= 0 ? 'disabled data-why="오늘은 더 살 수 없습니다"' : gem < pr ? 'disabled data-why="보석이 부족합니다"' : ''}>${left <= 0 ? '매진' : CH_GEM_I(17) + pr}</button></div></div>`,
        (b) => { if (b.dataset.buy !== 'en') return; const k = chEnBuyN(); if (k >= CH_SHOP_P.length) return; const p = CH_SHOP_P[k]; if ((CH_SV.gem || 0) < p) return;
          chEn(); CH_SV.gem -= p; CH_SV.en += CH_SHOP_EN; CH_SV.enBuy.n++; chSave();   // 최대치를 넘어도 그대로 쌓인다 (넘는 동안은 자연 충전이 멈춘다)
          const g = ov.querySelector('.top .gmw b'); if (g) g.textContent = CH_SV.gem; const e = ov.querySelector('.top .enn'); if (e) e.textContent = chEn(); shopSheet(true); }); };
    let gcBusy = false;''')

pathlib.Path('c1074_patch.py').write_text('C1074_R = ' + repr(R) + '\n')
print(len(R))
