import pathlib
s = pathlib.Path('c1362.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("((w - 1) * 0.02 - 0.15", "((w - 1) * 0.015 /* c1363: 웨이브마다 +1.5 (c1355: +2) */ - 0.15")
import pathlib; pathlib.Path('c1363_patch.py').write_text('C1363_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
