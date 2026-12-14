import pathlib
s = pathlib.Path('c1335.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("CH_LIM_GRP = 4, CH_LIM_GAP = 5,", "CH_LIM_GRP = 2 /* c1336: 4 → 2그룹 (0 · 5초) */, CH_LIM_GAP = 5,")
import pathlib; pathlib.Path('c1336_patch.py').write_text('C1336_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
