import pathlib
s = pathlib.Path('c1336.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("CH_LIM_GRP = 2 /* c1336: 4 → 2그룹 (0 · 5초) */, CH_LIM_GAP = 5,", "CH_LIM_GRP = 2 /* c1336: 4 → 2그룹 */, CH_LIM_GAP = 10 /* c1337: 0 · 10초 */,")
import pathlib; pathlib.Path('c1337_patch.py').write_text('C1337_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
