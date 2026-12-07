import pathlib
s = pathlib.Path('c1146.mjs').read_text()
B = "/ 1.04 / 1.03 /* c906: 동료 3% 빠르게 · c749: 동료 4% 빠르게 */) : 1)"
assert s.count(B) == 1
R = [(B, "/ 1.04 / 1.03 /* c906: 동료 3% 빠르게 · c749: 동료 4% 빠르게 */ / 1.15 /* c1147: 동료 15% 더 */) : 1)")]
pathlib.Path('c1147_patch.py').write_text('C1147_R = ' + repr(R) + '\n'); print('GEN_OK')
