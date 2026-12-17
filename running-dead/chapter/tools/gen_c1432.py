import pathlib
s = pathlib.Path('c1431.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("CH_TB_TZ_T = 5 /* c1423: 5초 고정 */", "CH_TB_TZ_T = 3.5 /* c1432: 3.5초 */ /* c1423: 5초 고정 */")
rep("const CH_TB_MEAT_T = 6;", "const CH_TB_MEAT_T = 4 /* c1432: 6 → 4초 (1/3 줄임) */;")
import pathlib; pathlib.Path('c1432_patch.py').write_text('C1432_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
