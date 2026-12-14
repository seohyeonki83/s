import pathlib
s = pathlib.Path('c1355.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("const K = CH_SK0 * (1 + (w - 1) * 0.02 / 1.02) /* c1355: 웨이브마다 +2 (전 +1) */; CH_SK = K;", "const K = CH_SK0 * (1 + ((w - 1) * 0.02 - 0.20 /* c1356: 웨이브 1 = 82 (102 − 20) */) / 1.02) /* c1355: 웨이브마다 +2 (전 +1) */; CH_SK = K;")
import pathlib; pathlib.Path('c1356_patch.py').write_text('C1356_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
