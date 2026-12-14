import pathlib
s = pathlib.Path('c1328.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("acidHit: 10, acidp: 6,", "acidHit: 10, acidp: 10 /* c1329: 산성 강도 최대 6 → 10 (2.5 · 5 · 7.5 · 10) */,")
import pathlib; pathlib.Path('c1329_patch.py').write_text('C1329_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
