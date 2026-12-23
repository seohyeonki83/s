# c1732: 융합 창 새 디자인 (시안 2번 — 큰 + · 큰 화살표 · 융합 결과 제목) · 칸마다 돋보기 (능력 보기) · 성공/실패 설명칸
import io
S = io.open('c1731.mjs', encoding='utf-8').read(); R = []
def rep(o, n):
    global S
    assert S.count(o) == 1, (S.count(o), o[:110]); S = S.replace(o, n); R.append((o, n))
rep("#outg .fzr{flex:none;display:flex;gap:10px;", """#outg .swp .bx.fzn{gap:8px;padding:14px;max-height:94%}
#outg .fzn .fzs{gap:8px}
#outg .fzn .fzs .chc{padding:9px 6px 8px;justify-content:center}
#outg .fzn .fzs .chc .nm2{margin-top:2px}
#outg .fzn .fzm{position:absolute;right:5px;top:5px;z-index:2;width:34px;height:34px;padding:0;border:0;border-radius:10px;background:#2d3949;color:#e8eef5;display:flex;align-items:center;justify-content:center;cursor:pointer;touch-action:manipulation}
#outg .fzn .chc .fzm svg,#outg .fzn .fzm svg{width:20px!important;height:20px!important}
#outg .fzn .chc .fzm{width:30px;height:30px;right:4px;top:4px}
#outg .fzn .fzm::after{content:'';position:absolute;inset:-5px}
#outg .fzn .fzo{flex:none;display:block;align-self:center!important}
#outg .fzn .fzr{display:block;position:relative;text-align:center;padding:10px 12px 11px;border-color:#ffd34d;background:#161c26}
#outg .fzn .fzr h3{margin:0 0 8px;font:900 23px/1.1 system-ui,sans-serif;color:#ffd34d}
#outg .fzn .fzr .fg{display:flex;justify-content:center}
#outg .fzn .fzr .rn{font:900 19px/1.3 system-ui,sans-serif;color:#fff;margin-top:5px;word-break:keep-all}
#outg .fzn .fzr .rn.l{font-size:16px}
#outg .fzn .fzr .rn.x{font-size:13.5px}
#outg .fzn .fzk{flex:none;display:flex;flex-direction:column;gap:6px;background:#11161e;border-radius:16px;padding:7px 12px 9px}
#outg .fzn .fzk .fzc{padding:0;background:none}
#outg .fzn .fzk .fzb{margin-top:0}
#outg .fzn .fzc .mk2[data-fc=max]{width:52px;font-size:15px}
#outg .fzn .fzd{flex:none;display:flex;flex-direction:column;gap:5px;background:#11161e;border-radius:14px;padding:8px 12px;font:800 14px/1.25 system-ui,sans-serif;color:#e6ebf2}
#outg .fzn .fzd div{display:flex;gap:10px}
#outg .fzn .fzd b{flex:none;font-weight:900;color:#7ddc8a}
#outg .fzn .fzd div+div b{color:#ff8a80}
#outg .fzn.tt{gap:4px;padding:8px 14px}#outg .fzn.tt .fzd{gap:2px;padding:5px 12px;font-size:12.5px}#outg .fzn.tt .fzk{gap:4px;padding:4px 12px 6px}#outg .fzn.tt .mbt{height:42px}#outg .fzn.tt .fzr{padding:6px 12px 7px}
@media (max-height:700px){#outg .swp.fzx{padding:8px}#outg .swp .bx.fzn{gap:6px;padding:11px 14px;max-height:98%}#outg .fzn .fzr{padding:8px 12px}#outg .fzn .mbt{height:46px}}
@media (max-height:620px){#outg .swp.fzx{padding:6px 8px}#outg .swp .bx.fzn{gap:5px;padding:9px 12px;max-height:100%}#outg .fzn .fzs .chc{padding:5px 6px 6px}#outg .fzn .fzr{padding:6px 10px 7px}#outg .fzn .fzr h3{font-size:20px;margin-bottom:5px}#outg .fzn .fzr .rn{font-size:16px;margin-top:2px}#outg .fzn .fzr .rn.l{font-size:14px}#outg .fzn .fzr .rn.x{font-size:12.5px}#outg .fzn .fzk{gap:4px;padding:4px 12px 6px}#outg .fzn .fzb{height:11px}#outg .fzn .fzc .mk2{height:32px}#outg .fzn .fzd{gap:2px;padding:5px 12px;font-size:12.5px}#outg .fzn .mbt{height:42px}}
#outg .fzr{flex:none;display:flex;gap:10px;""")
a = S.index("      const slot = (c, mat) => `<div class=\"chc\">"); b = S.index("      o.onclick = (e) => { const b = e.target.closest('button'); if (e.target === o || (b && b.dataset.x)) { o.remove(); return; } if (!b || b.disabled) return;\n        if (b.dataset.fc)")
rep(S[a:b], r"""      const mag = (g) => `<button class="fzm" data-fz="${g.join(',')}"><svg viewBox="0 0 24 24" width="21" height="21" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="round"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5 21 21"/></svg></button>`;   /* c1732: 칸마다 돋보기 — 그 칸 캐릭터의 능력 전부 */
      const slot = (c, mat) => `<div class="chc">${mag(c.g)}${chFig(c.g, 64)}<span class="nm2">${chCharNm(c)}</span>${mat ? '<button class="fzsw" data-fpk="1">교체</button>' : ''}</div>`;   /* c1466: 바꾸기 표시 → 칸 아래 큰 '교체' 버튼 */
      let h = `<div class="fzs">${slot(A)}<svg class="fzo" viewBox="0 0 24 24" width="30" height="30"><path d="M9.5 3h5v6.5H21v5h-6.5V21h-5v-6.5H3v-5h6.5z" fill="#ffd34d"/></svg>${slot(B, 1)}</div><svg class="fzo" viewBox="0 0 44 30" width="46" height="30"><path d="M15 0h14v13h12L22 30 3 13h12z" fill="#ffd34d"/></svg>`;   /* c1732: 새 디자인 */
      h += `<div class="fzr">${mag(R)}<h3>융합 결과</h3><div class="fg">${chFig(R, 118)}</div><div class="rn${R.length > 6 ? ' x' : R.length > 3 ? ' l' : ''}">${R.map((k) => CH_CG[k][0]).join(' + ')}</div></div>`;
      h += `<div class="fzk"><div class="fzp"><span style="font:900 15px system-ui;white-space:nowrap">성공 확률</span><b style="font:900 26px system-ui;color:#ffd34d">${tot}%</b></div>`;
      h += `<div class="fzb"><i style="width:${base}%;background:#7fb0ff"></i><i style="width:${Math.min(100 - base, chrCat * 10)}%;background:repeating-linear-gradient(135deg,#ffd34d 0 6px,#e0a91c 6px 12px)"></i></div>`;
      h += `<div class="fzc">${CH_CAT_I(32)}<div style="flex:1"></div><button class="mk2" data-fc="-1" ${chrCat <= 0 ? 'disabled' : ''}>−</button><b style="font:900 20px system-ui;min-width:22px;text-align:center">${chrCat}</b><button class="mk2" data-fc="1" ${chrCat >= Math.min(have, need) ? 'disabled' : ''}>+</button><button class="mk2" data-fc="max" style="height:38px">최대</button></div></div>`;
      h += `<div class="fzd"><div><b>성공</b><span>두 캐릭터의 능력이 더해짐</span></div><div><b>실패</b><span>무작위 한 캐릭터가 파괴됨</span></div></div><div class="chb2"><button class="mbt o" data-fgo="1">융합하기</button><button class="mbt cx dz" data-x="1">닫기</button></div>`;
      if (o) o.querySelector('.bx').innerHTML = h; else { o = chrPop(h); o.classList.add('fzx'); o.querySelector('.bx').classList.add('fzbx', 'fzn'); }
      { const bx = o.querySelector('.bx'), set = (v, k) => { const q = v.vb ??= (() => { let y0 = 0, y1 = 120; try { const r = v.getBBox(); y0 = Math.max(0, r.y - 1); y1 = Math.min(120, r.y + r.height + 1); } catch (e) {} v.setAttribute('viewBox', `0 ${y0} 120 ${y1 - y0}`); return y1 - y0; })(); v.style.setProperty('width', 120 * k + 'px', 'important'); v.style.setProperty('height', q * k + 'px', 'important'); };   /* c1732: 그림 위아래 빈 자리를 잘라 내고, 창이 화면에 다 들어올 때까지 그림을 줄인다 */
        bx.classList.remove('tt'); const F = bx.querySelector('.fzr .fg svg'), s2 = [...bx.querySelectorAll('.fzs .chc>svg')], H = o.clientHeight; let k = H > 720 ? 1.15 : 0.95, j = H > 720 ? 0.8 : H > 620 ? 0.66 : 0.55; const fit = () => { set(F, k); for (const v of s2) set(v, j); }; fit(); while (bx.scrollHeight > bx.clientHeight + 1 && k > 0.45) { k -= 0.05; if (k < 0.65 && j > 0.42) j -= 0.03; fit(); if (k <= 0.6 && !bx.classList.contains('tt')) { bx.classList.add('tt'); k = 0.8; fit(); } } }
""")
rep("        if (b.dataset.fc) { const v = b.dataset.fc;", "        if (b.dataset.fz) { chrDs(b.dataset.fz.split(',')); return; }   /* c1732: 캐릭터 미리 보기 창 그대로 */\n        if (b.dataset.fc) { const v = b.dataset.fc;")
io.open('c1732_patch.py', 'w', encoding='utf-8').write('C1732_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
