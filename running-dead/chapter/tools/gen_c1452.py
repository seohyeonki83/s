import pathlib
s = pathlib.Path('c1451.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("  const chTpLeft = () =>", "  const chTpSpent = () => CH_TR_ON.reduce((n, k) => { const lv = chTrG(k); return n + 6 * lv + lv * (lv - 1) / 2; }, 0);   /* c1452: 특성에 쓴 포인트 (초기화하면 이만큼 돌려받는다) */\n  const chTpLeft = () =>")
rep('<div class="ds2"><button class="mg" data-lv="1" aria-label="단계별 효과">${CH_MIS_MAG0}</button>', '<div class="ds2" style="min-height:84px;box-sizing:border-box"><button class="mg" data-lv="1" aria-label="단계별 효과">${CH_MIS_MAG0}</button><button class="mg trrs" data-trrs="1" aria-label="특성 초기화" ${chTpSpent() ? \'\' : \'disabled data-why="초기화할 특성이 없습니다"\'}><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="#c79bff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12a8 8 0 1 0 2.4-5.7"/><path d="M4 4v5h5"/></svg></button>')
rep("(b) => { if (b.dataset.gx && b.dataset.z === 'i')", """(b) => { if (b.dataset.trrs) { const sp = chTpSpent(); if (!sp) return; const o = document.createElement('div'); o.className = 'swp';   /* c1452: 특성 초기화 — 다 지우고 쓴 포인트 전부 돌려받기 */
            o.innerHTML = `<div class="bx"><div class="t">특성 초기화</div><div style="font:700 15px/1.55 system-ui;color:#d9e1ec;word-break:keep-all;text-align:center;margin:10px 2px 0">찍은 특성을 모두 0단계로 되돌리고<br>쓴 특성 포인트를 전부 돌려받습니다.</div><div style="display:flex;align-items:center;justify-content:center;gap:4px;margin-top:8px;font:900 19px system-ui;color:#c79bff">${CH_TP_I(17)}+${sp}</div><div style="display:flex;gap:8px"><button class="cl" data-n="1" style="flex:1">취소</button><button class="cl" data-y="1" style="flex:1;background:#7a35d0">초기화</button></div></div>`;
            o.onclick = (e) => { if (e.target === o || e.target.closest('[data-n]')) { o.remove(); return; } if (!e.target.closest('[data-y]')) return; CH_SV.tr = {}; CH_SV.gx = []; chSave(); o.remove(); { const m = ov.querySelector('.map'); draw(m ? m.scrollLeft : 0); } trSheet(); const tpn = ov.querySelector('.top .tpn'); if (tpn && tpn.animate) tpn.animate([{ transform: 'scale(1.6)', color: '#c79bff' }, { transform: 'scale(1)', color: '#fff' }], { duration: 500 }); };
            ov.appendChild(o); return; }
          if (b.dataset.gx && b.dataset.z === 'i')""")
rep('#outg .gs.trv .tr2 .ds2 .mg::after{content:"";position:absolute;inset:-8px}', '#outg .gs.trv .tr2 .ds2 .mg::after{content:"";position:absolute;inset:-8px}#outg .tr2 .ds2 .mg.trrs{top:46px}#outg .gs .tr2 .ds2 .mg.trrs{top:41px}#outg .gs.trv .tr2 .ds2 .mg.trrs{top:auto;clear:right;margin-top:10px}#outg .tr2 .ds2 .mg.trrs:disabled{opacity:.35}')
import pathlib; pathlib.Path('c1452_patch.py').write_text('C1452_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
