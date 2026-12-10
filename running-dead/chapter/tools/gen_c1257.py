import pathlib
s = pathlib.Path('c1256.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("* 1.2 /* c1256: 20% ↑ */; }   /* c494 */", "* 1.2 /* c1256: 20% ↑ */ * 1.2 /* c1257: 장갑차 20% 더 ↑ */; }   /* c494 */")
rep("* 1.2 /* c1256: 20% ↑ */   /* c752", "* 1.2 /* c1256: 20% ↑ */ * 1.1 /* c1257: 불도저 10% 더 ↑ */   /* c752")
pathlib.Path('c1257_patch.py').write_text('C1257_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
