import pathlib
s = pathlib.Path('c1293.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("c.mesh.scale.setScalar(0.5 * 2); c.r = 0.3 * 2;", "c.mesh.scale.setScalar(0.5 * 2 * 0.8); c.r = 0.3 * 2 * 0.8;   /* c1294: 20% 줄임 */")
pathlib.Path('c1294_patch.py').write_text('C1294_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
