import pathlib
s = pathlib.Path('c1417.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("1.5 * 1.3 * 1.5 * 1.7 * 4 / 3 /* c1416: 하양 지금의 3분의 1 더 */ - 1", "1.5 * 1.3 * 1.5 * 1.7 * 4 / 3 /* c1416: 하양 지금의 3분의 1 더 */ * 4 / 3 /* c1418: 또 3분의 1 더 */ - 1")
import pathlib; pathlib.Path('c1418_patch.py').write_text('C1418_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
