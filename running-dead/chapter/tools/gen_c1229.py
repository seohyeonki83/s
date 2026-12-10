import pathlib
s = pathlib.Path('c1228.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
# ── 빨강 · 노랑 · 주황 빼고 적 1% ↓ (체력 · 공격) — 경찰 포함 (c1222 와 같은 대상)
rep("/* c1222: 빨강 · 노랑 · 주황 빼고 1% ↓ */", "/* c1222: 빨강 · 노랑 · 주황 빼고 1% ↓ */ * 0.99 /* c1229: 빨강 · 노랑 · 주황 빼고 1% ↓ */")
rep("* 0.99 /* c1222 */)", "* 0.99 /* c1222 */ * 0.99 /* c1229 */)")
rep("0.99 * 1.01 /* c1171", "0.99 * 1.01 * 0.99 /* c1171")
rep("c1224 · c1226 */", "c1224 · c1226 · c1229 */")
rep("0.99 * 0.99 * 1.01,", "0.99 * 0.99 * 1.01 * 0.99,")
rep("1.01 /* c1226 */;", "1.01 /* c1226 */ * 0.99 /* c1229 */;")
pathlib.Path('c1229_patch.py').write_text('C1229_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
