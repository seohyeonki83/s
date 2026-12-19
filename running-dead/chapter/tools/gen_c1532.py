import pathlib
s = pathlib.Path('c1531.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))

# ── 1. 타입 C 이동 공장 체력 1.5배
rep("b.hp = b.maxHp = MY_DAMAGE * 9.5 * chObjK() * 3 * 2 * 0.95 * 2 /* c1529: 체력 2배 */;", "b.hp = b.maxHp = MY_DAMAGE * 9.5 * chObjK() * 3 * 2 * 0.95 * 2 /* c1529: 체력 2배 */ * 1.5 /* c1532: 1.5배 더 */;")

pathlib.Path('c1532_patch.py').write_text('C1532_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
