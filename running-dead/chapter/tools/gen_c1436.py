import pathlib
s = pathlib.Path('c1435.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("G = Math.random() < 0.5 ? { u: Array(Math.floor(CH_TB_SQ_P / CH_LIM_SC.soldier))", "G = true /* c1436: 100% 군인 */ ? { u: Array(Math.floor(CH_TB_SQ_P / CH_LIM_SC.soldier))")
import pathlib; pathlib.Path('c1436_patch.py').write_text('C1436_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
