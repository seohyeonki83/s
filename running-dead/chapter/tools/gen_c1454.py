import pathlib
s = pathlib.Path('c1453.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("chB.T + (chB.mopE || 0) /* c1426: 잔당 처리 시간도 센다 */", "chB.T /* c1454: 핵을 다 부순 순간 정해진다 — 잔당 처리 시간은 안 센다 (전 c1426: 셌다) · 잔당 처리를 못 하면 판 실패라 서브 미션도 못 받는다 */")
rep("    if (!chSf.won && !chRunOver && chB.cores.every((c) => !chTbAlive(c))) {", "    if (!chSf.won && !chRunOver && chB.cores.every((c) => !chTbAlive(c))) {\n      if (!chB.cDone) { chB.cDone = true; if (chMisLeft(0) > 0) chMis[0].done = true; }   /* c1454: 핵을 다 부순 순간 — 해골 시계 끝 · 서브 미션(시간) 성공 판정 */")
rep("    if (CH_TYPEB && chTbtEl) { const r = chTbtEl, v = chTbLeft()", "    if (CH_TYPEB && chTbtEl) { const h = !!(chB && chB.cDone); if ((chTbtEl.style.display === 'none') !== h) chTbtEl.style.display = h ? 'none' : ''; }   /* c1454: 핵을 다 부수면 해골 시계는 사라진다 (잔당 처리는 '잔당 처리 N초'만) */\n    if (CH_TYPEB && chTbtEl) { const r = chTbtEl, v = chTbLeft()")
import pathlib; pathlib.Path('c1454_patch.py').write_text('C1454_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
