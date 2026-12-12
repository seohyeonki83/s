import pathlib
s = pathlib.Path('c1296.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("* (1 + 0.12 * Math.max(0, CH_STG - 1)) /* c1281:", "* (1 + 0.13 * Math.max(0, CH_STG - 1)) * (CH_DIF === 'h' ? 1.08 : CH_DIF === 'n' ? 1.04 : 1) /* c1297: 스테이지 13% · 보통 4% · 어려움 8% (다음 스테이지 쉬움 = 이번 쉬움 + 13%) */ /* c1281:")
rep("c.maxHp *= 0.99 /* c1287: 전체 1% ↓ */", "c.maxHp *= 0.96 /* c1297: 전체 4% ↓ */ * 0.99 /* c1287: 전체 1% ↓ */")
rep("dmg *= 0.99 /* c1287: 전체 1% ↓ */", "dmg *= 0.96 /* c1297: 전체 4% ↓ */ * 0.99 /* c1287: 전체 1% ↓ */")
rep("* 0.99 /* c1287 */, h: CH_DRONE_H", "* 0.99 /* c1287 */ * 0.96 /* c1297 */, h: CH_DRONE_H")
rep("* 0.99 /* c1287 */ * (car.gt ? 1 : 0.88)", "* 0.99 /* c1287 */ * 0.96 /* c1297 */ * (car.gt ? 1 : 0.88)")
pathlib.Path('c1297_patch.py').write_text('C1297_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
