import pathlib
s = pathlib.Path('c1290.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("c.mini = true; c.mesh.scale.setScalar(0.5); c.r = 0.3;   /* c808: 작은 좀비 콜라이더 0.3 */", "c.mini = true; c.mesh.scale.setScalar(0.5 * 2); c.r = 0.3 * 2;   /* c808: 작은 좀비 콜라이더 0.3 · c1291: 덩치 2배 (보이는 크기 · 콜라이더) */")
pathlib.Path('c1291_patch.py').write_text('C1291_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
