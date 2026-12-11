import pathlib
s = pathlib.Path('c1272.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
# 빨강 · 노랑 · 주황 빼고 적 1% ↓ (체력 · 공격 · 드론 · 보스) — c1246과 같은 대상
rep("* 0.99 /* c1270: 빨강 · 노랑 · 주황 빼고 1% ↓ */", "* 0.99 /* c1270: 빨강 · 노랑 · 주황 빼고 1% ↓ */ * 0.99 /* c1273: 빨강 · 노랑 · 주황 빼고 1% ↓ */")
rep("* 0.99 /* c1270 */)", "* 0.99 /* c1270 */ * 0.99 /* c1273 */)")
rep("* 0.99 /* c1270 */,", "* 0.99 /* c1270 */ * 0.99 /* c1273 */,")
rep("* 0.99 /* c1270 */ * 1.01 /* c1250", "* 0.99 /* c1270 */ * 0.99 /* c1273 */ * 1.01 /* c1250")
pathlib.Path('c1273_patch.py').write_text('C1273_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
