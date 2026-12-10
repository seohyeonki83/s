import pathlib
s = pathlib.Path('c1257.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("(1 + 0.13 * Math.max(0, CH_STG - 1)) /* c1197", "(1 + 0.12 * Math.max(0, CH_STG - 1)) /* c1258: 13% → 12% (1 · 1.12 · 1.24 · 1.36) */ /* c1197")
pathlib.Path('c1258_patch.py').write_text('C1258_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
