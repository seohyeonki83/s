import pathlib
s = pathlib.Path('c1305.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("* (1 + 0.13 * Math.max(0, CH_STG - 1) + (CH_DIF === 'h' ? 0.08 : CH_DIF === 'n' ? 0.04 : 0)) /* c1305", "* (1 + 0.12 * Math.max(0, CH_STG - 1) + (CH_DIF === 'h' ? 0.06 : CH_DIF === 'n' ? 0.03 : 0)) /* c1306: 챕터 +12 · 보통 +3 · 어려움 +6 */ /* c1305")
pathlib.Path('c1306_patch.py').write_text('C1306_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
