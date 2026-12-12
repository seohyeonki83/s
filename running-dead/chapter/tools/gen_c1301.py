import pathlib
s = pathlib.Path('c1300.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("function chHydK(z) { return CHAPTER && z ? 1 + 0.05 * chEuZ(z, '_rng') /* c844 */ : 1; }", "function chHydK(z) { return CHAPTER && z ? 0.75 /* c1301: 히드라 기본 사거리 25% ↓ (나 · 동료 · 맵 전부) */ * (1 + 0.05 * chEuZ(z, '_rng')) /* c844 */ : 1; }")
pathlib.Path('c1301_patch.py').write_text('C1301_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
