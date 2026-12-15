import pathlib
s = pathlib.Path('c1373.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("((w - 1) * 0.015 /* c1363: 웨이브마다 +1.5 (c1355: +2) */", "((w - 1) * 0.01 /* c1374: 웨이브마다 +1 (c1363: +1.5 · c1355: +2) */")
import pathlib; pathlib.Path('c1374_patch.py').write_text('C1374_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
