import pathlib
s = pathlib.Path('c1147.mjs').read_text()
B = "/ 1.15 /* c1147: 동료 15% 더 */"
assert s.count(B) == 1
R = [(B, "/ 1.05 /* c1148: 동료 5% 더 (c1147 15% 취소) */")]
pathlib.Path('c1148_patch.py').write_text('C1148_R = ' + repr(R) + '\n'); print('GEN_OK')
