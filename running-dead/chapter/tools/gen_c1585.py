import pathlib
s = pathlib.Path('c1584.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("M.tcW += 30 * K;", "M.tcW += 40 /* c1585: 쿨타임 40초 */ * K;")
pathlib.Path('c1585_patch.py').write_text('C1585_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
