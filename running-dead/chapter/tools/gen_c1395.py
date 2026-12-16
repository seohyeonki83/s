import pathlib
s = pathlib.Path('c1394.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("add(Math.round(W * (1.5 * 1.3 - 1)), '');", "add(Math.round(W * (1.5 * 1.3 * 1.5 - 1)), '');   /* c1395: 하양 지금의 1.5배 더 (원래의 2.9배) */")
import pathlib; pathlib.Path('c1395_patch.py').write_text('C1395_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
