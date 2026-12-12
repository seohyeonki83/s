import pathlib
s = pathlib.Path('c1283.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("* 2 / 3 /* c1277: 지금의 1/3 더 ↓ */", "* 2 / 3 /* c1277: 지금의 1/3 더 ↓ */ * 0.7 /* c1286: 돌진 30% ↓ (장갑차 · 불도저) */")
pathlib.Path('c1286_patch.py').write_text('C1286_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
