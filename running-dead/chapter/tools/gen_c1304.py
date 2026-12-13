import pathlib
s = pathlib.Path('c1303.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("* (1 + 0.16 * Math.max(0, CH_STG - 1)) * (CH_DIF === 'h' ? 1.10 : CH_DIF === 'n' ? 1.05 : 1) /* c1300", "* (1 + 0.16 * Math.max(0, CH_STG - 1) + (CH_DIF === 'h' ? 0.10 : CH_DIF === 'n' ? 0.05 : 0)) /* c1304: 난이도 % 고정 더하기 (복리 X — 어려움이 다음 챕터 쉬움을 못 넘는다) */ /* c1300")
pathlib.Path('c1304_patch.py').write_text('C1304_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
