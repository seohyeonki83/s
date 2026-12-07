import pathlib
s = pathlib.Path('c1164.mjs').read_text()
a = "const CH_MIS_T = { e: [[3, 6], 30], n: [[4, 7], 50], h: [[5, 8], 70] };"
assert s.count(a) == 1
R = [(a, "const CH_MIS_T = { e: [[3, 6], 50], n: [[4, 7], 60], h: [[5, 8], 70] };   /* c1165: 동료 수 50 · 60 · 70 */")]
pathlib.Path('c1165_patch.py').write_text('C1165_R = ' + repr(R) + '\n'); print('GEN_OK')
