import pathlib
s = pathlib.Path('c1255.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("* 1.35 /* c1231: 35% ↑ */; }   /* c494 */", "* 1.35 /* c1231: 35% ↑ */ * 1.2 /* c1256: 20% ↑ */; }   /* c494 */")
rep("* 1.35 /* c1231: 35% ↑ */   /* c752", "* 1.35 /* c1231: 35% ↑ */ * 1.2 /* c1256: 20% ↑ */   /* c752")
rep("tkPhT = (car.dozer ? rand(3, 5) /* c1236: 불도저 3~5초 */ : rand(4, 6))", "tkPhT = (car.dozer ? rand(1.5, 2.5) /* c1256: 절반 (c1236: 3~5초) */ : rand(2, 3) /* c1256: 절반 (4~6초) */)")
pathlib.Path('c1256_patch.py').write_text('C1256_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
