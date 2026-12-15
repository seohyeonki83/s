import pathlib
s = pathlib.Path('c1365.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("TP = CH_LIM_PT * CH_LIM_GRP + Math.floor((w - 1) / 2) /* c1358: 웨이브 점수 = 120 (c1365, 전 160) + 웨이브 2개마다 1 */",
    "TP = CH_LIM_PT * CH_LIM_GRP + Math.floor((w - 1) / 3) /* c1366: 웨이브 점수 = 120 + 웨이브 3개마다 1 (c1358: 2개마다) */")
import pathlib; pathlib.Path('c1366_patch.py').write_text('C1366_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
