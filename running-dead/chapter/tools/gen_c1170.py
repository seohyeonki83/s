import pathlib
s = pathlib.Path('c1169.mjs').read_text()
a = "const cd = an >= 40 ? 15 : 25;   // 40마리 이상이면 15초"
assert s.count(a) == 1
R = [(a, "const cd = an >= 40 ? 20 : 25;   // c1170: 40마리 이상이면 20초 (c1169: 15초)")]
pathlib.Path('c1170_patch.py').write_text('C1170_R = ' + repr(R) + '\n'); print('GEN_OK')
