import pathlib
s = pathlib.Path('c1363.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("robot: 30, sniper: 40 }", "robot: 30, sniper: 60 /* c1364: 40 → 60 */ }")
import pathlib; pathlib.Path('c1364_patch.py').write_text('C1364_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
