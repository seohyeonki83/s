import pathlib
s = pathlib.Path('c1371.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("CH_LIM_WAIT = 30 /*", "CH_LIM_WAIT = 20 /* c1372: 30 → 20초 (보석 3 · 2 · 1 = 약 6.7초씩) */ /*")
import pathlib; pathlib.Path('c1372_patch.py').write_text('C1372_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
