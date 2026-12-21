import pathlib
s = pathlib.Path('c1582.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("M.tcW += 30 * K; M.tcB = 3; M.tcBt = 0;", "M.tcW += 30 * K; M.tcB = 2 /* c1583: 한 번에 2번 */; M.tcBt = 0;")
pathlib.Path('c1583_patch.py').write_text('C1583_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
