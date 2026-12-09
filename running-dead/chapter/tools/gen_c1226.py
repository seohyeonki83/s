import pathlib
s = pathlib.Path('c1225.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
# ── 전체 난이도 1% ↑ — 모든 적 체력 · 공격 · 드론 · 보스 차량
rep("0.99 /* c1216: 1% 더 ↓ */ * yk; c.hp *= CH_SK * CH_E7H * 0.97 * 0.99 * 0.98 * 0.98 * 0.99 * 0.99 * yk;",
    "0.99 /* c1216: 1% 더 ↓ */ * 1.01 /* c1226: 전체 1% ↑ */ * yk; c.hp *= CH_SK * CH_E7H * 0.97 * 0.99 * 0.98 * 0.98 * 0.99 * 0.99 * 1.01 * yk;")
rep("0.99 /* c1216: 1% 더 ↓ */ * (", "0.99 /* c1216: 1% 더 ↓ */ * 1.01 /* c1226: 전체 1% ↑ */ * (")
rep("0.99 * 0.99 /* c1171", "0.99 * 0.99 * 1.01 /* c1171") if s.count("0.99 * 0.99 /* c1171") == 1 else None
rep("c1222 · c1224 */", "c1222 · c1224 · c1226 */")
rep("0.98 * 0.99 * 0.99,", "0.98 * 0.99 * 0.99 * 1.01,")
rep("0.99 /* c1224 */;", "0.99 /* c1224 */ * 1.01 /* c1226 */;")
pathlib.Path('c1226_patch.py').write_text('C1226_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
