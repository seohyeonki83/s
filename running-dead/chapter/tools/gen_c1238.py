import pathlib
s = pathlib.Path('c1237.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
# ── 소탕 확인창: 얻는 것 · 쓰는 것 → [취소] [소탕하기]
rep("#outg .swp .cl{margin-top:14px;height:48px;border:0;border-radius:14px;background:#2a3340;color:#fff;font:900 17px system-ui}",
    "#outg .swp .cl{margin-top:14px;height:48px;border:0;border-radius:14px;background:#2a3340;color:#fff;font:900 17px system-ui}"
    "#outg .swp .sq{font:800 13px system-ui;color:#8fa0b8;margin:2px 0 6px}#outg .swp .sqr{display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:6px 14px;padding:10px 8px;border-radius:12px;background:#1d2532;font:900 18px system-ui;color:#fff;margin-bottom:12px}#outg .swp .sqr span{display:inline-flex;align-items:center;gap:5px}#outg .swp .sqr small{font:800 12px system-ui;color:#8fa0b8}#outg .swp .sqr.use{color:#ffb4a8}"
    "#outg .swp .b2{display:flex;gap:8px;margin-top:4px}#outg .swp .b2 button{flex:1;height:48px;border:0;border-radius:14px;font:900 17px system-ui;color:#fff;background:#2a3340}#outg .swp .b2 .ok{background:#2f7bea}")
rep("    const chSweep = () => {   /* c1041: 소탕 — 판 없이 보상만 */",
    """    const swAsk = () => {   /* c1238: 소탕 확인창 — 얻는 것 · 쓰는 것을 보여 주고 [소탕하기]를 눌러야 소탕 */
      const key = selN + selD; if (!cleared(key) || chEn() < CH_EN_SW) return;
      const p = chSwPct(key), r0 = chSwRw(selD, p), Sh = CH_SV.shop, pz = !!(Sh && Sh.pass), r = pz ? { g: Math.round(r0.g * 1.5), e: Math.round(r0.e * 1.5) } : r0;
      const gemOk = pz && (!Sh.pg || Sh.pg.d !== new Date().toDateString() || Sh.pg.n < CH_PASS_N);
      const o = document.createElement('div'); o.className = 'swp';
      o.innerHTML = `<div class="bx"><div class="t">소탕할까요?</div><div class="s">스테이지 ${selN} · ${CH_DIF_NM[selD]}</div>` +
        `<div class="sq">얻는 것${pz ? ' (프리미엄 패스 +50%)' : ''}</div><div class="sqr"><span>${CH_GENE_I(20)}+${r.g}</span><span><span class="ei6">${CH_EU_TABS.map((k) => chEnhImg(k, 18)).join('')}</span>+${r.e}</span>${gemOk ? `<span>${CH_GEM_I(20)}+${CH_PASS_GEM}</span>` : ''}</div>` +
        `<div class="sq">쓰는 것</div><div class="sqr use"><span>${CH_EN_I(20)}-${CH_EN_SW}</span><small>남은 에너지 ${chEn()} → ${chEn() - CH_EN_SW}</small></div>` +
        `<div class="b2"><button class="no">취소</button><button class="ok">소탕하기</button></div></div>`;
      o.onclick = (e) => { if (e.target === o || e.target.closest('.no')) { o.remove(); return; } if (e.target.closest('.ok')) { o.remove(); chSweep(); } };
      ov.appendChild(o); const bx = o.querySelector('.bx'); if (bx.animate) bx.animate([{ transform: 'scale(.85)', opacity: 0 }, { transform: 'scale(1)', opacity: 1 }], { duration: 160, easing: 'cubic-bezier(.2,1.4,.4,1)' }); };
    const chSweep = () => {   /* c1041: 소탕 — 판 없이 보상만 */""")
rep("if (b && !b.disabled && b.dataset.sw) { chSweep(); return; }", "if (b && !b.disabled && b.dataset.sw) { swAsk(); /* c1238: 확인창부터 */ return; }")
pathlib.Path('c1238_patch.py').write_text('C1238_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
