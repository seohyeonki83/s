import pathlib
s = pathlib.Path('c1149.mjs').read_text()
a = "c1137: 5% ↑ 다음 4% 더 */ / (CH_EMUL * CH_E7);"
assert s.count(a) == 1
R = [(a, "c1137: 5% ↑ 다음 4% 더 */ * 1.1 /* c1150: 10% ↑ */ / (CH_EMUL * CH_E7);")]
pathlib.Path('c1150_patch.py').write_text('C1150_R = ' + repr(R) + '\n'); print('GEN_OK')
