import pathlib
s = pathlib.Path('c1236.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("const CH_MOP_T = 30;   /* c1192", "const CH_MOP_T = 40;   /* c1237: 30 → 40초 */ /* c1192")
pathlib.Path('c1237_patch.py').write_text('C1237_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
