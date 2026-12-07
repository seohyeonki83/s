import pathlib
s = pathlib.Path('c1135.mjs').read_text()
A = "const m = 1 + (g.M - 1) * (4 - Math.min(3, Math.floor(d / g.R * 4))) / 4;"
assert s.count(A) == 1
R = [(A, "const m = 1 + (g.M - 1) * (0.5 + 0.5 * (3 - Math.min(3, Math.floor(d / g.R * 4))) / 3) /* c1136: 바깥 겹 50% → 67% → 83% → 가운데 100% (전 25 · 50 · 75 · 100) */;")]
pathlib.Path('c1136_patch.py').write_text('C1136_R = ' + repr(R) + '\n'); print('GEN_OK')
