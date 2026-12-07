import pathlib
s = pathlib.Path('c1120.mjs').read_text()
A = "* 1.05 /* c1119: 5% ↑ */ / (CH_EMUL * CH_E7);"
assert s.count(A) == 1
R = [(A, "* 1.05 /* c1119: 5% ↑ */ * 1.05 /* c1121: 5% ↑ */ / (CH_EMUL * CH_E7);")]
pathlib.Path('c1121_patch.py').write_text('C1121_R = ' + repr(R) + '\n'); print('GEN_OK')
