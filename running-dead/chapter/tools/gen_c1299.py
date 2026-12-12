import pathlib
s = pathlib.Path('c1298.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("v.mutPerm ? 0.2 : 0.4 /* c1267: 주사 덩치 −60% */)", "v.mutPerm ? 0.3 /* c1299: 맵 덩치 0.3배 */ : 0.5 /* c1299: 주사 · 각성 덩치 0.5배 (c1267: 0.4) */)")
rep("dmg: !z.mutPerm ? zDamage(z) * 2 /* c1267: 주사 · 각성 히드라 2배 */ : zDamage(z) * 50 / (ALLY_DAMAGE * 1.15 * 1.1 * 1.07 * 1.03)", "dmg: zDamage(z) * 1.5 /* c1299: 히드라 침 = 근접의 1.5배 (나 · 주사 · 각성 · 맵 전부) */ || zDamage(z) * 50 / (ALLY_DAMAGE * 1.15 * 1.1 * 1.07 * 1.03)")
pathlib.Path('c1299_patch.py').write_text('C1299_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
