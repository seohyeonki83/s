import pathlib, re
s = pathlib.Path('c1054.mjs').read_text()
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

# c1055: 합성은 손으로 — [합성] 버튼 · 짠 연출 · 장수는 등급별로 나열
rep("const chWpPut = (k, g) => { const a = chWpS(k); a[g]++; chWpMg(a); };", "const chWpPut = (k, g) => { const a = chWpS(k); a[g]++; };   /* c1055: 자동 합성 끔 — [합성] 버튼으로 */\n  const chWpCanMg = () => CH_WP_K.some((k) => chWpS(k).slice(0, 4).some((n, i) => n >= CH_MG[i]));")
rep("if (a[i] >= 10) return i; return -1; };", "if (a[i] >= CH_MG[i]) return i; return -1; };")
sub("<span class=\"i\">${CH_GEM_I(20)}</span>뽑기</button>", "<span class=\"i\">${CH_GEM_I(20)}</span>뽑기</button>", "<span class=\"i\">${CH_GEM_I(20)}</span>뽑기${chWpCanMg() ? `<span class=\"bd2 dot\"></span>` : ''}</button>")
a = s.index("      const row = (k) => { const a = chWpA(k), gr = chWpGr(k), mg = chMergeAt(k)"); b = s.index("\n", s.index("/* c1040: 그 등급 카드 장수 / 합성 장수 · 아래 등급 남은 장수 */", a))
rep(s[a:b], """      const row = (k) => { const a = chWpA(k), gr = chWpGr(k), mg = chMergeAt(k), nw = pop && (Array.isArray(pop) ? pop : [[pop, popG]]), hot = nw && nw.some(([q]) => q === k), G = CH_GR[gr], mx = gr >= 4, need = CH_MG[Math.min(3, gr)], have = a[gr], pc = mx ? 100 : Math.max(0, Math.min(100, have / need * 100));   /* c1055 */
        return `<div class="wr" data-wr="${k}"><div class="wi">${chWpImg(k, gr, 54)}</div><div class="wt"><div class="wn"><span>${CH_ENH[k].wp}</span><b style="color:${G.col}">${G.nm}</b><span class="wh">${mx ? have : `${have}<small>/${need}</small>`}</span></div>` +
          `<div class="wg${hot ? ' nw' : ''}"><div class="wgb"><i style="width:${pc.toFixed(1)}%;background:${G.col}"></i></div></div><div class="wgl">${a.map((n, i) => n ? `<span><em style="color:${CH_GR[i].col}">${CH_GR[i].nm}</em> ${n}</span>` : '').join('')}</div></div>` +
          `<button class="mg" data-mg="${k}" ${mg < 0 ? 'disabled data-why="카드가 부족합니다"' : ''}>합성</button></div>`; };""")
rep("const a = chWpA(k); a[i] -= 10; a[i + 1]++; chSave(); { const m = ov.querySelector('.map'); draw(m ? m.scrollLeft : 0); } eqSheet(k, i + 1); gcMergeFx(k, i + 1); }",
    "const a = chWpA(k); a[i] -= CH_MG[i]; a[i + 1]++; chSave(); gcMergePop(k, i, () => { { const m = ov.querySelector('.map'); draw(m ? m.scrollLeft : 0); } eqSheet(k, i + 1); gcMergeFx(k, i + 1); }); }")
rep("    const gcMergeFx = (k, gr) => {", """    const gcMergePop = (k, g0, done) => {   /* c1055: 합성 — 카드가 흔들리다 번쩍, 다음 등급으로 */
      const G = CH_GR[g0 + 1], x = document.createElement('div'); x.className = 'gcx mgx'; x.style.setProperty('--c', G.col);
      x.innerHTML = `<div class="ry"></div><div class="m0">${chWpImg(k, g0, 130)}</div><div class="fl"></div><div class="rv"><div class="ri">${chWpImg(k, g0 + 1, 150)}</div><div class="rg">${G.nm}</div><div class="rn">${CH_ENH[k].wp}</div></div>`;
      ov.appendChild(x); const an = (el, k2, o) => el.animate ? el.animate(k2, o) : null, m0 = x.querySelector('.m0'), fl = x.querySelector('.fl'), rv = x.querySelector('.rv'), ry = x.querySelector('.ry');
      const sh = an(m0, [{ transform: 'scale(.6)', filter: 'brightness(1)' }, { transform: 'scale(1) rotate(0)', offset: 0.2 }, { transform: 'rotate(-10deg)', offset: 0.35 }, { transform: 'rotate(9deg)', offset: 0.5 }, { transform: 'rotate(-7deg)', offset: 0.65 }, { transform: 'rotate(5deg)', offset: 0.8 }, { transform: 'scale(1.15) rotate(0)', filter: `brightness(2.5) drop-shadow(0 0 24px ${G.col})` }], { duration: 850, easing: 'ease-in-out', fill: 'forwards' });
      const reveal = () => { m0.style.display = 'none'; an(fl, [{ opacity: 0 }, { opacity: 0.95, offset: 0.25 }, { opacity: 0 }], { duration: 450, easing: 'ease-out' }); ry.style.display = 'block'; rv.style.display = 'flex';
        an(rv.querySelector('.ri'), [{ transform: 'scale(.2) rotate(-25deg)', opacity: 0 }, { transform: 'scale(1.25) rotate(5deg)', opacity: 1, offset: 0.6 }, { transform: 'scale(1)', opacity: 1 }], { duration: 520, easing: 'cubic-bezier(.2,1.5,.4,1)' });
        for (const [i, q] of ['.rg', '.rn'].entries()) an(rv.querySelector(q), [{ transform: 'translateY(12px)', opacity: 0 }, { transform: 'none', opacity: 1 }], { duration: 300, delay: 260 + 90 * i, easing: 'ease-out', fill: 'backwards' });
        setTimeout(() => { x.onpointerdown = (e) => { e.stopPropagation(); x.remove(); done(); }; }, 450); };
      if (sh) sh.onfinish = reveal; else reveal(); };
    const gcMergeFx = (k, gr) => {""")
rep("#outg .wr .wn b{font-size:12px}", "#outg .wr .wn b{font-size:12px}#outg .wr .wn .wh{margin-left:auto;font:900 14px system-ui;color:#fff}#outg .wr .wn .wh small{font:800 11px system-ui;color:#8fa0b8}#outg .wr .wgl{display:flex;flex-wrap:wrap;gap:4px 10px;min-height:14px}#outg .wr .wgl span{color:#c9d2de}#outg .wr .wgl em{font-style:normal;font-weight:900}#outg .wr .mg{align-self:center;padding:11px 12px}#outg .gcx.mgx .m0{position:relative}")
rep("합성 (같은 무기끼리 자동)", "합성")

pathlib.Path('c1055_patch.py').write_text('C1055_R = ' + repr(R) + '\n')
print(len(R))
