import pathlib
s = pathlib.Path('c1450.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("CH_TB_CORES = { e: 1, n: 3, h: 4 }", "CH_TB_CORES = { e: 1, n: 2, h: 3 } /* c1451: 보통 2 · 어려움 3 */")
rep("({ n: 0.7, h: 0.65 }[CH_DIF] || 1)", "({ n: 0.7, h: 0.6 /* c1451: 어려움 65 → 60% */ }[CH_DIF] || 1)")
import pathlib; pathlib.Path('c1451_patch.py').write_text('C1451_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
