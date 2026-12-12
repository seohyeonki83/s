import pathlib
s = pathlib.Path('c1286.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("c.maxHp *= 0.99 /* c1269: 전체 1% ↓ */", "c.maxHp *= 0.99 /* c1287: 전체 1% ↓ */ * 0.99 /* c1269: 전체 1% ↓ */")
rep("dmg *= 0.99 /* c1269: 전체 1% ↓ */", "dmg *= 0.99 /* c1287: 전체 1% ↓ */ * 0.99 /* c1269: 전체 1% ↓ */")
rep("* 0.99 /* c1284 */, h: CH_DRONE_H", "* 0.99 /* c1284 */ * 0.99 /* c1287 */, h: CH_DRONE_H")
rep("* 0.99 /* c1284 */ * 1.01 /* c1250", "* 0.99 /* c1284 */ * 0.99 /* c1287 */ * 1.01 /* c1250")
pathlib.Path('c1287_patch.py').write_text('C1287_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
