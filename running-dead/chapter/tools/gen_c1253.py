import pathlib
s = pathlib.Path('c1252.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("c.maxHp *= 1.01 /* c1250: 전체 2% ↑ → 1% ↑ */", "c.maxHp *= 1.02 /* c1253: 전체 2% ↑ */ * 1.01 /* c1250: 전체 2% ↑ → 1% ↑ */")
rep("dmg *= 1.01 /* c1250: 전체 2% ↑ → 1% ↑ */", "dmg *= 1.02 /* c1253: 전체 2% ↑ */ * 1.01 /* c1250: 전체 2% ↑ → 1% ↑ */")
rep("0.99 * 0.99 * 0.99 * 1.01 /* c1171", "0.99 * 0.99 * 0.99 * 1.01 * 1.02 /* c1171")
rep("c1248 · c1249 → c1250 */", "c1248 · c1249 → c1250 · c1253 */")
rep("* 1.01 /* c1250: 전체 2% ↑ → 1% ↑ */;", "* 1.01 /* c1250: 전체 2% ↑ → 1% ↑ */ * 1.02 /* c1253: 전체 2% ↑ */;")
pathlib.Path('c1253_patch.py').write_text('C1253_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
