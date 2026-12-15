import pathlib
s = pathlib.Path('c1366.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("(1 + (0.11 * Math.max(0, CH_STG - 1) + (CH_DIF === 'h' ? 0.07 : CH_DIF === 'n' ? 0.03 : 0)) / 1.02) /* c1319:",
    "(1 + (0.13 * Math.max(0, CH_STG - 1) + (CH_DIF === 'h' ? 0.08 : CH_DIF === 'n' ? 0.04 : 0)) / 1.02) /* c1367: 간격 4 · 4 · 5 = 챕터마다 +13 (102 · 106 · 110 · 115 · 119 · 123 …) */ /* c1319:")
import pathlib; pathlib.Path('c1367_patch.py').write_text('C1367_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
