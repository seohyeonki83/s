import pathlib
s = pathlib.Path('c1364.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("CH_LIM_PT = 80 /* c1333:", "CH_LIM_PT = 60 /* c1365: 80 → 60 (웨이브 1 = 120점) */ /* c1333:")
rep("/* c1358: 웨이브 점수 = 160 + 웨이브 2개마다 1 */", "/* c1358: 웨이브 점수 = 120 (c1365, 전 160) + 웨이브 2개마다 1 */")
import pathlib; pathlib.Path('c1365_patch.py').write_text('C1365_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
