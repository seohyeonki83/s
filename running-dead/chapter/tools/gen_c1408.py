import pathlib
s = pathlib.Path('c1407.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("CH_TB_SQ_P = 80 /* c1401: 120 → 80점 */, CH_TB_SQ_0 = 5;", "CH_TB_SQ_P = 80 /* c1401: 120 → 80점 */, CH_TB_SQ_0 = 10 /* c1408: 첫 진압대 10초 뒤 */;")
import pathlib; pathlib.Path('c1408_patch.py').write_text('C1408_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
