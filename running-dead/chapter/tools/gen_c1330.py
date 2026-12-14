import pathlib
s = pathlib.Path('c1329.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
# ── c1330: 무기 강화 — 등급마다 고를 수 있는 능력 수가 늘고 (일반 0 · 고급 1 · 전설 2 · 신화 3 · 초월 4), 어떤 능력을 쓸지 체크로 고른다 ──
rep("  const chEuOpen = (k, i) => chWpGr(k) >= i + 1;   /* c843: 그 능력치가 열렸나 */",
    r'''  const chEuSel = (k) => { CH_SV.es = CH_SV.es || {}; return CH_SV.es[k] || (CH_SV.es[k] = []); };   /* c1330: 그 무기에서 고른 능력 (칸 번호) */
  const CH_EU_REQ = { taser_fol: 'taser_mal' };   /* c1330: 오작동 유지는 오작동을 골라야 고를 수 있다 */
  const chEuReqI = (k, i) => { const r = CH_EU_REQ[CH_EU[k][i].id]; return r ? CH_EU[k].findIndex((q) => q.id === r) : -1; };
  const chEuWhy = (k, i) => { const S = chEuSel(k); if (S.includes(i)) return ''; if (!chWpGr(k)) return '고급 등급부터 고를 수 있습니다'; if (S.length >= chWpGr(k)) return '고를 수 있는 칸이 없습니다'; const r = chEuReqI(k, i); if (r >= 0 && !S.includes(r)) return CH_EU[k][r].nm + '을 먼저 골라야 합니다'; return ''; };   /* 못 고르는 까닭 ('' = 고를 수 있다 · 이미 골랐다) */
  const chEuOpen = (k, i) => chEuSel(k).includes(i);   /* c1330: 고른 능력만 열린 것 (전: 등급 순서대로) */
  if (!CH_SV.es1330) { CH_SV.es = {}; for (const k of Object.keys(CH_EU)) CH_SV.es[k] = CH_EU[k].map((u, i) => i).filter((i) => i < chWpGr(k) && chEu(CH_EU[k][i].id) > 0); CH_SV.es1330 = 1; chSave(); }   /* 예전 세이브 — 찍어 둔 능력은 고른 것으로 */''')
rep("const u = CH_EU[ehSel][i], T = CH_EU2[ehSel][i], G = CH_GR[i + 1], L = chEuOpen(ehSel, i) ? chEu(u.id) : 0;",
    "const u = CH_EU[ehSel][i], T = CH_EU2[ehSel][i], G = CH_GR[Math.max(1, chWpGr(ehSel))], L = chEuOpen(ehSel, i) ? chEu(u.id) : 0;")
rep('<div class="t"><b>${G.nm}</b>${T.ds}</div>${Array.from({ length: 10 }', '<div class="t"><b>${u.nm}</b>${T.ds}</div>${Array.from({ length: 10 }')
_a = s.index("      const card = (u, i) => { if (chEuOpen(ehSel, i) && !ehU) ehU = u.id;"); _b = s.index("      const gr = chWpGr(ehSel), G = CH_GR[gr], head =", _a)
rep(s[_a:_b], r'''      const card = (u, i) => { const on = chEuOpen(ehSel, i); if (on && !ehU) ehU = u.id; const L = chEu(u.id), mx = L >= 10, T = CH_EU2[ehSel][i], why = chEuWhy(ehSel, i);   /* c1330: 네 칸 모두 보이고, 체크한 것만 쓴다 */
        const ck = `<button class="ck${on ? ' on' : ''}" data-ck="${i}" ${why ? `disabled data-why="${why}"` : ''}><svg viewBox="0 0 24 24" width="18" height="18"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg></button>`;
        return `<div class="ehc e2 ${on ? 'op' : 'lk un'}${pop === u.id ? ' pop' : ''}${ehU === u.id ? ' sel' : ''}" data-u="${u.id}" style="--gc:${CH_GR[Math.max(1, gr)].col}"><div class="h"><div class="n1"><b class="gp">${u.nm}</b><button class="zm" data-zm="${i}">${ZM}</button></div><div class="hr"><div class="lv">${on ? (mx ? 'MAX' : L + '/10') : ''}</div>${ck}</div></div>` +
          `<div class="bdy"><div class="dd">${T.ds}</div>${on ? `<div class="g10">${Array.from({ length: 10 }, (_, j) => `<i class="${j < L ? 'on' : ''}"></i>`).join('')}</div>` : ''}` +
          (on ? `<div class="de"><div><span>지금</span>${T.v(L)}</div><div><span>다음</span>${mx ? '-' : T.v(L + 1)}</div></div>` : `<div class="de"><div><span>처음</span>${T.v(1)}</div><div><span>최대</span>${T.v(10)}</div></div>`) +
          `</div></div>`; };
''')
rep('<div class="n">${CH_ENH[ehSel].wp}</div><b class="gr">${G.nm}</b></div>`;',
    '<div class="n">${CH_ENH[ehSel].wp}</div><div class="gs2"><b class="gr">${G.nm}</b><span class="sn">${gr ? `${gr}개 선택 가능 · <b>${chEuSel(ehSel).length} / ${gr}</b> 선택` : \'고급부터 선택 가능\'}</span></div></div>`;')
rep("      if (ehU && !CH_EU[ehSel].some((u, i) => u.id === ehU && chEuOpen(ehSel, i))) ehU = null;", "      if (ehU && !CH_EU[ehSel].some((u) => u.id === ehU)) ehU = null;")
rep('''      const upb = !ehU ? `<button class="up1" disabled>강화</button>` : uL >= 10 ? `<button class="up1" disabled>MAX</button>` :
        `<button class="up1" data-eu="${ehU}" ${have(ehSel) >= uC ? '' : 'disabled'}>강화 · ${chEnhImg(ehSel, 22)} ${uC}</button>`;''',
    '''      const uI = ehU ? CH_EU[ehSel].findIndex((u) => u.id === ehU) : -1, uWhy = uI >= 0 ? chEuWhy(ehSel, uI) : '';   /* c1330: 안 고른 칸을 강화하면 같이 골라진다 (칸이 남았을 때) */
      const upb = !ehU ? `<button class="up1" disabled data-why="${gr ? '강화할 능력을 고르세요' : '고급 등급부터 강화할 수 있습니다'}">강화</button>` : uWhy ? `<button class="up1" disabled data-why="${uWhy}">강화</button>` : uL >= 10 ? `<button class="up1" disabled>MAX</button>` :
        `<button class="up1" data-eu="${ehU}" ${have(ehSel) >= uC ? '' : 'disabled'}>강화 · ${chEnhImg(ehSel, 22)} ${uC}</button>`;''')
rep('''<button class="rs1" data-eur="1" ${chEuSpent(ehSel) ? '' : 'disabled data-why="되돌릴 강화가 없습니다"'}>되돌리기</button>''',
    '''<button class="rs1" data-eur="1" ${chEuSpent(ehSel) || chEuSel(ehSel).length ? '' : 'disabled data-why="초기화할 것이 없습니다"'}>초기화</button>''')
rep("        (b) => { if (b.dataset.ehq) { ehInfo(b.dataset.ehq); return; } if (b.dataset.zm) { ehZoom(+b.dataset.zm); return; }",
    r'''        (b) => { if (b.dataset.ehq) { ehInfo(b.dataset.ehq); return; } if (b.dataset.zm) { ehZoom(+b.dataset.zm); return; }
          if (b.dataset.ck) {   /* c1330: 체크 — 고르기 / 빼기 (뺄 때는 거기 쓴 강화제를 돌려받는다 · 오작동을 빼면 오작동 유지도 같이) */
            const i = +b.dataset.ck, S = chEuSel(ehSel), u = CH_EU[ehSel][i]; let r = 0;
            if (S.includes(i)) { for (const j of [i, ...S.filter((j) => chEuReqI(ehSel, j) === i)]) { const id = CH_EU[ehSel][j].id; for (let l = 0; l < chEu(id); l++) r += chEuCost(l); if (CH_SV.eu) delete CH_SV.eu[id]; S.splice(S.indexOf(j), 1); } CH_SV.enh = CH_SV.enh || {}; CH_SV.enh[ehSel] = have(ehSel) + r; }
            else { if (chEuWhy(ehSel, i)) return; S.push(i); ehU = u.id; }
            chSave(); { const m = ov.querySelector('.map'); draw(m ? m.scrollLeft : 0); } { const sc = sheet && sheet.querySelector('.eh2 .cs'), t = sc ? sc.scrollTop : 0; ehSheet(); const s2 = sheet && sheet.querySelector('.eh2 .cs'); if (s2) s2.scrollTop = t; }
            const hv = r && sheet && sheet.querySelector('.ehw span.on b'); if (hv) { chTip(hv, '강화제 +' + r); if (hv.animate) hv.animate([{ transform: 'scale(1.8)', color: '#5fd38f' }, { transform: 'scale(1)', color: '#e8ecf2' }], { duration: 600, easing: 'ease-out' }); } return; }''')
rep("b.textContent = '되돌리기'; } }, 3000); return; }", "b.textContent = '초기화'; } }, 3000); return; }")
rep("            const r = chEuSpent(ehSel); if (!r) return; CH_SV.enh = CH_SV.enh || {}; CH_SV.enh[ehSel] = have(ehSel) + r; for (const u of CH_EU[ehSel]) if (CH_SV.eu) delete CH_SV.eu[u.id];",
    "            const r = chEuSpent(ehSel); if (!r && !chEuSel(ehSel).length) return; CH_SV.enh = CH_SV.enh || {}; CH_SV.enh[ehSel] = have(ehSel) + r; for (const u of CH_EU[ehSel]) if (CH_SV.eu) delete CH_SV.eu[u.id]; CH_SV.es[ehSel] = []; ehU = null;   /* c1330: 체크도 다 푼다 */")
rep("const hv = sheet && sheet.querySelector('.ehw span.on b'); if (hv) { chTip(hv, '강화제 +' + r); if (hv.animate) hv.animate([{ transform: 'scale(1.8)', color: '#5fd38f' }, { transform: 'scale(1)', color: '#e8ecf2' }], { duration: 600, easing: 'ease-out' }); } return; }\n          const id = b.dataset.eu;",
    "const hv = r && sheet && sheet.querySelector('.ehw span.on b'); if (hv) { chTip(hv, '강화제 +' + r); if (hv.animate) hv.animate([{ transform: 'scale(1.8)', color: '#5fd38f' }, { transform: 'scale(1)', color: '#e8ecf2' }], { duration: 600, easing: 'ease-out' }); } return; }\n          const id = b.dataset.eu;")
rep("          const id = b.dataset.eu; if (!id) return; const L = chEu(id), c = chEuCost(L); if (L >= 10 || have(ehSel) < c) return;",
    "          const id = b.dataset.eu; if (!id) return; const L = chEu(id), c = chEuCost(L); if (L >= 10 || have(ehSel) < c) return;\n          { const i = CH_EU[ehSel].findIndex((u) => u.id === id); if (i < 0) return; if (!chEuOpen(ehSel, i)) { if (chEuWhy(ehSel, i)) return; chEuSel(ehSel).push(i); } CH_SV.eu = CH_SV.eu || {}; CH_SV.enh = CH_SV.enh || {}; }   /* c1330 */")
rep("cd.onclick = (e) => { if (e.target.closest('.zm') || ehU === cd.dataset.u) return;", "cd.onclick = (e) => { if (e.target.closest('.zm') || e.target.closest('.ck') || ehU === cd.dataset.u) return;")
rep("<div class=\"li\">· 등급업 될 때마다 능력이 해금됩니다.</div>", "<div class=\"li\">· 등급이 오를 때마다 고를 수 있는 능력이 하나씩 늘어납니다.</div><div class=\"li\">· 어떤 능력을 쓸지는 체크로 직접 고릅니다. 체크를 풀면 쓴 강화제를 돌려받습니다.</div>")
rep("#outg .eh2 .rs1:disabled{background:#2c333f;box-shadow:none;color:#6a7384}",
    "#outg .eh2 .rs1:disabled{background:#2c333f;box-shadow:none;color:#6a7384}#outg .eh2 .ehc.e2 .hr{display:flex;align-items:center;gap:8px;flex:none}#outg .eh2 .ehc.e2 .ck{flex:none;width:30px;height:30px;padding:0;border-radius:9px;border:2px solid #6b7686;background:#0d1118;color:transparent;display:flex;align-items:center;justify-content:center;touch-action:manipulation}#outg .eh2 .ehc.e2 .ck.on{background:#5fd38f;border-color:#5fd38f;color:#0d1118;box-shadow:0 0 10px rgba(95,211,143,.5)}#outg .eh2 .ehc.e2 .ck:disabled{opacity:.3}#outg .eh2 .ehc.e2.un .gp{color:#c3ccd9;box-shadow:inset 0 0 0 1.5px #56616f}#outg .eh2 .ehc.e2.un .bdy{opacity:.55;filter:none}#outg .eh2 .ehc.e2.un.sel{border:3px solid #5fd38f;padding:6px 10px 7px}#outg .eh2 .ehc.e2 .bdy{display:flex;flex-direction:column;flex:1;min-height:0}#outg .eh2 .ehg.e3 .gs2{flex:none;display:flex;flex-direction:column;align-items:flex-end;gap:1px}#outg .eh2 .ehg.e3 .sn{font:800 12px system-ui;color:#c9d3e0;white-space:nowrap}#outg .eh2 .ehg.e3 .sn b{color:#5fd38f;font-weight:900}")
import pathlib; pathlib.Path('c1330_patch.py').write_text('C1330_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
