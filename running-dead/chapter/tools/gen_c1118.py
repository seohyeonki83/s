import pathlib
s = pathlib.Path('c1117.mjs').read_text()
A = "({ e: 160, n: 250, h: 350 })[CH_DIF] || 350 : 80 + (n - 1) * 90;"
assert s.count(A) == 1
R = [(A, "({ e: 160, n: 250, h: 350 })[CH_DIF] || 350 : 80 + (n - 1) * 95 /* c1118: 간격 90 → 95초 (80 · 175 · 270) · 보스 시간은 그대로 */;")]
pathlib.Path('c1118_patch.py').write_text('C1118_R = ' + repr(R) + '\n'); print('GEN_OK')
