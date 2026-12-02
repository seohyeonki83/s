import pathlib, re
s = pathlib.Path('c846.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b) if n == 1 else (a, b, n))
def line(anchor):                              # 그 글이 든 줄 전체 (한 줄뿐이어야 한다)
    assert s.count(anchor) == 1, (anchor[:90], s.count(anchor))
    i = s.index(anchor); a = s.rfind('\n', 0, i) + 1; b = s.find('\n', i); return s[a:b]
def subs(anchor, pairs):
    L = line(anchor); N = L
    for x, y in pairs:
        assert N.count(x) == 1, (anchor[:60], x[:80], N.count(x)); N = N.replace(x, y)
    rep(L, N)
def sub(anchor, x, y): subs(anchor, [(x, y)])
def cut(a, z):
    assert s.count(a) == 1 and s.count(z) == 1, (a[:60], s.count(a), z[:60], s.count(z))
    i = s.index(a); j = s.index(z); assert i < j; return s[i:j]

# ══ c847: 뽑기 한 번에 5개 · 뽑기 버튼은 맨 아래 붙박이 (다른 탭 강화 버튼처럼) · 확률표 없앰 ══
OLD = cut("    const eqSheet = (pop, popG) => {", "    const gcMergeFx = ")
NEW = r'''    const CH_GC_N = 5;   /* c847: 한 번에 5개 */
    const eqSheet = (pop, popG) => {   /* c843 · c847: 무기 뽑기 — 위 = 보관함 (스크롤) · 맨 아래 = 뽑기 버튼 */
      const row = (k) => { const a = chWpA(k), gr = chWpGr(k), mg = chMergeAt(k), nw = pop && (Array.isArray(pop) ? pop : [[pop, popG]]);
        return `<div class="wr" data-wr="${k}"><div class="wi">${chWpImg(k, gr, 54)}</div><div class="wt"><div class="wn">${CH_ENH[k].wp}<b style="color:${CH_GR[gr].col}">${CH_GR[gr].nm}</b></div>` +
          `<div class="wc">${CH_GR.map((G, i) => `<span class="${a[i] ? 'h' : ''}${nw && nw.some(([q, g]) => q === k && g === i) ? ' nw' : ''}" style="--c:${G.col}"><i>${G.nm}</i><b>${a[i]}${i < 4 ? '<em>/10</em>' : ''}</b></span>`).join('')}</div></div>` +
          `<button class="mg" data-mg="${k}" ${mg < 0 ? 'disabled' : ''}>합성${mg >= 0 ? `<small style="color:${CH_GR[mg + 1].col}">→ ${CH_GR[mg + 1].nm}</small>` : ''}</button></div>`; };
      openSheet(`<div class="gc2"><div class="gcs"><div class="ban"><div class="bg"></div><div class="t">무기 뽑기</div><div class="s">한 번에 무기 ${CH_GC_N}개 · 가진 것 중 가장 높은 등급이 자동으로 쓰입니다</div></div>` +
        `<div class="bh">보관함<span>같은 무기 · 같은 등급 10개 → 다음 등급 1개</span></div>${CH_WP_K.map(row).join('')}</div>` +
        `<div class="gcb"><button class="pull" data-pull="1"><span>뽑기 · ${CH_GC_N}개</span><span class="cost">${CH_GEM_I(18)}${CH_GC_FREE ? `<s>${CH_GC_COST}</s><b>무료</b>` : `<b>${CH_GC_COST}</b>`}</span></button></div></div>`,
        (b) => { if (b.dataset.pull) { gcPull(); return; }
          if (b.dataset.mg) { const k = b.dataset.mg, i = chMergeAt(k); if (i < 0) return; const a = chWpA(k); a[i] -= 10; a[i + 1]++; chSave(); { const m = ov.querySelector('.map'); draw(m ? m.scrollLeft : 0); } eqSheet(k, i + 1); gcMergeFx(k, i + 1); } });
    };
'''
rep(OLD, NEW)
OLD2 = cut("    const gcPull = () => {", "    const markSel = () => {")
NEW2 = r'''    const gcPull = () => {   /* c843 · c847: 5개 — 캡슐이 흔들리다(가장 좋은 등급 색으로 물듦) 펑 · 빛줄기 속에 카드 5장이 차례로 */
      if (gcBusy) return; if (!CH_GC_FREE && (CH_SV.gem || 0) < CH_GC_COST) return; gcBusy = true; if (!CH_GC_FREE) CH_SV.gem -= CH_GC_COST;
      const before = Object.fromEntries(CH_WP_K.map((k) => [k, chWpGr(k)])), got = [];
      for (let n = 0; n < CH_GC_N; n++) { let r = Math.random() * 100, gr = 0; for (let i = 0; i < 5; i++) { if (r < CH_GC_P[i]) { gr = i; break; } r -= CH_GC_P[i]; } const k = CH_WP_K[Math.floor(Math.random() * CH_WP_K.length)]; chWpA(k)[gr]++; got.push([k, gr]); }
      chSave(); const best = Math.max(...got.map(([, g]) => g)), G = CH_GR[best], up = got.map(([k, g]) => g > before[k] && g === chWpGr(k));
      const x = document.createElement('div'); x.className = 'gcx'; x.style.setProperty('--c', G.col);
      x.innerHTML = `<div class="ry"></div><div class="cap"><i></i></div><div class="fl"></div><div class="rv"><div class="g5">${got.map(([k, g], i) => `<div class="c5" style="--c:${CH_GR[g].col}">${chWpImg(k, g, 74)}<div class="rg5">${CH_GR[g].nm}</div><div class="rn5">${CH_ENH[k].wp}</div>${up[i] ? '<div class="nw5">등급 상승!</div>' : ''}</div>`).join('')}</div><div class="tp">탭해서 닫기</div></div>`;
      ov.appendChild(x); const cap = x.querySelector('.cap'), fl = x.querySelector('.fl'), rv = x.querySelector('.rv'), ry = x.querySelector('.ry');
      const an = (el, k2, o) => el.animate ? el.animate(k2, o) : null, tint = best ? G.col : '#ffffff';
      an(cap, [{ transform: 'scale(0)' }, { transform: 'scale(1.15)', offset: 0.7 }, { transform: 'scale(1)' }], { duration: 260, easing: 'ease-out' });
      const sh = an(cap, [{ transform: 'rotate(0)', filter: 'drop-shadow(0 0 6px #fff)' }, { transform: 'rotate(-14deg)' }, { transform: 'rotate(12deg)' }, { transform: 'rotate(-10deg)' }, { transform: 'rotate(8deg)' }, { transform: 'rotate(0) scale(1.12)', filter: `drop-shadow(0 0 22px ${tint})` }], { duration: 900, delay: 260, easing: 'ease-in-out', fill: 'forwards' });
      const reveal = () => { cap.style.display = 'none'; an(fl, [{ opacity: 0 }, { opacity: 0.95, offset: 0.25 }, { opacity: 0 }], { duration: 420, easing: 'ease-out' }); ry.style.display = 'block'; rv.style.display = 'flex';
        rv.querySelectorAll('.c5').forEach((c, i) => an(c, [{ transform: 'scale(0.2) rotate(-20deg)', opacity: 0 }, { transform: 'scale(1.15) rotate(3deg)', opacity: 1, offset: 0.6 }, { transform: 'scale(1)', opacity: 1 }], { duration: 480, delay: 120 * i, easing: 'cubic-bezier(.2,1.5,.4,1)', fill: 'backwards' }));
        setTimeout(() => { x.onpointerdown = (e) => { e.stopPropagation(); x.remove(); gcBusy = false; { const m = ov.querySelector('.map'); draw(m ? m.scrollLeft : 0); } if (mode === 'eqs') eqSheet(got); }; }, 120 * CH_GC_N + 350); };
      if (sh) sh.onfinish = reveal; else reveal();
    };
'''
rep(OLD2, NEW2)
CSS = r'''#outg .gc2{display:flex!important;flex-direction:column!important;height:100%;box-sizing:border-box;padding:0 2px!important;gap:0!important}#outg .gc2 .gcs{flex:1 1 auto;min-height:0;overflow-y:auto;-webkit-overflow-scrolling:touch;display:flex;flex-direction:column;gap:9px;padding-bottom:6px}#outg .gc2 .gcs>*{flex:none}#outg .gc2 .gcb{flex:none;padding-top:8px}#outg .gc2 .ban{padding:14px 14px 12px!important}
#outg .gcx .g5{display:flex;flex-wrap:wrap;justify-content:center;gap:10px;max-width:330px}#outg .gcx .c5{width:96px;display:flex;flex-direction:column;align-items:center;gap:2px;padding:8px 0 7px;border-radius:14px;background:rgba(0,0,0,.45);border:2px solid var(--c);box-shadow:0 0 14px color-mix(in srgb,var(--c) 55%,transparent)}#outg .gcx .c5 img{filter:drop-shadow(0 0 8px var(--c))}#outg .gcx .rg5{font:900 15px system-ui;color:var(--c);letter-spacing:2px}#outg .gcx .rn5{font:800 11px system-ui;color:#e8ecf2;text-align:center;word-break:keep-all}#outg .gcx .nw5{margin-top:3px;padding:2px 8px;border-radius:10px;background:var(--c);color:#0b0e12;font:900 10px system-ui}
'''
rep("#outg .gmw b{color:#9cf0ff}", "#outg .gmw b{color:#9cf0ff}" + CSS)
pathlib.Path('c847_patch.py').write_text('C847_R = ' + repr(R) + '\n')
print(len(R))
