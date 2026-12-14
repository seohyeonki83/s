import pathlib
s = pathlib.Path('c1322.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
# ── c1323: 한계 도전 — 가방 없앰, 무기 칸은 처음부터 판 안 최대 (5칸) ──
rep("  const chLimCap = () => 1 + (chLimSv().s.bag || 0);", "  const chLimCap = () => 5;   /* c1323: 가방 없음 — 판 안 최대 무기 칸 (기본 1 + 가방 1 + 가방 강화 3) 그대로 */")
rep("`<div class=\"lg\"><span>가방</span><small>하나마다 무기 칸 +1</small></div>${row('bag')}` +", "")
rep("const LS = chLimSv(), S = LS.s, isW", "const LS = chLimSv(), S = LS.s; if (S.bag) { delete S.bag; chSave(); }   /* c1323: 예전 세팅의 가방은 빼고 포인트를 돌려준다 */ const isW")
rep("give('bag', S.bag); ", "")
rep("const chToolCap = () => CH_ET ? SLOT_A.length", "const chToolCap = () => CH_ET || CH_LIM /* c1323 */ ? SLOT_A.length")
rep("if (key === chLimB._k) return; chLimB._k = key;", "if (key === chLimB._k) return; chLimB._k = key;\n    { let top = Infinity; for (const it of items) if (it.el && it.el.offsetParent) top = Math.min(top, it.el.getBoundingClientRect().top); const sr = stage.getBoundingClientRect(); chLimB.style.bottom = Math.max(256, isFinite(top) ? sr.bottom - top + 22 : 0) + 'px'; }   /* c1323: 무기가 많아 맨 위 무기 칸이 높아지면 그 위로 */")
rep('<span style="display:flex;flex-wrap:wrap;justify-content:center;gap:3px 9px">${C}</span>', '<span style="display:flex;flex-wrap:wrap;justify-content:center;gap:3px 9px;width:max-content;max-width:min(250px, 58vw)">${C}</span>')
import pathlib
pathlib.Path('c1323_patch.py').write_text('C1323_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
