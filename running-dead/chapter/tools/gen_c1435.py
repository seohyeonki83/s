import pathlib
s = pathlib.Path('c1434.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("const CH_TB_MEAT_T = 4 /* c1432: 6 → 4초 (1/3 줄임) */;", "const CH_TB_MEAT_T = 4 * 2 / 3 /* c1435: 4 → 2.7초 (1/3 더 줄임) */ /* c1432: 6 → 4초 (1/3 줄임) */;")
import pathlib; pathlib.Path('c1435_patch.py').write_text('C1435_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
