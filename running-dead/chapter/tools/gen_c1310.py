import pathlib
s = pathlib.Path('c1309.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("* (1 + 0.12 * Math.max(0, CH_STG - 1) + (CH_DIF === 'h' ? 0.06 : CH_DIF === 'n' ? 0.03 : 0)) /* c1306", "* (1 + 0.10 * Math.max(0, CH_STG - 1) + (CH_DIF === 'h' ? 0.06 : CH_DIF === 'n' ? 0.03 : 0)) /* c1310: 챕터 +10 · 보통 +3 · 어려움 +6 */ /* c1306")
pathlib.Path('c1310_patch.py').write_text('C1310_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
