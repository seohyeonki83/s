import pathlib
s = pathlib.Path('c1165.mjs').read_text()
a = "* 1.1 /* c1162: 10% ↑ */ / (CH_EMUL * CH_E7);"
assert s.count(a) == 1
R = [(a, "* 1.1 /* c1162: 10% ↑ */ * 0.95 /* c1166: 5% ↓ */ / (CH_EMUL * CH_E7);")]
pathlib.Path('c1166_patch.py').write_text('C1166_R = ' + repr(R) + '\n'); print('GEN_OK')
