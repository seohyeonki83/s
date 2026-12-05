import pathlib, re
s = pathlib.Path('c1074.mjs').read_text()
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

# c1075: 상점 — 보석 (가상 결제 · 첫 구매 2배)
rep("#outg .shp .sc.pop{animation:shpPop .35s ease-out}", "#outg .shp .sc.pop{animation:shpPop .35s ease-out}#outg .shp .sg{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}#outg .shp .sg .sc{width:auto;position:relative;padding:14px 6px 8px;gap:6px}#outg .shp .sg .si{height:auto;flex-direction:column;gap:2px}#outg .shp .sg .si b{font:900 19px system-ui;color:#7fe3ff}#outg .shp .sg .sb{font:900 14px system-ui;padding:8px 0;background:linear-gradient(#5be38a,#23a85a)}#outg .shp .x2{position:absolute;top:-7px;left:50%;transform:translateX(-50%);padding:2px 8px;border-radius:9px;background:#ff4d6d;font:900 11px system-ui;color:#fff;white-space:nowrap}#outg .swp .py{display:flex;flex-direction:column;align-items:center;gap:6px;margin:6px 0 12px}#outg .swp .py b{font:900 26px system-ui;color:#7fe3ff}#outg .swp .py small{font:800 13px system-ui;color:#ff8aa0}#outg .swp .py .pw{font:900 20px system-ui;color:#fff;margin-top:6px}#outg .swp .pay{width:100%;padding:12px 0;border:0;border-radius:12px;background:linear-gradient(#5be38a,#23a85a);color:#fff;font:900 17px system-ui;margin-bottom:8px}")
rep("""      openSheet(`<div class="shp"><div class="sl">에너지</div>""", """      const gemC = (P, i) => { const f = !(CH_SV.gemFirst || {})[i]; return `<div class="sc"${f ? '' : ''}>${f ? '<span class="x2">첫 구매 2배</span>' : ''}<div class="si">${CH_GEM_I(24 + i * 4)}<b>${f ? P[0] * 2 : P[0]}</b></div><button class="sb" data-gbuy="${i}">₩${P[1].toLocaleString('ko-KR')}</button></div>`; };
      openSheet(`<div class="shp"><div class="sl">보석</div><div class="sg">${CH_SHOP_GEM.map(gemC).join('')}</div><div class="sl">에너지</div>""")
rep("""        (b) => { if (b.dataset.buy !== 'en') return; const k = chEnBuyN();""", """        (b) => { if (b.dataset.gbuy !== undefined) { gemPay(+b.dataset.gbuy); return; } if (b.dataset.buy !== 'en') return; const k = chEnBuyN();""")
rep("    const CH_SHOP_EN = 15, CH_SHOP_P = [9, 12, 15, 18];", r'''    const CH_SHOP_GEM = [[8, 1200], [45, 6000], [100, 12000], [220, 25000], [560, 59000], [1200, 119000]];   /* c1075: 보석 묶음 [개수, 원] — 비쌀수록 1원당 보석이 많다 · 묶음마다 첫 구매 2배 */
    const gemPay = (i) => {   /* c1075: 가상 결제 — 결제하기를 누르면 바로 들어온다 (돈은 안 나간다) */
      const P = CH_SHOP_GEM[i], f = !(CH_SV.gemFirst || {})[i], n = f ? P[0] * 2 : P[0], o = document.createElement('div'); o.className = 'swp';
      o.innerHTML = `<div class="bx"><div class="t">결제</div><div class="py">${CH_GEM_I(44)}<b>${n}</b>${f ? '<small>첫 구매 2배</small>' : ''}<div class="pw">₩${P[1].toLocaleString('ko-KR')}</div></div><button class="pay">결제하기</button><button class="cl">취소</button></div>`;
      o.onclick = (e) => { if (e.target === o || e.target.closest('.cl')) { o.remove(); return; } if (!e.target.closest('.pay')) return;
        CH_SV.gem = (CH_SV.gem || 0) + n; (CH_SV.gemFirst = CH_SV.gemFirst || {})[i] = 1; chSave(); o.remove();
        const g = ov.querySelector('.top .gmw b'); if (g) { g.textContent = CH_SV.gem; if (g.animate) g.animate([{ transform: 'scale(1.7)', color: '#7fe3ff' }, { transform: 'scale(1)', color: '#fff' }], { duration: 450 }); }
        shopSheet(); const c = sheet && sheet.querySelectorAll('.sg .sc')[i]; if (c) c.classList.add('pop'); };
      ov.appendChild(o); const bx = o.querySelector('.bx'); if (bx.animate) bx.animate([{ transform: 'scale(.85)', opacity: 0 }, { transform: 'scale(1)', opacity: 1 }], { duration: 160, easing: 'cubic-bezier(.2,1.4,.4,1)' }); };
    const CH_SHOP_EN = 15, CH_SHOP_P = [9, 12, 15, 18];''')

pathlib.Path('c1075_patch.py').write_text('C1075_R = ' + repr(R) + '\n')
print(len(R))
