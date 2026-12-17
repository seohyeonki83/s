import pathlib
s = pathlib.Path('c1457.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("CH_TB_SUBT = { e: 215, n: Math.round(310 * 0.85), h: Math.round(410 * 0.85) }", "CH_TB_SUBT = { e: 215, n: Math.round(310 * 0.85 / 5) * 5, h: Math.round(410 * 0.85 / 5) * 5 } /* c1458: 5초 단위로 반올림 (263.5 → 265 · 348.5 → 350) */")
import pathlib; pathlib.Path('c1458_patch.py').write_text('C1458_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
