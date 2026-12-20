import pathlib
s = pathlib.Path('c1550.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("      flat(W * 2, W * 2, 0, 0, midMat, -0.8995);   // 가운데 광장\n", "")
pathlib.Path('c1551_patch.py').write_text('C1551_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
