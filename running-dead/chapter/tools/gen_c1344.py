import pathlib
s = pathlib.Path('c1343.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("const CH_LIM_SC = { orange: 5, drone: 5,", "const CH_LIM_SC = { orange: 5, drone: 20 /* c1344: 5 → 20 */,")
import pathlib; pathlib.Path('c1344_patch.py').write_text('C1344_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
