import pathlib
s = pathlib.Path('c1287.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("* 0.99 /* c1287 */ * 1.01 /* c1250", "* 0.99 /* c1287 */ * (car.gt ? 1 : 0.88) /* c1288: 장갑차 · 불도저 체력 12% ↓ */ * 1.01 /* c1250")
pathlib.Path('c1288_patch.py').write_text('C1288_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
