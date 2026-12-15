import pathlib
s = pathlib.Path('c1370.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("CH_DIF === 'n' ? 0.04 : 0) - 0.02 /* c1368: 기본 −2 (1챕터 쉬움 100 · 106 → 104 …) */) / 1.02)", "CH_DIF === 'n' ? 0.04 : 0) /* c1371: c1368의 기본 −2 취소 (1챕터 쉬움 102) */) / 1.02)")
import pathlib; pathlib.Path('c1371_patch.py').write_text('C1371_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
