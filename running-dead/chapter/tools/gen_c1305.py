import pathlib
s = pathlib.Path('c1304.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("* (1 + 0.16 * Math.max(0, CH_STG - 1) + (CH_DIF === 'h' ? 0.10 : CH_DIF === 'n' ? 0.05 : 0)) /* c1304", "* (1 + 0.13 * Math.max(0, CH_STG - 1) + (CH_DIF === 'h' ? 0.08 : CH_DIF === 'n' ? 0.04 : 0)) /* c1305: 챕터 +13 · 보통 +4 · 어려움 +8 */ /* c1304")
pathlib.Path('c1305_patch.py').write_text('C1305_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
