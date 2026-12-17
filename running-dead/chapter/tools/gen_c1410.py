import pathlib
s = pathlib.Path('c1409.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("CH_TB_SQ_0 = 10 /* c1408: 첫 진압대 10초 뒤 */;", "CH_TB_SQ_0 = 15 /* c1410: 첫 진압대 15초 뒤 */;")
import pathlib; pathlib.Path('c1410_patch.py').write_text('C1410_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
