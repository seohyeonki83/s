import pathlib
s = pathlib.Path('c1136.mjs').read_text()
A = "* 1.05 /* c1121: 5% ↑ */ / (CH_EMUL * CH_E7);"
assert s.count(A) == 1
R = [(A, "* 1.05 /* c1121: 5% ↑ */ * 1.05 * 1.04 /* c1137: 5% ↑ 다음 4% 더 */ / (CH_EMUL * CH_E7);")]
pathlib.Path('c1137_patch.py').write_text('C1137_R = ' + repr(R) + '\n'); print('GEN_OK')
