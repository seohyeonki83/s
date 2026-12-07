import pathlib
s = pathlib.Path('c1161.mjs').read_text()
a = "* 1.1 /* c1150: 10% ↑ */ / (CH_EMUL * CH_E7);"
assert s.count(a) == 1
R = [(a, "* 1.1 /* c1150: 10% ↑ */ * 1.1 /* c1162: 10% ↑ */ / (CH_EMUL * CH_E7);")]
pathlib.Path('c1162_patch.py').write_text('C1162_R = ' + repr(R) + '\n'); print('GEN_OK')
