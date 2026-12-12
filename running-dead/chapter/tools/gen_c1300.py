import pathlib
s = pathlib.Path('c1299.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("* (1 + 0.13 * Math.max(0, CH_STG - 1)) * (CH_DIF === 'h' ? 1.08 : CH_DIF === 'n' ? 1.04 : 1) /* c1297:", "* (1 + 0.16 * Math.max(0, CH_STG - 1)) * (CH_DIF === 'h' ? 1.10 : CH_DIF === 'n' ? 1.05 : 1) /* c1300: 스테이지 16% · 보통 5% · 어려움 10% */ /* c1297:")
pathlib.Path('c1300_patch.py').write_text('C1300_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
