import pathlib
s = pathlib.Path('c1356.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("- 0.20 /* c1356: 웨이브 1 = 82 (102 − 20) */", "- 0.30 /* c1357: 웨이브 1 = 72 (102 − 30) · c1356: −20 */")
import pathlib; pathlib.Path('c1357_patch.py').write_text('C1357_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
