import pathlib
s = pathlib.Path('c1339.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
# 1. 죽는 순간 — 못 깬 웨이브 보상만큼 왼쪽 위 칸이 바로 깎인다
rep("      if (CH_LIM) { if (!chRunOver) setTimeout(chLimEnd, 1800); } else", "      if (CH_LIM) { chLimLose(); if (!chRunOver) setTimeout(chLimEnd, 1800); } else   /* c1340: 죽는 순간 못 깬 보상을 뺀다 */")
rep("  function chLimGot(rw) { const key = chLimKey(rw), tot = rw.n, n = rw.k === 'gem' ? tot : Math.min(tot, 5); if (chLim.disp[key] === undefined) chLim.disp[key] = 0;",
    """  function chLimLose() {   // c1340: 죽었다 — 아직 못 깬 웨이브의 보상을 왼쪽 위 칸에서 바로 뺀다 (날아가던 것은 먼저 다 넣고)
    if (!chLim || chLim.lost) return; chLim.lost = true; const D = chLim.disp;
    for (const k in chLim.fly || {}) D[k] = (D[k] || 0) + chLim.fly[k]; chLim.fly = {};
    for (const w in chLim.lock) { const r = chLim.lock[w], k = chLimKey(r); D[k] = (D[k] || 0) - r.n; }
    for (const k of Object.keys(D)) if (D[k] <= 0) delete D[k];
    chLimGHud(); if (chLimG && chLimG.animate) chLimG.animate([{ transform: 'scale(1.15)', filter: 'brightness(1.8) saturate(.4)' }, { transform: 'scale(1)', filter: 'none' }], { duration: 380, easing: 'ease-out' });
  }
  function chLimGot(rw) { const key = chLimKey(rw), tot = rw.n, n = rw.k === 'gem' ? tot : Math.min(tot, 5); if (chLim.disp[key] === undefined) chLim.disp[key] = 0; chLim.fly = chLim.fly || {}; chLim.fly[key] = (chLim.fly[key] || 0) + tot;""")
rep("      const done = () => { f.remove(); chLim.disp[key] += Math.floor(tot * (i + 1) / n) - Math.floor(tot * i / n); chLimGHud();",
    "      const done = () => { f.remove(); if (chLim.lost) return; const inc = Math.floor(tot * (i + 1) / n) - Math.floor(tot * i / n); chLim.fly[key] -= inc; chLim.disp[key] += inc; chLimGHud();")
# 2. 결과 창 — 얻은 것만 (빠진 수 · 설명 없음) = 왼쪽 위 칸과 같은 수
rep("    const keys = Object.keys(chLim.got), nm =", "    chLimLose(); const keys = Object.keys(chLim.disp).filter((k) => chLim.disp[k] > 0), nm =")
rep("    const row = (k) => { const g = chLim.got[k], p = chLim.paid[k] || 0; return `<div style=\"display:flex;justify-content:space-between;align-items:center;padding:5px 4px\"><span style=\"display:flex;align-items:center;gap:6px\">${chLimKI(k, 20)}${nm(k)}</span><span style=\"display:flex;align-items:center;gap:8px\">${g > p ? `<span style=\"font-size:13px;color:#ff6b6b\">−${g - p}</span>` : ''}<b style=\"font-size:19px;color:#7fe3ff\">${p}</b></span></div>`; };",
    "    const row = (k) => `<div style=\"display:flex;justify-content:space-between;align-items:center;padding:5px 4px\"><span style=\"display:flex;align-items:center;gap:6px\">${chLimKI(k, 20)}${nm(k)}</span><b style=\"font-size:19px;color:#7fe3ff\">${chLim.disp[k]}</b></div>`;   /* c1340: 얻은 수만 (왼쪽 위 칸과 같다) */")
rep("받은 보상${anyLost ? ' <span style=\"color:#ff9a9a\">(빨강: 못 깬 웨이브라 빠짐)</span>' : ''}</div>` + keys.map(row).join('')", "획득</div>` + (keys.length ? keys.map(row).join('') : '<div style=\"padding:5px 4px;color:#9aa6b8\">없음</div>')")
rep(", anyLost = keys.some((k) => chLim.got[k] > (chLim.paid[k] || 0));", ";")
import pathlib; pathlib.Path('c1340_patch.py').write_text('C1340_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
