import pathlib
s = pathlib.Path('c1649.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:110])
    R.append((old, new) if n == 1 else (old, new, n))
# ── c1650: 건바이크 속도 15% 낮춤 ──
rep("(car.gbike ? 0.8 : 1) /* c1515: 건바이크 속도 70% */;", "(car.gbike ? 0.8 * 0.85 /* c1650: 15% 낮춤 */ : 1) /* c1556: 건바이크 속도 = 건트럭의 80% */;")
pathlib.Path('c1650_patch.py').write_text('C1650_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
