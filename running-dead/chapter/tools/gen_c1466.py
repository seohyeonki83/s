import pathlib
s = pathlib.Path('c1465.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
# 재료 칸: 칸 아래에 큰 '교체' 버튼 (칸 자체는 버튼 아님)
rep("""const slot = (c, mat) => `<button class="chc"${mat ? ' data-fpk="1"' : ''}>${mat ? '<span class="gn" style="color:#c6cfdc">바꾸기</span>' : ''}${chFig(c.g, 64)}<span class="nm2">${chCharNm(c)}</span><span style="font:900 11.5px system-ui;color:#ffd34d;margin-top:1px">장비 ${c.g.length}</span></button>`;""",
"""const slot = (c, mat) => `<div class="chc">${chFig(c.g, 64)}<span class="nm2">${chCharNm(c)}</span><span style="font:900 11.5px system-ui;color:#ffd34d;margin-top:1px">장비 ${c.g.length}</span>${mat ? '<button class="fzsw" data-fpk="1">교체</button>' : '<span class="fzsw0"></span>'}</div>`;   /* c1466: 바꾸기 표시 → 칸 아래 큰 '교체' 버튼 */""")
# 융합 결과: 더 크게, 이름은 직업 이름 + 로 쭉, 작은 장비 아이콘 없앰
rep("""<div class="fzr"><div style="flex:none">${chFig(R, 84)}</div><div style="flex:1;min-width:0;display:flex;flex-direction:column;gap:5px"><span class="k2">융합 결과</span><b style="font:900 18px system-ui">${CH_CG[A.g[0]][0]} +${R.length - 1}</b><div class="chgl">${R.map((k) => `<span class="gch" style="width:28px;height:28px">${chFig([k], 24)}</span>`).join('')}</div></div></div>`;""",
"""<div class="fzr"><div style="flex:none">${chFig(R, 118)}</div><div style="flex:1;min-width:0;display:flex;flex-direction:column;gap:6px"><span class="k2">융합 결과 · 장비 ${R.length}</span><b style="font:900 18px system-ui;line-height:1.3;word-break:keep-all">${R.map((k) => CH_CG[k][0]).join(' + ')}</b></div></div>`;""")
# 교체 창: 10직업 다 보이고, 못 고르는 칸은 진하게 회색 · 고른 다음 확인을 눌러야 바뀜
a = s.index("        if (b.dataset.fpk) { const p2 = chrPop(")
e = "p2.remove(); chrFuse(A); } }; return; }\n"
b = s.index(e, a) + len(e)
rep(s[a:b], """        if (b.dataset.fpk) { let ms = chrMat; const cs = [];   /* c1466: 교체 — 10직업 다 띄움 · 못 고르는 칸은 회색 · 고르고 확인 */
          CH_CG_K.forEach((k) => { const own = L.filter((c) => c.g.length === 1 && c.g[0] === k); if (own.length) cs.push(...own); else cs.push({ id: -1, g: [k], miss: 1 }); });
          cs.push(...L.filter((c) => c.g.length > 1));
          const p2 = chrPop(''), bx2 = p2.querySelector('.bx'); p2.classList.add('fzx'); bx2.classList.add('fzbx');
          const draw2 = () => { bx2.innerHTML = `<b style="font:900 17px system-ui;text-align:center">교체할 캐릭터</b><div class="k2" style="text-align:center">고른 다음 확인을 누르세요</div><div class="fzg">${cs.map((c) => { const ok = !c.miss && chrOk(A, c), why = c.miss ? '미보유' : c === A ? '융합 대상' : !ok ? '장비 겹침' : ''; return `<button class="chc${ok && c.id === ms ? ' sel' : ''}${ok ? '' : ' no'}" ${ok ? `data-mid="${c.id}"` : 'disabled'}>${ok ? `<span class="ckb${c.id === ms ? ' on' : ''}"></span>` : ''}${chFig(c.g, 54)}<span class="nm2">${c.miss ? CH_CG[c.g[0]][0] : chCharNm(c)}</span>${why ? `<span class="fzno">${why}</span>` : ''}</button>`; }).join('')}</div><div class="chb2"><button class="mbt o" data-mok="1">확인</button><button class="mbt cx dz" data-x="1">닫기</button></div>`; };
          draw2();
          p2.onclick = (e2) => { const q = e2.target.closest('button'); if (e2.target === p2 || (q && q.dataset.x)) { p2.remove(); return; } if (!q || q.disabled) return; if (q.dataset.mid) { const g2 = bx2.querySelector('.fzg'), sc = g2 ? g2.scrollTop : 0; ms = +q.dataset.mid; draw2(); const g3 = bx2.querySelector('.fzg'); if (g3) g3.scrollTop = sc; return; } if (q.dataset.mok) { chrMat = ms; p2.remove(); chrFuse(A); } }; return; }
""")
rep("""#outg .fzs{display:flex;align-items:center;gap:6px;flex:none}
#outg .fzs .chc{flex:1;padding:6px 4px 8px}""",
"""#outg .fzs{display:flex;align-items:center;gap:6px;flex:none}
#outg .fzs .chc{flex:1;padding:6px 6px 8px;align-self:stretch;cursor:default}#outg .fzsw{margin-top:7px;width:100%;height:38px;border:0;border-radius:11px;background:linear-gradient(#4fa3f0,#2a6fc4);box-shadow:0 3px 0 #164476;color:#fff;font:900 17px system-ui,sans-serif;cursor:pointer}#outg .fzsw0{margin-top:7px;height:38px}#outg .fzg .chc.no{opacity:1;filter:grayscale(1) brightness(.45);background:#151a21;border-color:#1c222b;cursor:default}#outg .fzg .chc .fzno{font:900 10.5px system-ui,sans-serif;color:#c6cfdc;margin-top:1px}#outg .swp .bx.fzbx{gap:7px}#outg .fzr .k2{white-space:nowrap}@media (max-height:700px){#outg .fzs .chc svg{width:52px!important;height:52px!important}#outg .fzsw,#outg .fzsw0{height:34px;margin-top:5px}#outg .fzr{padding:8px 12px}#outg .fzr>div:first-child svg{width:96px!important;height:96px!important}}@media (max-height:620px){#outg .fzr>div:first-child svg{width:80px!important;height:80px!important}#outg .fzs .chc svg{width:44px!important;height:44px!important}#outg .fzsw,#outg .fzsw0{height:32px}#outg .swp .bx.fzbx{gap:6px;padding-top:12px;padding-bottom:12px}#outg .fzbx .mbt{height:46px}}""")
rep("""#outg .fzr{flex:none;display:flex;gap:8px;align-items:center;padding:6px 12px;""", """#outg .fzr{flex:none;display:flex;gap:10px;align-items:center;padding:12px 12px;""")
pathlib.Path('c1466_patch.py').write_text('C1466_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
