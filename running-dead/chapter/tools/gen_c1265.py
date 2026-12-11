import pathlib
s = pathlib.Path('c1264.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("(1 + 0.12 * Math.max(0, CH_STG - 1)) /* c1258: 13% → 12% (1 · 1.12 · 1.24 · 1.36) */", "(1 + 0.13 * Math.max(0, CH_STG - 1)) /* c1265: 다시 13% (1 · 1.13 · 1.26 · 1.39) — 보스 체력 · 공격도 같이 */ /* c1258: 13% → 12% */")
pathlib.Path('c1265_patch.py').write_text('C1265_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
