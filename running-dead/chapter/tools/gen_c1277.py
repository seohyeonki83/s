import pathlib
s = pathlib.Path('c1276.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("* 2 / 3 /* c1276: 돌진 1/3 ↓ */", "* 2 / 3 /* c1276: 돌진 1/3 ↓ */ * 2 / 3 /* c1277: 지금의 1/3 더 ↓ */")
pathlib.Path('c1277_patch.py').write_text('C1277_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
