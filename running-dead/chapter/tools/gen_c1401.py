import pathlib
s = pathlib.Path('c1400.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("const CH_TB_SQ_T = 40, CH_TB_SQ_P = 120,", "const CH_TB_SQ_T = 40, CH_TB_SQ_P = 80 /* c1401: 120 → 80점 */,")
import pathlib; pathlib.Path('c1401_patch.py').write_text('C1401_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
