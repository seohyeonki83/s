import pathlib
s = pathlib.Path('c1265.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("c.maxHp *= 1.01 /* c1254: 전체 1% ↑ */", "c.maxHp *= 0.99 /* c1266: 전체 1% ↓ */ * 1.01 /* c1254: 전체 1% ↑ */")
rep("dmg *= 1.01 /* c1254: 전체 1% ↑ */", "dmg *= 0.99 /* c1266: 전체 1% ↓ */ * 1.01 /* c1254: 전체 1% ↑ */")
rep("1.01 * 1.02 * 1.01 /* c1171", "1.01 * 1.02 * 1.01 * 0.99 /* c1171")
rep("c1250 · c1253 · c1254 */", "c1250 · c1253 · c1254 · c1266 */")
rep("* 1.01 /* c1254: 전체 1% ↑ */;", "* 1.01 /* c1254: 전체 1% ↑ */ * 0.99 /* c1266: 전체 1% ↓ */;")
pathlib.Path('c1266_patch.py').write_text('C1266_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
