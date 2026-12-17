import pathlib
s = pathlib.Path('c1447.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("* 0.9 /* c1416: 10% ↓ */;", "* 0.9 /* c1416: 10% ↓ */ * 2 /* c1448: 2배 */;")
import pathlib; pathlib.Path('c1448_patch.py').write_text('C1448_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
