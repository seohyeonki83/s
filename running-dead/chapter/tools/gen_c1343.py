import pathlib
s = pathlib.Path('c1342.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("if (!chLimDrT[b]) { const a = Math.floor(Math.random() * 10); let c = Math.floor(Math.random() * 9); if (c >= a) c++; chLimDrT[b] = [a, c]; }",
    "if (!chLimDrT[b]) { const o = b === 0 ? 3 : 0 /* c1343: 웨이브 1 ~ 3에는 절대 드론 없음 (4 ~ 10 중 2개) */, m = 10 - o, a = Math.floor(Math.random() * m); let c = Math.floor(Math.random() * (m - 1)); if (c >= a) c++; chLimDrT[b] = [a + o, c + o]; }")
import pathlib; pathlib.Path('c1343_patch.py').write_text('C1343_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
