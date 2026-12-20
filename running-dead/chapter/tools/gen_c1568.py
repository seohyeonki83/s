import pathlib
s = pathlib.Path('c1567.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("CH_TC_HW_H = 3.2 /*", "CH_TC_HW_H = 3.2 * 2 /* c1568: 2배 높이 */ /*")
rep("g.scale.setScalar(CH_TC_HW_SK * (1 + 0.3 * Math.sin(Math.PI * u)));", "chTcV1.set(g.position.x, 0, g.position.z); g.scale.setScalar(CH_TC_HW_SK * camera.position.distanceTo(g.position) / camera.position.distanceTo(chTcV1)) /* c1568: 높이와 상관없이 화면에서 같은 크기 (전: 꼭대기에서 1.3배 + 원근) */;")
pathlib.Path('c1568_patch.py').write_text('C1568_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
