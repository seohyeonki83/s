import pathlib
s = pathlib.Path('c1121.mjs').read_text()
A = "const chSgBand = (e, R) => e < R / 3 ? 1.5 : e < R * 2 / 3 ? 1 : 0.5;"
assert s.count(A) == 1
R = [(A, "const chSgBand = (e, R) => e < R / 3 ? 1.6 : e < R * 2 / 3 ? 1 : 0.4 /* c1122: 3배 → 4배 차 (1.6 · 1 · 0.4, 평균 1) */;")]
pathlib.Path('c1122_patch.py').write_text('C1122_R = ' + repr(R) + '\n'); print('GEN_OK')
